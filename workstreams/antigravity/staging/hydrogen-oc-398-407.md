# Hydrogen Staging Batch: Orach Chaim 398–407 (Pending Neon QA)

- **Staging branch:** `staging/hydrogen-orach-chaim` (branched from `antigravity/orach-chaim` at `be4a256cec45ce2bc66b6e950b73593432724018`)
- **Verification status:** **Pending Neon QA** (unmerged; NOT yet marked verified in `manifest.json`, `publication-ledger.json`, or `antigravity/orach-chaim`)
- **Pinned source:** `sources/ahs-sefaria-hebrew.json` (`Sefaria/Sefaria-Export@3f1013631fdfe452e953a93a2c5f921319e394ed`, SHA-256 `61ab70a5bf2c67cf04b3eb48d637d2d00324a3babfde911c9c77be2f259e11ce`)
- **Scope:** Orach Chaim Simanim 398–407 (10 simanim, 79 se’ifim — completing the remaining *techumin* proper section before *eruvei techumin* begins at Siman 408)
- **Structural validator:** All 10 files passed `workstreams/antigravity/scripts/validate_siman.py` with 0 errors and 0 warnings.
- **Editorial standards applied:** Preserved all operative rulings, legal force, measurements, exceptions, open `צ״ע`/`צע״ג` questions, and explicit attribution distinguishing Rav Yosef Karo (*Shulchan Aruch* / *Beis Yosef*) from the Aruch HaShulchan (Rav Yechiel Michel Epstein) per `workstreams/antigravity/qa/2026-12-07.md` (zero bare `המחבר` / `the author` usages).

## Draft metrics & checksums

| Siman | Se’ifim | Source HE words | Kitzur HE words | HE % | Kitzur EN words | EN/HE parity | Validator | SHA-256 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 398 | 22 | 3,163 | 1,904 | 60.2% | 2,625 | 1.38 | Passed | `a8cd286b26ca5efd775a9c9a361c1205b723f93238997cf22ea9fd509b4058f7` |
| 399 | 16 | 1,784 | 1,139 | 63.8% | 1,518 | 1.33 | Passed | `c79422de665f07ac1db34eccc8065778de190237457b7129ac8c0d87fb926917` |
| 400 | 4 | 488 | 326 | 66.8% | 472 | 1.45 | Passed | `949d9ab6c43398cb9f23b4789edf0a7dd146e3d252cba2b30c0ba570f228cd55` |
| 401 | 3 | 341 | 271 | 79.5% | 385 | 1.42 | Passed | `51f01336635c5922dc0935f503aace46a7370d322052e9b126e3ad9a37122607` |
| 402 | 3 | 264 | 203 | 76.9% | 290 | 1.43 | Passed | `19ac44790bce86e9430a975243fb5b508651676d3b3dd452d6dc5dca578138dd` |
| 403 | 4 | 466 | 267 | 57.3% | 379 | 1.42 | Passed | `c2966dec521fa04d30f9a8ff9551fc35a6520e1222890b705bec819c6b9c425d` |
| 404 | 8 | 1,043 | 637 | 61.1% | 872 | 1.37 | Passed | `0ac626be406a0dda520e0f070411b4fbdc7e5a7c4b0fd30ada87cd7610b0c5f4` |
| 405 | 14 | 1,613 | 1,037 | 64.3% | 1,437 | 1.39 | Passed | `4c83069ccfebafda823cdd5d122260f3b02bd1db95dee09cc47addfdd41f3caa` |
| 406 | 2 | 196 | 165 | 84.2% | 224 | 1.36 | Passed | `157f40da06f3d4bd55ce3ee26d54b5a7f2d8040515d1b4a1692400328f8b85d5` |
| 407 | 3 | 241 | 182 | 75.5% | 281 | 1.54 | Passed | `0f78bf95fe9ff19d50548ff399040b0b33be4f55e625356400e894f60cbdfef6` |
| **Total** | **79** | **9,599** | **6,131** | **63.9%** | **8,483** | **1.38** | **10/10** | — |

## Source anomalies & open questions documented for Neon QA

- **398:2** — Pinned export cites `(כ"ו.)` for the “new city / old city” baraita (which appears at *Eruvin* 61a); summary preserves the baraita and omits the disputed folio pointer.
- **398:5, 398:10, 398:11, 398:16, 398:19, 399:2, 399:14, 400:1, 405:4, 405:7, 405:12, 406:1, 407:2** — Pinned export contains bracketed spelling/wording corrections such as `(כאילו) [כאלו]`, `(פחות) [פחותה]`, `(המידה) [המדה]`, `(דאילו) [דאלו]`, `(ומודדין) [ומומדין]`, `(וישנה) - [וישינה]`, `(אתה) [את]`; summaries preserve the bracketed legal sense cleanly (and ignore the obvious typo `[ומומדין]` in 398:20 in favor of `ומודדים`).
- **398:16** — Author questions *Sha’arei Teshuvah* s.k. 5 (citing *Dagul MeRevavah*) on *burganin* under 4×4 *amos* (preserved).
- **398:20–21** — Author retains open uncertainty around *Eruvin* 61a (*be’eisa tashmishta*) vs. Rambam/Shulchan Aruch on wadi without a partition, and finds no necessity for Tur to depart from Rashi/Rosh, concluding all three views agree in halacha.
- **399:2** — Author expresses surprise (`ותמיהני`) that Tur and *Shulchan Aruch* omitted how to measure a river inside the *techum* (preserved).
- **399:8** — Author flags Rashi, *Tosafos*, and especially Rashbam (*Tosafos* s.v. *vechi*) on a 4-*amah* plumb-line offset in deep ravines/tall mountains as `צע״ג`, contrasting Rambam 28:11 (preserved as open).
- **399:15** — Author retains `וצ״ע` on those relying on Rabbeinu Tam’s 2,800-*amah* *techum* (preserved as open).
- **404:3** — Author critiques *Bach* / *Korban Nesanel* and *Rabbeinu Yerucham*’s reading of the Rif while resolving Tur’s stringency and ruling leniently with *Shulchan Aruch* (preserved).
- **404:5** — Author leaves `צ״ע` on treating very steep mountains as above 10 *tefachim* (preserved as open).
- **404:8** — Pinned export contains a duplicated clause (`והיינו שאין מקרקע הספינה להארץ י' טפחים, אף על פי שהוא למעלה על הספינה קנה שם שביתה`); summary states the rule once without repeating the export dittography.
- **405:10–11** — Author flags *Magen Avraham* s.k. 7 as `צע״ג`, notes Rema’s invocation of *chokekin l’hashlim* is puzzling against halacha, and proposes reading it as sub-floor hull space combining with damaged walls (preserved).
