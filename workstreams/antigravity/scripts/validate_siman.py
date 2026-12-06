#!/usr/bin/env python3
"""Deterministic structural validator for Antigravity Aruch HaShulchan siman fragments."""

import hashlib
import json
import re
import sys
from pathlib import Path

ALLOWED_SUBHEADINGS = {
    "### הלכה למעשה / Halacha L’Ma’aseh",
    "### טעם הדין / Rationale",
    "### תנאים ויוצאים מן הכלל / Conditions & Exceptions",
}
HALACHA_SUBHEADING = "### הלכה למעשה / Halacha L’Ma’aseh"

SHEMOS_HE_FORBIDDEN = [
    (re.compile(r"יהוה"), "Tetragrammaton"),
    (re.compile(r"אלהים|אלוהים|אלקים"), "Elohim/Elokim form"),
    (re.compile(r"אדני"), "Adonai form"),
    (re.compile(r"הקב\"ה|הקב״ה"), "HaKadosh Baruch Hu abbreviation (use ה׳)"),
    (re.compile(r"(?<!\w)ה'"), "ASCII apostrophe in ה' (use ה׳)"),
]

SHEMOS_EN_FORBIDDEN = [
    (re.compile(r"\bGod\b|\bG-d\b|\bLORD\b|\bLord\b"), "Non-Hashem English divine name"),
]


def validate_siman(
    md_path: Path,
    source_json_path: Path,
    siman_num: int,
    allow_partial: bool = False,
) -> dict:
    errors = []
    warnings = []

    text = md_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    with source_json_path.open("r", encoding="utf-8") as f:
        src = json.load(f)
    src_seifim = src["text"]["Orach Chaim"][siman_num - 1]
    expected_count = len(src_seifim)

    expected_h1 = f"# Orach Chaim — סימן {siman_num}"
    if not lines or lines[0] != expected_h1:
        errors.append(f"Line 1 must be '{expected_h1}', got: {lines[0] if lines else '<empty>'!r}")

    seif_numbers = []
    current_seif = None
    current_sub = None
    seif_sub_counts = {}
    seif_pair_counts = {}
    he_words_by_seif = {}
    expecting_en = False

    for idx, line in enumerate(lines[1:], start=2):
        if line == "":
            if expecting_en:
                errors.append(f"Line {idx}: blank line between HE and EN pair")
            continue

        if line.startswith("# "):
            errors.append(f"Line {idx}: unexpected H1 heading: {line!r}")
            continue

        if line.startswith("## "):
            if expecting_en:
                errors.append(f"Line {idx}: missing EN line before new se'if")
                expecting_en = False
            m = re.fullmatch(r"## סעיף (\d+) / Se’if (\d+)", line)
            if not m or m.group(1) != m.group(2):
                errors.append(f"Line {idx}: malformed se'if heading: {line!r}")
                continue
            num = int(m.group(1))
            seif_numbers.append(num)
            current_seif = num
            current_sub = None
            seif_sub_counts[num] = 0
            seif_pair_counts[num] = 0
            he_words_by_seif[num] = 0
            continue

        if line.startswith("### "):
            if expecting_en:
                errors.append(f"Line {idx}: missing EN line before new subheading")
                expecting_en = False
            if current_seif is None:
                errors.append(f"Line {idx}: subheading before any se'if: {line!r}")
            if line not in ALLOWED_SUBHEADINGS:
                errors.append(f"Line {idx}: non-canonical subheading: {line!r}")
            current_sub = line
            if current_seif is not None:
                seif_sub_counts[current_seif] += 1
            continue

        if line.startswith("- **HE** — "):
            if expecting_en:
                errors.append(f"Line {idx}: two consecutive HE lines without EN")
            if current_seif is None or current_sub is None:
                errors.append(f"Line {idx}: HE line outside se'if/subheading")
            body = line[len("- **HE** — "):].strip()
            if not body:
                errors.append(f"Line {idx}: empty HE block")
            if current_sub == HALACHA_SUBHEADING:
                if not (body.startswith("**") and body.endswith("**") and len(body) > 4):
                    errors.append(f"Line {idx}: Halacha L'Ma'aseh HE block must be bolded")
            else:
                if body.startswith("**") and body.endswith("**"):
                    warnings.append(f"Line {idx}: non-Halacha HE block is fully bolded")
            for pat, label in SHEMOS_HE_FORBIDDEN:
                if pat.search(body):
                    errors.append(f"Line {idx}: Shemos violation in HE ({label})")
            if current_seif is not None:
                he_words_by_seif[current_seif] += len(body.strip("*").split())
            expecting_en = True
            continue

        if line.startswith("- **EN** — "):
            if not expecting_en:
                errors.append(f"Line {idx}: EN line without preceding HE line")
            body = line[len("- **EN** — "):].strip()
            if not body:
                errors.append(f"Line {idx}: empty EN block")
            if current_sub == HALACHA_SUBHEADING:
                if not (body.startswith("**") and body.endswith("**") and len(body) > 4):
                    errors.append(f"Line {idx}: Halacha L'Ma'aseh EN block must be bolded")
            else:
                if body.startswith("**") and body.endswith("**"):
                    warnings.append(f"Line {idx}: non-Halacha EN block is fully bolded")
            for pat, label in SHEMOS_EN_FORBIDDEN:
                if pat.search(body):
                    errors.append(f"Line {idx}: Shemos violation in EN ({label})")
            if current_seif is not None:
                seif_pair_counts[current_seif] += 1
            expecting_en = False
            continue

        errors.append(f"Line {idx}: unexpected line format: {line[:80]!r}")

    if expecting_en:
        errors.append("EOF: trailing HE line without EN pair")

    # Sequence check
    if not seif_numbers:
        errors.append("No se'ifim found")
    else:
        expected_seq = list(range(1, len(seif_numbers) + 1)) if allow_partial else list(range(1, expected_count + 1))
        if seif_numbers != expected_seq:
            errors.append(
                f"Se'if sequence mismatch: found {len(seif_numbers)} entries "
                f"({seif_numbers[:5]}...{seif_numbers[-5:] if len(seif_numbers) > 5 else ''}), "
                f"expected 1..{expected_seq[-1]}"
            )

    for s_num in seif_numbers:
        if seif_sub_counts.get(s_num, 0) == 0:
            errors.append(f"Se'if {s_num}: no subheadings")
        if seif_pair_counts.get(s_num, 0) == 0:
            errors.append(f"Se'if {s_num}: no HE/EN pairs")

    # Word count stats
    src_words = sum(len(src_seifim[s - 1].split()) for s in seif_numbers if 1 <= s <= expected_count)
    kitzur_he_words = sum(he_words_by_seif.values())
    ratio = round((kitzur_he_words / src_words) * 100, 1) if src_words else 0.0

    sha256 = hashlib.sha256(md_path.read_bytes()).hexdigest()

    return {
        "file": str(md_path),
        "siman": siman_num,
        "expected_seif_count": expected_count,
        "found_seif_count": len(seif_numbers),
        "source_he_words": src_words,
        "kitzur_he_words": kitzur_he_words,
        "he_compression_pct": ratio,
        "sha256": sha256,
        "errors": errors,
        "warnings": warnings,
        "passed": len(errors) == 0,
    }


def main():
    if len(sys.argv) < 3:
        print("Usage: validate_siman.py <siman_md_path> <siman_num> [--partial]")
        sys.exit(2)
    md_path = Path(sys.argv[1])
    siman_num = int(sys.argv[2])
    allow_partial = "--partial" in sys.argv[3:]
    repo_root = Path(__file__).resolve().parents[3]
    source_json = repo_root / "sources" / "ahs-sefaria-hebrew.json"
    result = validate_siman(md_path, source_json, siman_num, allow_partial=allow_partial)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if result["passed"] else 1)


if __name__ == "__main__":
    main()
