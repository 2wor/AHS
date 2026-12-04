# Orach Chaim, Siman 11 — Luna pilot

Luna (GPT-6 Luna) drafted se’ifim 4, 7, and 13 from the local official Hebrew export. The primary model wrote a draft of the same passages before reading Luna’s output, then reviewed both against the source. The text below is the reviewed synthesis. Siman 10 remains the earliest pending review.

| Measure | Primary-only draft | Luna draft |
|---|---:|---:|
| Bilingual body words before review | 324 | 431 |
| Difference from primary-only draft | — | +107 words (+33%) |
| Sample entries needing substantive source corrections | 2 of 3 | 3 of 3 |

The counts exclude headings, labels, and Luna’s separate uncertainty note. Word count measures visible draft length. Model token consumption, hidden reasoning, and total workflow costs were unavailable. The three-entry sample establishes no measured token savings.

- **4** — Luna omitted Maharam’s explanation that carding removes waste, and blurred the distinction between the author’s recommended stringency and a requirement. The primary draft preserved both.
- **7** — Luna rendered “twisted” as “spun” in English and put Beit Yosef’s attribution in a note outside the entry. The primary draft also omitted this attribution. The reviewed entry restores it.
- **13** — Luna used generic fingerbreadths for thumbbreadths and left out Magen Avraham’s attribution. The primary draft preserved the specific measurement and likewise needed the attribution restored.

For the next trial, use only short, single-ruling passages with little technical vocabulary. Route disputed attributions and precise measurements to the primary model. Require exact source terminology and set a compact output format before retrying. Keep source-level review for both languages. Terra was unnecessary because the source is structured Hebrew JSON.

## Reviewed sample entries

## סעיף 4 / Se’if 4

### הלכה למעשה / Halacha L’Ma’aseh

- **HE** — **הרמ״א מביא שיש מחמירים לנפץ את הצמר לשם ציצית. המנהג להקל, והמחבר סובר שנכון להיזהר בכך כחומרא.**
- **EN** — **Rema records a stringency to card wool for the sake of tzitzit. The custom is lenient, and the author considers it proper to observe the stringency.**

### טעם הדין / Rationale

- **HE** — למהר״ם זו חומרא בלבד, שכן הניפוץ מסיר פסולת. המהר״ל מסמיך את ההקפדה לשוע שבשעטנז, שאיסורו סמוך למצוות גדילים.
- **EN** — Maharam treats this as a stringency, since carding removes waste. Maharal links it to the carding component of shaatnez, whose prohibition appears next to the command to make fringes.

## סעיף 7 / Se’if 7

### הלכה למעשה / Halacha L’Ma’aseh

- **HE** — **חוטי לבן שנמצאו בשוק פסולים אפילו הם שזורים ומופסקים. בתכלת שנמצאה כך הרמב״ם חזר בו והכשיר, כמבואר בסימן ט, סעיף י״א.**
- **EN** — **White strands found in the market are invalid even if twisted and cut into lengths. For tekhelet found in that condition, Rambam reversed his initial ruling and accepted it, as discussed in Siman 9, se’if 11.**

### טעם הדין / Rationale

- **HE** — חוטי לבן נדרשים לשמה, ואפשר שנעשו כחוטים בעלמא. בתכלת יש מקום להניח שלא היה טורח כך אלא לשם ציצית, ואין להרחיב הנחה זו ללבן, כדברי בית יוסף.
- **EN** — White strands must be made for the mitzvah and may have been prepared as ordinary thread. With tekhelet one may presume that this much effort was for tzitzit, a presumption that Beit Yosef does not extend to white.

## סעיף 13 / Se’if 13

### הלכה למעשה / Halacha L’Ma’aseh

- **HE** — **נקב הציצית יהיה בתחום שלוש אצבעות גודל משפת הבגד, ששם נקרא כנף. אף ציצית אחת שהוטלה למעלה מן השיעור פוסלת בדיעבד. יתיר את הציצית, יעשה נקב בתוך השיעור ויחזור ויטילנה.**
- **EN** — **Place the tzitzit hole within three thumbbreadths of the garment’s edge, the area that counts as the corner. Even one set attached beyond this limit invalidates the garment bedi’eved. Untie it, make a hole within the limit, and reattach it.**

### תנאים ויוצאים מן הכלל / Conditions & Exceptions

- **HE** — החותך את שפת הבגד לאחר ההטלה כדי להביא את הנקב לתוך השיעור אינו מכשיר את הציצית שכבר נעשתה, משום תעשה ולא מן העשוי, כדברי מגן אברהם.
- **EN** — Trimming the garment’s edge after attachment to bring the hole within the permitted range cannot validate the existing tzitzit, under ta’aseh velo min ha’asuy, as Magen Avraham explains.

## Terra follow-up

GPT-6.1 Terra received the same three excerpts and drafting instructions as Luna, without either prior draft. The comparison uses the existing independent primary draft. Body counts exclude headings, language labels, Markdown emphasis, and the separate uncertainty notes. The same `o200k_base` tokenizer was applied to both draft bodies.

| Measure | Primary model | Terra |
|---|---:|---:|
| Draft-body tokens under the common tokenizer | 581 | 960 |
| Draft-body words | 324 | 559 |
| Entries needing a substantive source correction | 2 of 3 | 1 of 3 |

Terra generated 379 more body tokens, an increase of 65%. In se’if 4 it supplied “woven” for the technical term *nuz*, a gloss the passage does not establish. It preserved twisting rather than spinning in se’if 7, thumbbreadths rather than generic fingerbreadths in se’if 13, and both relevant attributions. Both models drafted independently from the same 607-token source excerpt as measured by the common tokenizer. Actual model input, output, reasoning, and review usage were unavailable. These figures measure draft length and correction incidence. The pilot does not establish end-to-end token savings.

Use direct primary drafting for the structured export. Terra is a candidate for a future trial with a strict length budget and measured usage, particularly if visual source inspection is needed. This trial used no visual source.

## GPT-6.2 Sol reasoning effort benchmark

One independent run at each effort received the same Hebrew passages from Siman 11, se’ifim 5, 6, and 18, and identical drafting instructions except for the output path. These passages were separate from the Luna and Terra sample. The reasoning settings were low, medium, and high on GPT-6.2 Sol.

| Measure | Low | Medium | High |
|---|---:|---:|---:|
| Draft-body tokens, `o200k_base` | 1,280 | 1,234 | 1,272 |
| Full Markdown tokens, same tokenizer | 1,308 | 1,262 | 1,304 |
| Bilingual body words | 729 | 697 | 740 |
| Hebrew length as a share of the source, by se’if | 55%, 54%, 58% | 47%, 48%, 53% | 49%, 52%, 52% |

Draft-body counts exclude headings and HE/EN labels. Each draft was compared against a checklist of 23 source points, including rules and rationale. All three preserved the core outcomes, exceptions, and measurements. Each needed clarification in se’if 6.

- **Low** — Preserved the dispute and the author’s objection, though it rendered the source’s initial term *Kuti* broadly as “non-Jew” and compressed the Rosh’s objection. The finished-strand practice in se’if 18 could be attributed more cautiously.
- **Medium** — Preserved *Kuti* in the initial case and all the practical dimensions in se’if 18. Its English says Beit Yosef “rules” when he is reporting the Rambam–Rosh dispute. It should also make clear that the spinner acts on the supervisor’s direction, rather than implying that the supervisor’s own intent substitutes.
- **High** — Explained the duration distinction in the Rosh’s reasoning more clearly. It still broadened *Kuti* and described Beit Yosef as ruling where he reports the disagreement. It did not recover a practical rule missing from the medium draft.

Medium used 46 fewer visible draft tokens than low (3.6%) and 38 fewer than high (3.0%). No run exposed model usage, hidden reasoning, or metered quota consumption. Starts were staggered and elapsed time was not measured under comparable conditions. These are output-length differences from one three-passage sample.

Use medium as the provisional drafting default. Reserve high for an identified difficulty in interpretation or attribution. Keep source review at either setting.
