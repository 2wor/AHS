# GPT-6.2 Sol high prompt benchmark

## Design

Use GPT-6.2 Sol at high reasoning in both arms. Arm A uses the existing goal wording. Arm B uses [the edited goal](goal_prompt_sol_high.md). Run each in a fresh session with the same official Hebrew excerpts, Markdown template, and instructions to return only the three checked entries. Give neither session the other arm's work or earlier drafts. The sample comes from the next pending part of Orach Chaim, Siman 32. Keep drafts and results outside the edition and leave the production checkpoint at 32:53.

| Se’if | Selection |
|---|---|
| 32:53 | Letterform, practical caution, and reconciliation of authorities |
| 32:55 | Routine quantitative requirements, recommendations, and custom |
| 32:59 | Interdependent paragraph divisions, preferred practice, validity after the fact, and disputed interpretation |

## Review criteria

Read both languages against the same official Hebrew source. Check the two arms against the source before comparing them to each other. Treat any substantive change in legal force, outcome, scope, measurement, or attribution as a defect. Flag bilingual disagreement and check se’if headings, paired blocks, bold core rulings, and Shemos separately.

- **32:53.** Preserve the Beit Yosef’s caution even without contact and the stricter view on validity after the fact. Preserve the child recognition test, the dalet that becomes a heh, and the ordinarily distinguishable heh and chet. Keep the author’s attribution to the Rema, his case-based reconciliation of the Ramban and Tosafot, and his tentative reading of the Taz.
- **32:55.** Preserve the lamed height and additional space above, the final kaf or nun depth and additional space below, the half-fingernail practice at both edges, and the purpose of surrounding each letter with parchment. Preserve the absence of a mandatory side margin and the aesthetic value of the scribes’ custom.
- **32:59.** Preserve the essential open divisions for the first two consecutive Torah passages and the preferred open and closed divisions for the two later transitions, respectively. Preserve the scope of after-the-fact validity and the mezuzah analogy. Distinguish the author’s reading of the Rambam from the stricter reading and retain both grounds for his interpretation.

## Measurement

Record input, cached input, and output tokens from each completed run when telemetry is available. Report draft length separately as a visible-output proxy. This isolated sample measures drafting and checking. To estimate session-level savings, replay a fixed batch in two temporary copies of the same checkpoint with tool access, record token usage through integration and QA, and include any correction passes in each arm’s total. Evaluate the previous and edited workflows at the same reasoning level to isolate the effect of the workflow.

## Pilot results

The Cloud proxy returned HTTP 403 to both fresh Codex CLI runs. Both drafts were then produced sequentially in the same existing GPT-6.2 Sol high session, with the baseline first. That session was instructed to produce a fresh second draft without reopening the first. The sequence introduces context carryover. No actual model usage, including reasoning or cached tokens, was exposed.

Counts use the same local `o200k_base` tokenizer. Draft body excludes headings, language labels, and Markdown emphasis. Input includes the goal, the common instructions, and the same source text.

| Metric | Existing goal | Edited goal |
|---|---:|---:|
| Visible input | 1,801 | 1,867 |
| 32:53 draft body | 428 | 461 |
| 32:55 draft body | 275 | 255 |
| 32:59 draft body | 581 | 550 |
| Total draft body | 1,284 | 1,266 |
| Full Markdown output | 1,464 | 1,446 |
| Visible input plus full Markdown output | 3,265 | 3,313 |

The edited goal produced a 1.4% shorter draft body. Visible input plus Markdown output increased by 1.5%. This pilot shows no visible token savings overall. It does not measure the cost of context loading, integration, QA, or reasoning.

| Se’if | Source and bilingual review |
|---|---|
| 32:53 | Both retain the precaution, disputed validity after the fact, the letterform test, and the reconciliation of authorities. The edited draft preserves three more source locators. |
| 32:55 | Both need precision edits. In the existing draft, Hebrew drops the approximation in כחצי ציפורן and leaves the absence of any mandatory side margin less explicit than English. In the edited draft, מעבר לכך can make the upper half-fingernail sound cumulative with the minimum parchment allowance. Its English measures from the top of the lamed, as the source does. |
| 32:59 | Both preserve the practical distinction between the first two passages and the later transitions, the mezuzah analogy, and the author’s reading of the Rambam. |

Both drafts passed the heading, numbering, language-pairing, and bolding checks. No Shemos issues were present. The sample does not establish quality equivalence across the project. The proposed workflow changes should be evaluated with the session-level replay specified above before drawing a token-savings conclusion.

<details>
<summary>Existing goal used in Arm A</summary>

```text
Produce a Hebrew–English kitzur of R. Yechiel Michel Epstein’s Aruch HaShulchan across all four sections, one siman at a time, beginning at the earliest unverified siman. Completion requires a Markdown edition and progress log in the AHS workspace with all simanim reviewed against the source, both languages checked for equivalence, and original se’if order verified.

Use only Sefaria’s Hebrew text. Start from sources/ahs-sefaria-hebrew.json, the historical official merged export retrieved from Sefaria/Sefaria-Export commit 3f1013631fdfe452e953a93a2c5f921319e394ed. Use the Hebrew text keyed by section and siman and verify structure and nonempty entries. Honor nested structures, particularly Even HaEzer. If required text is missing, seek a verified official Sefaria Hebrew export or Hebrew API response and record provenance. Use earlier drafts only as candidate wording checked against the source. The four-volume draft is uneven, with a few relatively solid simanim and many unsatisfactory ones. Treat attachments as reference material.

Preserve all operative rulings, qualifications, exceptions, quantities, distinctions, attribution, uncertainty, and principal author-given rationale. Keep examples and author-given references when they affect application. Compress rhetoric and repetition, aiming flexibly at 35–55% of the original Hebrew word count. Preserve legal force including obligation, prohibition, permission, custom, preference, lechatchilah, bedi’eved and sha’at hadechak. Pair natural English with concise rabbinic Hebrew. Render holy names as ה׳ in Hebrew and Hashem in English. Format each numbered se’if with paired practical ruling, rationale, and condition or exception blocks as applicable, bolding core rulings in both languages. Omit empty blocks and retain explanatory se’ifim.

Review source to draft for omissions, draft to source for additions and overstatement, and Hebrew to English for equivalence. Verify numbering, formatting and Shemos. Log provenance, review status and outstanding ambiguities. Keep partial or unresolved simanim pending. Orach Chaim 1 has 29 source se’ifim and is the starting checkpoint.
```

</details>

<details>
<summary>Common test instructions and Hebrew sample</summary>

```text
This benchmark uses only the assigned Hebrew text below. Apply the above editorial prompt to Orach Chaim Siman 32, se’ifim 53, 55, and 59. The selected entries are intentionally nonconsecutive. For this trial, do not read or write workspace files, use tools, consult another draft, or advance project progress. Return only the three checked bilingual Markdown entries. Use headings in the form ## סעיף 53 / Se’if 53, block headings in the forms ### הלכה למעשה / Halacha L’Ma’aseh, ### טעם הדין / Rationale, ### תנאים ויוצאים מן הכלל / Conditions & Exceptions as applicable, and paired lines beginning - **HE** — and - **EN** — with core rulings bold in both languages.

Se’if 53
כתב רבינו הבית יוסף בסעיף כ"ח: יש ליזהר שלא יכנס ראש הלמ"ד באויר הה"א או החי"ת, אפילו בלא נגיעה. עד כאן לשונו, ומלשונו משמע דהוא זהירות בעלמא. אבל יש פוסלין גם בדיעבד (ב"ח, וט"ז סעיף קטן כ"ב, ואליה רבה). אבל באמת דבריו צודקין, דוודאי אם שינה צורת האות עד שאין התינוק מכירו הוא פסול, אך זה אינו מצוי רק כשנכנס לאות דלי"ת דנעשה כה"א. ולכן כתב רבינו הרמ"א באבן העזר סימן קכ"ה סעיף י"ח בסופו, וזה לשונו: ואם נשתנה צורת האות, שמשך ראש למ"ד לחלל דלי"ת, שאז נראה כה"א – פסול. עד כאן לשונו. אבל כשנכנס בה"א ובחי"ת אינו מצוי שישתנה לגמרי, שהרי אין עליו בהכנסו צורת אות אחר, ואינו פסול אלא אם כן מבטלו מאות לגמרי וזה לא שכיח. ולכן כתב כאן רק לשון זהירות. (וכן כתב שם הבית שמואל סעיף קטן ל"ד, והחלקת מחוקק סעיף קטן ל"ח. וכן כתב המגן אברהם סעיף קטן מ', וכן עיקר לדינא. וגם הרמב"ן שהביא הר"ן בפרק שני דגיטין שפוסל, לא נחלקו עם תוספות שם ב ב שמכשירין. דהר"ן מיירי כששינה את האות ונאבד מצורתו, והתוספות לא מיירי בכהאי גוונא. וגם בט"ז יש לומר כן, ואין הכרח דפליגי. ודייק ותמצא קל.)

Se’if 55
צריך להניח חלק למעלה כדי גגה של למ"ד, ועוד מעט חלק כדי שיהיה מוקף גויל. ויש שמצריכין חלק למעלה מהגג כחצי צפורן, שזהו אטבא דספרא בגמרא (לב א) לענין מזוזה, עיין שם. והוא הדין לתפילין, וכן הסכימו הגדולים (ב"ח, וט"ז, ומגן אברהם סעיף קטן מ"ג). ולמטה צריך להניח כשיעור כ"ף ונו"ן פשוטים, ועוד מעט חלק כדי שיהיה מוקף גויל. ויש מצריכין כחצי צפורן כמו למעלה, וכן יש לנהוג. אבל מהצדדין אינו צריך מדינא ריוח כלל. ומיהו נהגו הסופרים להניח קצת גם מן הצדדין, ומנהג יפה הוא דבזה יש יותר נוי.

Se’if 59
ולפי זה לא גזר הרמב"ם דבתפילין כל שינוי פסול. ויש לומר באמת כמו שאמרו במנחות (לב א) במזוזה, דמצוה לעשותן סתומות השני פרשיות "שמע" "והיה אם שמע", כמו שכתובין בתורה. ומשום הכי אי עבדינהו פתוחות – שפיר דמי, מפני שבתורה אין סמוכין זו לזו, ד"שמע" הוא ב"ואתחנן" ו"והיה אם שמע" ב"עקב". לכן אין עיכוב בדבר. ולפי זה שתי הראשונות "קדש" "והיה כי יביאך" שסמוכות בתורה, והמה פתוחות – יש עיכוב גם בתפילין אף בדיעבד. אבל בין "והיה כי יביאך" ל"שמע", ובין "שמע" ל"והיה אם שמע", שאינן סמוכות בתורה – וודאי מצוה לעשותן כמו בתורה. והיינו בין "והיה" ל"שמע" צריך להיות פתוחה, ובין "שמע" ול"והיה אם שמע" סתומה. מיהו בדיעבד כשר גם בשינוי, כיון שאינן סמוכות בתורה. ורבים וגדולים פירשו דכוונת הרמב"ם שכתב שאם שינה פסלן – קאי אתפילין. ולעניות דעתי אינו כן, שהרי זה אינו מבואר בגמרא. ועוד: דאם כן הוה ליה מקודם לכתוב דאלו צריכין להיות פתוחות והאחרונה סתומה, ואם שינה פסול, ואיך כתב הפסול קודם שכתב הדין? אלא וודאי כמו שכתבתי, דזה קאי על הדין המבואר בגמרא בספר תורה. (ובזה מתורץ מה שהקשו הבית יוסף והב"ח ממזוזה, שאינו מעכב מפני שאין סמוכות בתורה, ונדחקו מאוד, עיין שם. ולפי מה שכתבתי אתי שפיר בפשיטות. וכמדומה שזהו דעת מהרמ"פ בתשובה רש"ל סימן ל"ז. והט"ז סעיף קטן כ"ה התאמץ לחלק בין תפילין למזוזה, ולא ידעתי למה נדחוק בזה, ולהרעיש העולם על מנהגי השינוים שבתפילין. ולפי מה שכתבתי אין זה מעכב. ואם כן כל המנהגים כשרים בדיעבד. וגם הטור לא כתב עיכוב בדיעבד, עיין שם. וברוך ה' אשר למדנו זכות על כלל ישראל. ודייק ותמצא קל.)
```

</details>

<details>
<summary>Arm A draft</summary>

```text
## סעיף 53 / Se’if 53

### הלכה למעשה / Halacha L’Ma’aseh

- **HE** — **בית יוסף מזהיר שלא להכניס ראש למ״ד לחלל ה״א או חי״ת אף בלי נגיעה. הב״ח, הט״ז (ס״ק כ״ב) ואליה רבה פוסלים בדיעבד. למחבר כשר כל עוד תינוק מכיר את האות. ראש למ״ד שנכנס בדלי״ת ומשווה לה צורת ה״א פוסל (רמ״א אה״ע קכ״ה י״ח).**
- **EN** — **Beit Yosef cautions against extending the head of a lamed into the interior of a heh or chet even without contact. Bach, Taz (subpar. 22), and Eliyah Rabbah invalidate this after the fact. The author accepts it as long as a child still identifies the letter. A lamed extending into a dalet and making it look like a heh invalidates it (Rema, Even HaEzer 125:18).**

### טעם הדין / Rationale

- **HE** — בה״א וחי״ת אין הבליטה יוצרת אות אחרת, ורק איבוד הצורה פוסל, ואינו שכיח. כן לבית שמואל, חלקת מחוקק ומגן אברהם (ס״ק מ׳). הרמב״ן בר״ן (גיטין פרק ב׳) פוסל כשאבדה הצורה, ותוספות (גיטין ב׳ ע״ב) מכשירים כשהיא קיימת. אפשר שגם הט״ז מודה.
- **EN** — In a heh or chet the intrusion does not produce a different letter. The original form is lost only rarely, which explains Beit Yosef’s wording as a precaution. Beit Shmuel, Chelkat Mechokek, and Magen Avraham (subpar. 40) support this reading. Ramban, cited by Ran (Gittin, ch. 2), invalidates the letter when it loses its form, and Tosafot (Gittin 2b) validates it when the form remains. Taz may agree with that distinction as well.

## סעיף 55 / Se’if 55

### הלכה למעשה / Halacha L’Ma’aseh

- **HE** — **למעלה מניחים כדי גג למ״ד ומעט להיקף גוויל. יש מצריכים חצי ציפורן מעל הגג, כשיעור שבמזוזה (מנחות ל״ב ע״א), וכן הסכימו הב״ח, הט״ז ומגן אברהם (ס״ק מ״ג). למטה מניחים כדי כ״ף ונו״ן סופיות ומעט להיקף. יש מצריכים גם שם חצי ציפורן נוסף, וכן יש לנהוג. בצדדים אין שיעור רווח מדינא, ומנהג הסופרים להניח מעט לנוי.**
- **EN** — **Above the writing, leave room for a lamed’s ascender plus enough parchment to surround it. Some require about half a fingernail beyond the ascender, as for a mezuzah (Menachot 32a). Bach, Taz, and Magen Avraham (subpar. 43) apply that measure to tefillin. Below, leave room for a final kaf or nun to descend, plus enough parchment to surround it. Some require an additional half fingernail there too, and that practice should be followed. The sides require no separate margin under the basic law, though scribes customarily leave a little for appearance.**

## סעיף 59 / Se’if 59

### הלכה למעשה / Halacha L’Ma’aseh

- **HE** — **לדעת המחבר, ״קדש״ ו״והיה כי יביאך״ סמוכות בתורה ופתוחות, והדבר מעכב גם בתפילין. לכתחילה אף בין ״והיה כי יביאך״ ל״שמע״ עושים פתוחה, ובין ״שמע״ ל״והיה אם שמע״ סתומה. בשני רווחים אלו שינוי כשר בדיעבד, כי הפרשיות אינן סמוכות בתורה.**
- **EN** — **On the author’s view, Kadesh and Vehayah Ki Yevi’acha are adjacent, open passages in the Torah, and keeping them open is essential in tefillin. Preferably, also leave an open break between Vehayah Ki Yevi’acha and Shema, and a closed break between Shema and Vehayah Im Shamoa. A deviation at either of these last two breaks is valid after the fact because the respective passages are not adjacent in the Torah.**

### טעם הדין / Rationale

- **HE** — במזוזה מצווה לעשות ״שמע״ ו״והיה אם שמע״ סתומות, אך פתוחות כשרות, כי הן בואתחנן ובעקב (מנחות ל״ב ע״א). רבים קוראים את פסול השינוי ברמב״ם על תפילין. המחבר קוראו על ספר תורה, שהפסול אינו מבואר בגמרא בתפילין והרמב״ם הזכירו לפני שפירט את רווחיהן.
- **EN** — For a mezuzah, Shema and Vehayah Im Shamoa should be closed, but open breaks are valid because the passages appear separately in Va’etchanan and Ekev (Menachot 32a). Many leading authorities read Rambam’s statement invalidating a deviation as applying to tefillin. The author reads it as applying to a Torah scroll. The Gemara does not state this invalidity for tefillin, and Rambam states it before specifying their breaks.

### תנאים ויוצאים מן הכלל / Conditions & Exceptions

- **HE** — כך מתיישבת קושיית בית יוסף והב״ח ממזוזה. כנראה כן דעת מהרמ״פ בתשובת רש״ל ל״ז. המחבר אינו רואה צורך בחילוק הט״ז (ס״ק כ״ה) בין תפילין למזוזה. המנהגים השונים ברווחים אלו כשרים בדיעבד, ואף הטור לא כתב שהשינוי מעכב.
- **EN** — This answers the objection Beit Yosef and Bach raise from mezuzah and appears to be Maharam of Padua’s view in Maharshal’s responsa (no. 37). The author finds Taz’s distinction between tefillin and mezuzah unnecessary (subpar. 25). The different customs for these disputed breaks are valid after the fact, and Tur does not say that a deviation invalidates them.
```

</details>

<details>
<summary>Arm B draft</summary>

```text
## סעיף 53 / Se’if 53

### הלכה למעשה / Halacha L’Ma’aseh

- **HE** — **יש להיזהר שראש הלמ״ד לא ייכנס לחלל ה״א או חי״ת, גם בלי שייגע בהן (בית יוסף סעיף כ״ח). הב״ח, הט״ז (ס״ק כ״ב) ואליה רבה פוסלים אף בדיעבד. המחבר מכשיר אם תינוק עדיין מכיר את האות. בדלי״ת שנראית כה״א בעקבות כניסת הלמ״ד, פסול (רמ״א אה״ע קכ״ה י״ח).**
- **EN** — **Keep the head of a lamed out of the space inside a heh or chet, even where the letters would not touch (Beit Yosef, se’if 28). Bach, Taz (subpar. 22), and Eliyah Rabbah invalidate the writing even after the fact. The author accepts it if a child still recognizes the original letter. A dalet that looks like a heh after a lamed protrudes into it is invalid (Rema, Even HaEzer 125:18).**

### טעם הדין / Rationale

- **HE** — בה״א וחי״ת הבליטה אינה יוצרת אות אחרת, ואיבוד צורתן אינו שכיח (בית שמואל ס״ק ל״ד, חלקת מחוקק ס״ק ל״ח ומגן אברהם ס״ק מ׳). המחבר מעמיד את פסול הרמב״ן שבר״ן (גיטין פרק ב׳) באיבוד צורה, ואת הכשר תוספות (ב׳ ע״ב) בשימורה. ייתכן שכך גם לט״ז.
- **EN** — The intrusion does not turn a heh or chet into another letter, and it rarely destroys their form (Beit Shmuel, subpar. 34, Chelkat Mechokek, subpar. 38, and Magen Avraham, subpar. 40). The author reads Ramban’s invalidation, cited by Ran (Gittin, ch. 2), as a case where the form was lost, and Tosafot’s permission (Gittin 2b) as a case where it remained. Taz may draw the same distinction.

## סעיף 55 / Se’if 55

### הלכה למעשה / Halacha L’Ma’aseh

- **HE** — **משאירים מקום לגג למ״ד למעלה ולכ״ף ונו״ן סופיות למטה, ועוד מעט להיקף גוויל. יש מצריכים כחצי ציפורן מעבר לכך למעלה, כשיעור אטבא דספרא במזוזה (מנחות ל״ב ע״א, ב״ח, ט״ז ומגן אברהם ס״ק מ״ג). יש מצריכים כך גם למטה, וכן יש לנהוג. בצדדים אין רווח נדרש מדינא, והסופרים משאירים מעט לנוי.**
- **EN** — **Allow room above for the head of a lamed and below for the descenders of a final kaf and nun, with a little extra parchment to surround the letters. Some require about half a fingernail beyond the head of the lamed, applying the Gemara’s atba desafra measure for mezuzah to tefillin (Menachot 32a, Bach, Taz, and Magen Avraham, subpar. 43). Some require that amount below as well, and one should follow that practice. The basic law requires no additional side margin, and scribes leave a little for appearance.**

## סעיף 59 / Se’if 59

### הלכה למעשה / Halacha L’Ma’aseh

- **HE** — **למחבר, פתיחות ״קדש״ ו״והיה כי יביאך״ מעכבת, כי הן סמוכות בתורה. לכתחילה הרווח בין ״והיה כי יביאך״ ל״שמע״ פתוח, ובין ״שמע״ ל״והיה אם שמע״ סתום. בדיעבד שינוי בשני הרווחים האחרונים כשר, כי הפרשיות אינן סמוכות בתורה.**
- **EN** — **For the author, Kadesh and Vehayah Ki Yevi’acha must be open sections, since they are consecutive in the Torah. In the first instance, the break before Shema should be open and that before Vehayah Im Shamoa closed. Deviations at those last two breaks are valid after the fact, since the passages on either side are not consecutive in the Torah.**

### טעם הדין / Rationale

- **HE** — במזוזה ״שמע״ ו״והיה אם שמע״ סתומות לכתחילה, ופתוחות כשרות משום שהן נפרדות בואתחנן ובעקב (מנחות ל״ב ע״א). רבים פירשו שפסול השינוי ברמב״ם נאמר בתפילין. המחבר מעמידו בספר תורה, כי הגמרא לא קבעה פסול זה בתפילין והרמב״ם כתב את הפסול לפני סדר הרווחים בתפילין.
- **EN** — The two mezuzah passages, Shema and Vehayah Im Shamoa, should be closed, but remain valid if open because they occur in separate portions, Va’etchanan and Ekev (Menachot 32a). Many leading authorities apply Rambam’s ruling that altered breaks invalidate the text to tefillin. The author applies it to a Torah scroll. The Gemara does not establish such invalidity for tefillin, and Rambam states the invalidity before giving their layout.

### תנאים ויוצאים מן הכלל / Conditions & Exceptions

- **HE** — כך מיישב המחבר את קושיית בית יוסף והב״ח ממזוזה, בלי חילוק הט״ז (ס״ק כ״ה). אפשר שזו דעת מהרמ״פ בתשובת רש״ל ל״ז. המנהגים בשני הרווחים האחרונים כשרים בדיעבד, וגם הטור לא כתב בהם פסול בדיעבד.
- **EN** — This answers Beit Yosef and Bach’s question about mezuzah without relying on Taz’s distinction between the two mitzvot (subpar. 25). Maharam of Padua may hold this view in Maharshal’s responsum 37. The different customs for the last two breaks are valid after the fact. Tur too does not say those variations invalidate the writing.
```

</details>

