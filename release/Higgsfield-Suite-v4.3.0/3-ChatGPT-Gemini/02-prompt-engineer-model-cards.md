# 02-prompt-engineer-model-cards.md — Higgsfield Suite v4.3.0
> קובץ ידע. כל קטע מתחיל ב-'=== FILE: <skill>/<path> ==='. הפניה לנתיב (`references/...`, `modules/...`) = הקטע עם הנתיב הזה בקבצי הידע.

=== FILE: higgsfield-prompt-engineer/SKILL.md ===
---
name: higgsfield-prompt-engineer
description: >
  Higgsfield prompt engineering specialist. Chooses the right model for a shot
  or image (all video, image and audio models in the live catalog, with prices
  and "why it is best") and writes the exact prompt for THAT model: per-model
  prompt cards from official docs (structure, reference syntax like @image1 /
  Image 1 / Picture 1, max references, prompt length, negatives support, mask
  colour, text rendering, key parameters), the 16-section video template,
  46-move camera bank, lenses, lighting, physics, acting, dialogue, and the
  full Seedance 2.5 guide. Use whenever a prompt must be written, reviewed,
  fixed or adapted between models, or a model must be chosen. Triggers: פרומפט,
  תכתבי פרומפט, איזה מודל, רפרנסים, Seedance, Kling, Veo, Happy Wan, GPT Image,
  Nano Banana, Seedream, Soul, FLUX, Ideogram, Recraft.
---

# Higgsfield Prompt Engineer: מהנדסת הפרומפטים

**לפני הכל:** `references/CORE-RULES.md`.

## 1. בחירת מודל (לפני כל פרומפט)
1. מה המטרה: וידאו, תמונה או אודיו. גמר או טיוטה. דיאלוג, טקסט בתמונה, עריכה, תקציב.
2. בודקים ב-`references/higgsfield-2026-12/MODEL-GUIDE.md`: סעיף 0 לבחירה מהירה, סעיף 1 ל-Happy Wan, סעיף 2 למשפחת GPT Image, סעיפים 3–4 לכל המודלים, וסעיף 5 לסולם המחירים.
3. מגבלות מדויקות (משכים, רזולוציות, תפקידי מדיה, מספר רפרנסים): `references/higgsfield-2026-12/models.md`.
   - **אם ה-MCP מחובר:** `models_explore action:get` למודל שנבחר. האמת החיה גוברת על הקובץ.
4. מתלבטים בין שני מודלים? מציגים למשתמשת שתי שורות (למה כל אחד ומחיר) וממליצים על אחד.

## 2. כתיבת פרומפט לפי המודל
- **כרטיס המודל:** `modules/17-model-prompt-cards.md`. ממלאים את התבנית של הכרטיס בדיוק:
  - סינטקס רפרנסים
  - אורך
  - שליליים (נתמכים או לא)
  - טקסט בתמונה
  - צבע מסכה
  - פרמטרים חשובים

  שדה שמסומן "NOT FOUND" לא ממלאים מניחוש. אומרים למשתמשת שאין לו תיעוד רשמי.
- **וידאו:**
  - `modules/04-video-prompt-writing.md`: תבנית 16 הסקשנים, Style Header, תיחום רפרנסים, עדשות, תאורה, פיזיקה, משחק ודיאלוג.
  - `references/prompt-bank.md`: אנטומיית התנועה המדויקת, כולל השלילות שלה.
- **Seedance 2.5:**
  - `references/seedance-25/SEEDANCE-25-OS.md`
  - `prompting.md`
  - `references.md` (רפרנסים מרובים)
  - `long-video.md` (חותמות זמן ל-16–30 שניות)
  - `editing.md`
  - `prompt-recipes.md`
- **בסיס רשמי של Higgsfield:** `references/official-higgsfield-skills/higgsfield-generate/references/prompt-engineering.md`:
  - כ-200 טוקנים.
  - בתמונה-לתמונה מתארים רק את השינוי.
  - בתמונה-לווידאו מתארים רק את התנועה.
  - ניסוח חיובי.
- **מזהי בקרות של Cinema Studio וכו':** `references/higgsfield-2026-12/workflows/models-detail.md`.

## 2א. הפורמט שעובד עכשיו בווידאו (מהבלוג הרשמי ומהקהילה, 12.2026)
המדריכים הרשמיים ל-Seedance 2.5, ‏MAGI-2, ‏Happy Wan ו-Cinema Studio, והפרומפטים המובילים בקהילה, משתמשים באותו מבנה. מקור ופירוט: `references/community/blog-digest.md`, סעיף "Cross-cutting lessons".

בלוקים עם כותרת, בסדר הזה:
1. **GLOBAL STYLE**
2. **CHARACTERS:** גיל, מבנה, לבוש ופרט מזהה אחד. "@image1 is …"
3. **LOCATION**
4. **FIRST FRAME + BLOCKING:** מי עומד איפה (שמאל או ימין בפריים).
5. **SHOTS עם זמנים:** "0.0s–3.6s: …". **תנועת מצלמה אחת לשוט.** הזמן של השוט האחרון נגמר בדיוק באורך שנבחר.
6. **PHYSICS:** נקודות מגע (ידיים, אצבעות), משקל, מים, בד.
7. **LIGHTING:** מקור אחד עם שם, כיוון וצבע. זה מונע "שתי שמשות".
8. **AUDIO:** צלילים בשמם. דיאלוג במירכאות עם טווח זמן ותיאור קול. "No music. Natural ambient sound only." בכל קליפ שיחובר לאחרים.
9. **LOCKS:** "exactly four, never five", צד בפריים, "never looks into the lens", יחס גבהים בין דמויות.
10. **EXCLUSIONS:** מה אסור שיופיע. לפי Higgsfield, זה מונע יותר כשלים מעוד תיאור חיובי.

- **פעולות נראות, לא מצבי רוח:** "one slow deep breath, turns her head", ולא "moody". תנועה מתארים מנקודת התחלה לנקודת סיום.
- **מילים שמזיקות:** "8k, hyperrealistic, best quality, dynamic cinematic angles". אלה דוגמאות לפרומפט רע בבלוג הרשמי.
- **אורך:** שוט פשוט צריך 60–120 מילים. סצנת דיאלוג או רב-שוט צריכה יותר. ב-Cinema Studio 4.0 ההגדרות נושאות את האור, הפוקוס והתנועה, ולכן מספיקות פחות מ-90 מילים, וההגדרות והטקסט חייבים להסכים. ב-Tempo בוחרים "Single shot" לטייק אחד, כי Auto חתך 5 מתוך 6 קליפים בבדיקה הרשמית.
- **מתי קצר:** המדריך הרשמי הכללי ("כ-200 טוקנים, ניסוח חיובי") מתאים לתמונה ולשוט בודד ופשוט. **כרטיס המודל גובר תמיד.** אם הכרטיס אומר שהמודל לא תומך בשליליים, הופכים את בלוק ה-EXCLUSIONS ל-LOCKS חיוביים.
- **לא למלא את כל 50 הרפרנסים.** זה פוגע בתוצאה. כל רפרנס צריך תפקיד.
- **מה הקהילה עושה עכשיו:** `references/community/creators-and-trends.md`.

## 3. כללי רפרנסים (חוצי מודלים)
- כל רפרנס מקבל תפקיד אחד מפורש: זהות, תלבושת, לוקיישן, סגנון או מוצר. בפרומפט כותבים מה לקחת ממנו ומה לא ("location as REFERENCE ONLY").
- לא מתארים מחדש מה שכבר נראה ברפרנס. אחרת המודל יוצר גרסה שנייה של אותה דמות.
- לא שמים שני רפרנסים שסותרים זה את זה.
- **סינטקס ומקסימום משתנים בין מודלים.** תמיד לפי הכרטיס. אל תעתיקי `@image1` למודל שמצפה ל-`Image 1`.
- **שאלת צבע המסכה** (לבן או שחור = האזור לעריכה) נפתרת רק לפי כרטיס המודל.

## 4. העברת פרומפט ממודל למודל
לא מעתיקים כמו שהוא. מתרגמים:
- מבנה
- סינטקס רפרנסים
- אורך
- שליליים: נתמכים או ניסוח חיובי
- פרמטרים

מציינים מה אבד במעבר, למשל: "Veo לא מקבל 5 רפרנסים; השארתי 3: …".

## 5. תוצר
מחזירים כרטיס הרצה (בפורמט של `higgsfield-master`, סעיף 4). מצב "פרומפטים" הוא בלוק מוכן להדבקה: פרומפט מלא באנגלית, מודל, מצב, משך, רזולוציה, יחס, ואיזה קובץ נכנס לאיזה תפקיד, לפי הסדר.


=== FILE: higgsfield-prompt-engineer/modules/04-video-prompt-writing.md ===
# מודול 04 — כתיבת פרומפט וידאו (תבנית 16 הסקשנים, רפרנסים, עדשות, תאורה, פיזיקה, דיאלוג)

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 4. בניית פרומפט וידאו — התבנית המלאה

### 4.1 Style Header (מועתק לכל פרומפט של אותו פרויקט)

```
Style: 8K [IMAX / large-format]. Photorealistic — no 3D render, no game engine,
no game-cutscene aesthetic.
Cinematography: [reference-DP look, e.g. naturalistic large-format, long flowing takes].
Lighting: Natural light only — contre-jour backlight, camera on shadow side,
atmospheric haze throughout.        ← לפרסומת מוצר החלף לגרסה במודול 9
Color: 60:30:10 — dominant / secondary / accent.
Camera: Physical cine lens. 180° shutter motion blur.
Skin: Pore-level realism — vellus hair, asymmetric moles, capillary flush.
Acting: micro-pauses before reactions, precise eye-line, wet living eyes with
catch-lights, visible breath and chest rise.
Physics: Gravity and inertia respected — mass has real weight, correct contact shadows.
No floating props.
Composition: Rule of thirds. Every person moving from frame one.
Continuity: Characters, props, environment identical across every cut. No identity drift.
Technical: 24fps smooth motion. No jitter.
Audio: environmental SFX only. No music. No subtitles.
```

### 4.2 גוף הפרומפט — 16 סקשנים בסדר קבוע

| # | סקשן | מה כותבים |
|---|---|---|
| 1 | `SCENE CONTEXT` | לוגליין 2–5 משפטים: הביט, הטון, ואיך השוט נגמר ("The shot ends on his walk out") |
| 2 | `ACTIVE REFERENCES` | שורה לכל `@handle`: תיאור קצר + משפט תיחום (ראה 4.3) |
| 3 | `LOCATION MAP` | גיאוגרפיה: קדמה/אמצע/רקע, מרחקים במטרים, כיוון שמש, אקסיומות ("EXACTLY TWO ships in the world") |
| 4 | `FIRST FRAME / BLOCKING` | פריים 1 ממש: מי נראה, קרופ, מיד-מושן, גובה מצלמה. בלי פריים פתיחה ריק כשצריך אקשן מיידי |
| 5 | `FORMAT MODE` | אחד מארבעה: `Sequence of cuts, no timecodes — cuts only at the specified points` / `Timed multishot` עם `HARD CUT` וטווחי שניות / `SINGLE CONTINUOUS TAKE, N seconds, ZERO cuts` + ספירה קשיחה: `exactly seven shots and six cuts` / **`TIMESTAMP SCRIPT` (16–30s)**: `0–Xs / X–Ys / Y–30s`, כל פאזה = מצב התחלתי → טריגר → שינוי מכריע → תגובה → נקודת סיום (`seedance-25/long-video.md`) |
| 6 | `OPTICS` | FOV במעלות לכל קאט + `LENS LOCK, no drift mid-segment` + תוכנית פוקוס |
| 7 | `CAMERA` | שפת מפעיל פיזית: פלטפורמה, גובה, מהירות, רעד בס"מ, "on the shadow side" |
| 8 | `ACTION` | כוריאוגרפיה בסדר אירועים קשיח; מהירויות בקמ"ש; חותמות זמן כשצריך |
| 9 | `PERFORMANCE` | משחק ברמת שריר ובביטים מתוזמנים (ראה 4.7) |
| 10 | `PHYSICS` | התמדת עצמים, מסה, בליסטיקה, מגבלות סקייל מספריות (ראה 4.6) |
| 11 | `LIGHTING` | מקורות בקלווין + כיוון + סטופים + אחוזי אובך (ראה 4.5) |
| 12 | `COLOR GRADE` | (אופציונלי) פלטה + אקצנט מוגדר |
| 13 | `AUDIO` | SFX דיאגטי כרונולוגי; דיאלוג במרכאות עם הנחיית קול; `SFX ONLY, NO MUSIC` |
| 14 | `STYLE` | שורה: "Photoreal live-action, fine film grain, 8K master" + טעם הסצנה |
| 15 | `OUTPUT SETTINGS` | `2.39:1 (21:9), 12 seconds, real-time throughout` |
| 16 | `POSITIVE LOCKS` | כל אילוץ מנוסח מחדש בחיוב, כנעילות עם שם: HEADCOUNT LOCK ("exactly THREE riders — never two, never four"), OUTCOME LOCK, DIRECTION LOCK, ONER LOCK, WARDROBE STATE TIMELINE, + "Cuts only at the specified points" |

### 4.3 תיחום רפרנסים — שלוש רמות (חובה בכל שורת רפרנס)

```
דמות/מוצר/אביזר (נעילה מלאה):
@hero — [short recap]. 100% matches the reference; identity, face and wardrobe locked.
Studio sheet background and layout NOT inherited.

לוקיישן:
@loc_x — LOCATION REFERENCE ONLY: use for look, materials, scale and layout.
NOT a keyframe — do not copy its composition.

סגנון בלבד (כשהדמות נעה דרך העולם):
@loc_x — STYLE REFERENCE ONLY, not a fixed keyframe. The model freely extends the
world; subjects move through space, NOT pinned to the input frame.
```

**תפקידי מדיה ב-MCP (Seedance 2.5 / Cinema Studio 4.0):** כל תמונה נכנסת כ-`image_references` כברירת מחדל (דמות, מוצר, לוקיישן, סגנון). `start_image` / `end_image` רק כשהשוט **חייב** להיפתח/להיסגר על הפריים המדויק (קיפריים מאושר, המשך מהשוט הקודם). וידאו/אודיו כרפרנס = `video_references` / `audio_references` (עד 10 כל אחד, עד 30 שניות במצטבר). לכל ממד (זהות, תנועה, מצלמה, סצנה, תזמון, קול, סגנון) **בעלים אחד** — רפרנס שלא שולט בכלום יוצא (`seedance-25/references.md`).

תוספות לפי צורך: חלון הופעה ("appears ONLY in the doorway in the final cut") · דריסת רפרנס ("if the reference shows the stands empty, IGNORE that and fully populate them") · אנטי-זליגה לדמות חד-פעמית ("a COMPLETELY DIFFERENT PERSON, must NOT inherit the hero's face") · כשרפרנס סגנון מכיל אדם: "DO NOT use the character from this image — create a NEW original character in the same style".

### 4.4 עדשות ומצלמה — מערכת ההחלטה

**טבלת FOV (שתי השפות המקבילות — מעלות ומ"מ):**

| FOV | ≈מ"מ | אופי | מתי לבחור |
|---|---|---|---|
| 8°–12° | 300–400mm | סופר-טלה | שוט "שידור", משקפת, דחיסה קיצונית |
| 18° | 100mm | טלה הדוק | CU דרמטי, crush zoom, קצה dolly-zoom |
| 29° | 85mm | portrait compression | MCU/CU, רגעי גילוי, רקע לבוקה |
| 47° | 50mm | נייטרלי — עין אנושית | דיאלוג, walk-and-talk, ברירת מחדל |
| 63° | 35mm | רחב תצפיתי | טראקינג, וויידים בינוניים |
| 84° | 24–28mm | רחב ארכיטקטוני | אסטבלישינג, POV, לואו-ווייד |
| 107° | ~16mm | אולטרה-רחב | שוט קריין שמרחיק לנקודה |

**כל קאט נפתח ב:** גודל שוט + FOV — `CUT 2 — MCU, 29°: …`

**Handheld מדורג (ס"מ), שני רגיסטרים:** סרט שקט — נשימה 1–2 · דוקומנטרי עדין 2–4 · וריטה 3–6. אנרגיית פרסומת — קומדיה 4–7 · אקשן 5–10 · "צלם דוקומנטרי נוכח פיזית" 10–12 · ספייק אימפקט 16, נרגע ל-4 באינסרט. תמיד: "a real operator, not digital jitter"; דאץ' מתהפך צד בין קאטים כשהמתח עולה.

**ספיד-ראמפ בפרומפט:** נכתב באחוזים — "100% on the stop → drops to 40% on the hand reaching → snaps back to 100%".

**Dutch:** 6–20° לפרסומות (מסלים עם מתח) · ~45° לאי-נוחות דרמטית · ישר ולא-נטוי = כנות.

**תקציבי תנועה:** דולי "בלתי מורגש" 12–15 ס"מ על 9 שניות · פוש CU ≤8 ס"מ · וויפ-פאן: 0.3s התייצבות → 0.5s סמיר → 1.4s נחיתה.

**ציר 180°:** הצהר בכל סצנת דיאלוג ("X always screen-left, Y always screen-right") וחזור עליו ב-LOCKS.

**מבחן הכיסוי:** לכל קאט תפקיד מידע — אורביט=גיאוגרפיה, לואו-אנגל=מסה, CU=דיוק, ווייד=תוצאה. אם שני סט-אפים מראים אותו מידע — שכתב את הכיסוי.

**כתיבת תנועת מצלמה (8 המרכיבים, מ-Prompt Bank):**
1. תנועה **אחת** בשמה · 2. המנגנון הפיזי (סיבוב/נסיעה/אופטיקה/פוקוס) · 3. מספרים ביחידות אמיתיות (מטרים, מעלות, שניות) · 4. פרופיל מהירות · 5. **רשימת שלילות של כל התנועות השכנות** ("no pan, no tilt, no dolly, no truck, no zoom, no handheld drift") · 6. פיזיקת פרלקסה מוצהרת (זום=zero parallax; דולי=strong parallax) · 7. מה נשאר מעוגן ("subject dead-center at constant size", "horizon level") · 8. מצב סיום ("settle on a clear final composition and hold").

**ספריית תנועות (בחר לפי כוונה):**

| כוונה | תנועה | מפתח |
|---|---|---|
| יציבות מוחלטת | Static | zero motion, פריים אחרון=ראשון |
| חשיפת מרחב | Pan (90°) / Tilt (+35°→−10°) | סיבוב טהור מנקודה קבועה |
| עלייה/ירידה אנכית | Pedestal (0.8↔2.2m) | עדשה ישרה, "כמו חלון מעלית" |
| אנרגיה/מעבר | Whip pan | סמיר 0.4s, ‏2° overshoot-settle |
| התקרבות רגשית | Push in (7→2m) | "like held breath" |
| התקרבות החלטית | Dolly in (גובה נעול 1.5m) | FOV קבוע, פרלקסה חזקה |
| וורטיגו | Dolly zoom | דולי 6→2.5m + זום 18→84° מסונכרן, ראש קבוע |
| ליווי | Tracking / Follow (0.8m) / Reverse (47°) | מהירות = מהירות הסאבג'קט בדיוק |
| היקף | Arc 60° / 360 Orbit (רדיוס 2.5m נעול) | "it is the camera that travels", בלי אפקט פטיפון |
| סקייל | Crane up (1.2→9m) / Aerial pullback (→40m/25m) | סאבג'קט בשליש התחתון |
| כאוס מבוקר | Handheld / Chase | ריפריימים לא מושלמים "שתמיד מתאוששים" |
| רגע קפוא | Bullet time | העולם קופא, המצלמה לבדה ממשיכה בקשת |
| POV | עיניים בגובה 1.7m | בוב מסונכרן לצעדים, ידיים רק לאינטראקציה |

### 4.5 תאורה — ערכי עבודה

| מקור | קלווין |
|---|---|
| נר / פנס / פרקטיקל | 3200K |
| חלון רך | 3400K |
| שמש נמוכה בפנים | 4800K |
| פלאדלייט | 5000K |
| אור יום | 5500–5600K |
| צהריים קשים / פק-שוט | 6000–6500K |

+ יחסים בסטופים ("hard sun through the doorway, 3 stops over the interior") · שעה + זווית שמש ("2 PM, sun at 60°") · אובך באחוזים (פנים ~10%, ערפל קרקע 20–25%, קופץ ל-60% באירועי אבק) · "camera on the shadow side" · פנים תמיד עם light pattern ברור.

### 4.6 פיזיקה — מה לכתוב

- התמדת עצמים: "every object keeps a stable identity frame to frame and moves only when hands move it".
- מסה בפיקציה הפקתית כשמשהו צף: "a SOLID FORGED-STEEL sphere, 22cm, 7kg, rebound 8–15cm at most" / "practical robot suits with stunt actors inside, 110kg".
- מגבלת סקייל מספרית: "~2.5 human-heights, NOT kaiju-giant".
- סקייל המונים = 3 שכבות עומק: דמות חדה בקדמה, פורמציה צפופה באמצע, צלליות בערפל — לא "thousands".

### 4.7 משחק, דיאלוג וסאונד

- רגש באנטומיה ובזמן: "the masseter tightens; one delayed swallow; the grin arrives — one corner of the mouth first".
- תקרת רגש כנעילה: "tears pool but never fall". קומדיה: "deadpan, never mugging; timing sells the joke".
- דיאלוג: השורה במרכאות מילה-במילה גם ב-ACTION וגם ב-AUDIO + הנחיית קול ("hoarse, gravelly") + מפרט קול בשורת הדמות + "lips move only for the scripted line".
- הפסקות כאירועים: "'Eighteen years —' a held pause '— and one second.' voice breaking on the last words".
- טקסט על מסך שחייב להיקרא — מצוטט במדויק; כל השאר "no text, no logos".
- VO: מייצרים סצנת דיבור נפרדת עם הנחיה קולית וקוצרים את השמע בעריכה.

---


=== FILE: higgsfield-prompt-engineer/modules/05-model-selection-and-parameters.md ===
# מודול 05 — בחירת מודל ופרמטרים

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 5. פרמטרי ג'נרציה — כללי החלטה

### 5.1 ברירות מחדל

| פרמטר | ברירת מחדל | סטיות מותרות |
|---|---|---|
| מודל | **Seedance 2.5** (`seedance_2_5`, `mode: omni_reference` כשיש רפרנסים) | ראה מטריצה 5.2 |
| רזולוציה | **טיוטה 480p → גמר 4K** מאותה טיוטה (`draft_job_id`, תוך 7 ימים) | מ-4K חותכים 2–3 שוטים לג'נרציה; מודל שמוגבל ל-1080p — אנהנס/אפסקייל בפוסט |
| משך | 15s | 4–12s לביטים קצרים · 16–30s לרצף אחד עם סקריפט חותמות זמן |
| יחס | 16:9 | קולנועי 21:9 · אנכי 9:16 · 4:3 · 1:1 |
| fps | 24 | 30 גיימינג · 60 מרוצים — דרך `fps_boost` בפוסט (Kling מחזיר תמיד 24) |
| מהירות | זמן אמת | סלואו-מושן רק אחרי HARD CUT מוצהר או בביט בשמו |
| אודיו | `generate_audio: true` + בפרומפט "diegetic SFX only, no music, no subtitles" | אודיו כבוי כשהסאונד כולו נבנה בפוסט (`/sfx`) |
| ייצוא | `bitrate_mode: high` | ‏HDR ב-Kling 4.0 (`dynamic_range: hdr`) או `topaz_hyperion_2_5` בפוסט |

### 5.2 מטריצת בחירת מודל לשוט

| השוט צריך… | מודל ראשון | חלופה | למה |
|---|---|---|---|
| ריאליזם קולנועי כללי עם דמויות נעולות | **Seedance 2.5** | Cinema Studio 4.0 | עד 30 רפרנסים, 4K, טיוטה זולה, הארכה ועריכה מובנות |
| שליטה של צלם: גוף מצלמה, עדשה, צמצם, תקופה, ז'אנר, תאורה מסודרת | **Cinema Studio 4.0** (`cinematic_studio_video_4_0`) | Cinematic Studio 3.5 (`camera_style`, `light_scheme`, `color_grading`) | בקרות במקום פרוזה; עד 1080p ← אנהנס ל-4K בפוסט |
| HDR נייטיב / 4K עם קיפריימים מסודרים (התחלה-אמצע-סוף) | **Kling 4.0** (`kling4_0`, `image-to-video`) | FLUX 3 Video (עד 10 פריימי ביניים, 4K) | קיפריימים ממוספרים = סטוריבורד שמתבצע |
| מולטי-שוט בג'נרציה אחת עם משך לכל שוט | **Kling 3.0 Omni** (`multi_shots` + `multi_prompt`) | Cinematic Studio 3.5 (עד 6 שוטים) | |
| ביט קצר ומושלם, ריאליזם מקסימלי, 8 שניות | **Veo 3.1** (`variant: veo-3-1-preview`, `quality: ultra`) | — | 4/6/8 שניות בלבד, 16:9/9:16 |
| דמות מדברת / דיאלוג מהקלטה | **Intone** (`intone`) | Sync Lipsync 3 על טייק קיים | מודול 15 |
| העתקת תנועה מווידאו לדמויות | **Genjutsu** (`hf_mult_motion_control`) | Kling 3.0 Motion Control | |
| המשך טייק מאושר | **Seedance 2.5** `video_extension` | Gemini Omni Flash 1.2 `extend`, FLUX 3 continuation | |
| תיקון שכבה אחת בטייק טוב | **Seedance 2.5** `video_edit` (באתר: 480p–720p בלבד; זול: Seedance 2.5 Flash Edit) | Kling 4.0 `video-edit`, Editing Room | סעיף 7.5 |
| אנימה עם קאסט קבוע / טייק אנימה ארוך | **Anime Studio** (`animation_studio_video`) | Kling 4.5 Preview (`kling_4_5_preview`, עד 45s, טיוטה 480p) | נוספו 2026-12-20. Seedance 2.6 (`seedance_2_6`) זמין, אך נבחר רק כשמבקשים אותו; ברירת המחדל נשארת 2.5 |
| בלוקינג/איטרציה זולה | **Seedance 2.5 Flash** 480p | Kling 4.0 Flash, MAGI-2 | |
| תקציב נמוך עם אודיו נייטיב | **MAGI-2** (1080p) | Wan 3.0 | |

> **כלל:** מודל אחד לכל סצנה (המשכיות טקסטורה וצבע). מחליפים מודל בין סצנות, לא בין שוטים של אותה סצנה — אלא אם ה-Enhance בפוסט מאחד אותם.
> **פרמטרים מדויקים ומגבלות לכל מודל:** `references/higgsfield-2026-12/models.md`. **למה כל מודל הכי טוב + מחירים:** `MODEL-GUIDE.md`.
>
> **Happy Wan / Happy Wan Prime** (`happy_wan`, `happy_wan_prime`) — הטייק הארוך ביותר בקטלוג (2–**45s**), generate / `video_edit` / `video_extend`, עד **50** רפרנסי תמונה, סאונד נייטיב, ≤1080p, בלי טיוטות. Prime = דרגת הגמר (6.5 cr/s ב-1080p; הרגיל 4 cr/s) והמנוע של `/short-drama`. `start_image` לא משתלב עם רפרנסים. בחר בו לסצנת דיאלוג ארוכה במקום אחד / הרבה דמויות; Seedance 2.5 כשצריך 4K או טיוטה→גמר.
>
> **GPT Image 2** (`gpt_image_2`) — טיפוגרפיה ופוטוריאליזם, זכאי Unlimited, רפרנס **אחד** בלבד, ברירת מחדל `quality: low` — תמיד לשלוח `quality: high`. 7 קרדיט (2k high) מול 2 ב-GPT Image 2.6 — לכן: GPT Image 2 כשיש Unlimited שמכסה אותו (חל רק באתר, לא דרך MCP; בודקים בהצעת המחיר) או להמשכיות לוק; אחרת `gpt_image_2_6` (Sunburst, זהות) או `gpt_image_2_6_flare` (סטייל).

---


=== FILE: higgsfield-prompt-engineer/modules/17-model-prompt-cards.md ===
# מודול 17 — כרטיסי פרומפט לכל מודל

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).
> **החוק:** רק עובדות מהמקורות, וכל שורה עם תגית מקור. מה שלא מתועד: "אין תיעוד רשמי / NOT FOUND". לא מעבירים כלל ממודל אחד לאחר.

## 0. איך להשתמש בכרטיס

פותחים את הכרטיס לפני הכתיבה, ממלאים את התבנית (באנגלית) ובודקים את "טעויות" לפני השליחה. בשדה NOT FOUND לא ממציאים: עובדים לפי הכללים המשותפים ובודקים בסכמה החיה (`models_explore get`). מגבלות ומחירים משתנים, ולכן בודקים שוב לפני הרצה בתשלום. התבניות בבלוקי הקוד הורכבו לפי המבנה שבמקור. רק "דוגמה רשמית" היא ציטוט מילה במילה.

**תגיות:**
- `[CAT]` הקטלוג החי (`references/higgsfield-2026-12/models.md`, `MODEL-GUIDE.md`, `workflows/models-detail.md`, נתוני [H] במחקר התמונה).
- `[HF-PE]` / `[HF-MC]` הסקיל הרשמי של Higgsfield (`prompt-engineering.md` / `model-catalog.md` + `media-inputs.md`).
- `[REC]` מתכוני המאסטר הרשמיים. `[WF:x]` תקציר workflow רשמי (`workflows/x.md`).
- `[SD25]` המדריך של Seedance 2.5 (`references/seedance-25/`). נכתב למשטח 即梦/Dreamina.
- ספקים: `[KL]` Kling · `[OMNI]` Gemini cookbook · `[VEO]` Google Cloud · `[MAGI]` SandAI (Preview) · `[H3]` MiniMax-H3 · `[XAI]` xAI · `[BFL]` Black Forest Labs · `[OAI]` OpenAI · `[NB3]` Nano Banana 3 · `[MMX]` MiniMax-MCP · `[BP]` byteplus-sa (סיכום נגזר).
- `[S]` קטע מתוצאת חיפוש בלבד: "(לא אומת)". `[RV]` המחקר `research-video.md`.

### כללים שכל המקורות מסכימים עליהם
1. **פרטים נראים, לא מילים מופשטות.** במקום "cinematic" או "beautiful" כותבים אור, חומר, תנוחה ועדשה. [HF-PE][H3][BFL][KL][SD25][WF:product]
2. **תמונה→וידאו: מתארים את התנועה,** לא את מה שכבר בפריים. [HF-PE][BFL][XAI][WF:short-drama]
3. **עריכה = מה משתנה + מה נשאר.** משפט שינוי אחד ורשימת שימור. [HF-PE][OAI][NB3][BP][SD25][WF:thumb]
4. **לכל רפרנס מספר ותפקיד אחד,** ומה לא להעתיק ממנו. [OAI][NB3][SD25][WF:katana][OMNI]
5. **טקסט מדויק במירכאות,** גם בתמונה וגם בדיאלוג. החריג: ב-H3 הדיאלוג בתוך `<d>`. [OAI][NB3][BP][VEO][XAI][BFL][WF:short-drama]
6. **תנועת מצלמה עיקרית אחת בשוט קצר.** [KL][BFL][SD25][WF:faceless]
7. **ברוב המודלים אין שדה `negative_prompt`.** החרגות נכתבות בפרומפט. האם לכתוב "no X" או לנסח בחיוב תלוי במודל (טבלה בסוף). [HF-PE][BP][BFL][NB3]
8. **בטיחות:** בלי אנשי ציבור, תוכן מיני או סימני מסחר. אחרת העבודה נגמרת ב-`nsfw` או `ip_detected`. [HF-PE]

---

## 1. וידאו

### 1.1 Seedance 2.5 · Flash · Edit · omni_reference (`seedance_2_5` = `auto`, `seedance_2_5_flash`)
- **מתי:** מנוע הגמר הכללי. רק הוא משלב 4K, טיוטה→גמר, עריכה והמשך טייק. [CAT] ‏Katana נועל עליו כל וידאו חדש. [WF:katana] ‏Flash מיועד למעברים זולים. [CAT]
- **מבנה:** כותרת רפרנסים (מה כל `@imageN`, וזהות ובגדים מלאים "in every shot") ← אביזר ← סטייל וסצנה ← `Shot n (a-bs): role, framing, action` ← סגירה. [WF:katana] במתכונים: ביטים מתוזמנים, "One continuous shot. No cuts", מצב הפריים הראשון ורשימת "no" בסוף. [REC]
```
@image1 is [NAME]: face, hair, build and exactly these garments [list], in every shot. @image2 is the empty location plate.
[Subject] in [place], [event], [look].
Shot 1 (0-3s): [role], [framing], [one camera move], [action -> endpoint].
Shot 2 (3-6s): [...]
Sound: [ambience / SFX / "dialogue" / silence].
Keep identity, wardrobe and product identical throughout. No on-screen text, no captions, no logos, no extra limbs.
```
- **רפרנסים:** בפרומפט `@image1`. [WF:katana] כל תמונה נכנסת ל-`image_references`. ‏`start_image`/`end_image` רק כשהקליפ חייב להיפתח או להיסגר על התמונה הזאת בדיוק. עד 30 תמונות, 10 סרטונים ו-10 קטעי אודיו. ‏`t2v` דוחה מדיה. [CAT][HF-MC] ‏Flash: עד 10, 5 ו-5. [CAT]
- **טקסט בתמונה:** "No on-screen text, no subtitles, no captions…", חוץ מתווית המוצר. [WF:ugc] את "no subtitles / no BGM" חוזרים לכתוב פעם אחת בנעילה הגלובלית. [SD25]
- **עריכה/מסכה:** ‏`video_edit` מחויב לפי אורך המקור, ו-duration ו-aspect לא משפיעים. [CAT] באתר 480p–720p, ועדיף מקור עד 20 שניות. [CAT] נוסחה: מיקום + יעד + A→B + טווח זמן + רשימת שימור. [SD25] אין מסכה. כלי סימון (קופסה, חץ) מתועדים רק ב-Dreamina. ב-Higgsfield: אין תיעוד רשמי / NOT FOUND. [SD25] המשך טייק: `video_extension` + `extension_mode`. [CAT]
- **פרמטרים:**
  - משך 4–30 שניות (ברירת מחדל 5). 480p עד 4k (ברירת מחדל 720p). [CAT]
  - ‏`generate_audio` מופעל כברירת מחדל. בפלייטים מכבים. [CAT][WF:katana]
  - ‏`bitrate_mode: high`. ‏`draft: true` ← גמר תוך 7 ימים עם `draft_job_id`. [CAT]
  - ‏24fps. מחיר 16/7/3 קרדיט לשנייה ב-1080p/720p/480p (4K: 28; הצעת מחיר 13.12.2026, 10 שניות, 16:9). ‏Flash: רק 480p או 720p. [CAT]
- **אורך:** למודל: אין תיעוד רשמי / NOT FOUND. הכלל הכללי: עד כ-200 טוקנים. [HF-PE] ב-UGC דורשים 4–10 משפטים לכל קאט. [WF:ugc] כשיש workflow, הוא קובע.
- **שליליים:** אין שדה. "no …" בסוף הפרומפט עובד. [REC][SD25]
- **טעויות:**
  - רפרנס אודיו + `generate_audio: true` ← ‏nsfw ב-4 מתוך 4. [WF:katana]
  - חותמות זמן הן רמז לסדר. מחוות הגיעו באיחור של פי 1.5–2.7. [WF:katana]
  - הטייק מחזיר בערך שליש מאנרגיית המצלמה, ולכן כותבים עוצמה ("fast handheld push-in"). [WF:katana]
  - המודל משכפל מוצרים, ולכן כותבים "exactly ONE product". [WF:ugc]
  - קאטים דומים נמסים. בין קאטים כותבים `Hard cut to.` ומשנים POV ומרחק. [WF:ugc]
  - לא נותנים לו להמציא לוקיישן: לכל לוקיישן פלייט משלו. [WF:katana]
- **דוגמה רשמית (קטעים):** "One continuous shot. No cuts" · "one slow, steady camera push" · "End on a clean, stable product frame". [REC] ב-`/push-in` וב-`/whip-pan` המתכון הרשמי נעול על 2.0 — אנחנו כותבים את אותו שוט ב-Seedance 2.5. [REC]
- **מקורות:** CAT, WF:katana, WF:ugc, REC, SD25.

### 1.2 Happy Wan / Happy Wan Prime (`happy_wan`, `happy_wan_prime`)
- **מתי:** דרמה עם דיאלוג. טייק עד 45 שניות, עד 50 רפרנסים, דיבור מובנה. Prime לגמר, הרגיל לבלוקינג. [CAT] נעול ב-`/short-drama`. [WF:short-drama] מדריך של הספק: אין תיעוד רשמי / NOT FOUND. [RV]
- **מבנה (12 חלקים):** סאונד ← סטייל + תאורה ← עדשה ← רפרנסים + `Continuity:` ← `In frame only:` ← מצב פתיחה ← תקציב דיבור ← כוונה (עד 30 מילים) ← קצב ← שוטים ← Audio ← הגבלות. [WF:short-drama]
```
STRICT RULE: Absolutely no music, only diegetic sounds.
[Style line]. [Light: key source, where it falls, what stays dark].
Framed on the rule of thirds, with a light anamorphic lens character: softly oval out-of-focus highlights in the background, and a fine 35mm film grain.
Image reference 1 (character Mira): Mira, face, hair, body and clothes 100% as in the reference.
Continuity: [...]
In frame only: [who, side, depth]. Eyelines never at the camera.
Mira speaks aloud 2 times between 1.6s and 10.3s and never again.
S1 0.0-2.5s · [size], [camera], [height], [movement] · [action]
All speech is in English. Only the words inside double quotation marks are ever spoken aloud; every voice direction and every other word of this text stays silent.
S2 (1.6-3.5s) Mira to Daniel, a woman's voice of about 30, a low clear alto, tight and quiet: "..."
[No music of any kind; no added SFX; only diegetic sound.]
```
- **רפרנסים:** כותבים "image reference N", בלי `@`. רפרנס דמות הוא תמיד דף הדמות. [WF:short-drama] עד 50 תמונות. ‏`start_image` לא משתלב עם רפרנסים. בהמשך טייק הקליפ הקודם ראשון ב-`video_references`. [CAT]
- **טקסט בתמונה:** לא מבקשים, חוץ מאביזר מוגדר שהטקסט מופיע בפרומפט של התמונה שלו. [WF:short-drama]
- **עריכה/מסכה:** ‏`video_edit` (סרטון אחד) ו-`video_extend`. [CAT] מסכה: אין תיעוד רשמי / NOT FOUND.
- **פרמטרים:** 2–45 שניות (ב-workflow 4–44). 480p/720p/1080p, ברירת מחדל 720p. בלי 4K ובלי טיוטה. אודיו מופעל. ‏4 / 6.5 קרדיט לשנייה ב-1080p. [CAT][WF:short-drama]
- **אורך:** עד 20,000 תווים, יעד 13,300. שורת שוט עד 55 מילים, רפרנס עד 35, קאסט עד 170. [WF:short-drama]
- **שליליים:** בלוק הגבלות קבוע בסוף. [WF:short-drama]
- **טעויות:**
  - שניות פנויות מתמלאות במילים מומצאות. מתכננים כ-3 מילים לשנייה ו-2 שניות שקטות בסוף. [WF:short-drama]
  - אין זום. ב-9:16 אין פאן, טראק הצידה או קשת. [WF:short-drama]
  - תיאור חוזר של מה שבתמונה מצויר כגרסה שנייה של הדמות. [WF:short-drama]
  - הקול נשמר רק ב"כרטיס קול" מילולי זהה. שרשרת המשך: עד 2 קליפים, בלי start/end frame. [WF:short-drama]
- **דוגמה רשמית:** השורות הקבועות בתבנית הן מילה במילה. הדוגמה המלאה (13 שניות) לא נמצאת בתקציר: אין תיעוד רשמי / NOT FOUND בקבצים. [WF:short-drama]
- **מקורות:** WF:short-drama, CAT.

### 1.3 Kling 4.0 · Flash · video-edit · keyframes (`kling4_0`, `kling_4_0_flash`)
- **מתי:** קיפריימים מסודרים, עריכה, 4K ו-HDR. מקבל אש וקרבות ש-FLUX חוסם. ‏Flash הוא הבלוקינג הזול ביותר (1.5 קרדיט לשנייה). [CAT] המנוע של Enhance Video. [WF:enhance]
- **מבנה ("motion-first"):** פורמט ומשך ← פריים פתיחה ← התחלה, התפתחות וסיום של הפעולה ← תנועת מצלמה אחת ← סביבה ← אור ועדשה ← המשכיות ← הגבלות נחוצות. [KL]
```
[Duration]-second [format] shot. Opening frame: [subject + position].
[Subject] [begins], [develops], [completes the action].
Camera: [one movement], [speed]. Environment: [motion].
Light: [source, color, lens, time of day].
Keep [identity / product / logo] unchanged. No extra subjects, no text, no watermark.
```
- **רפרנסים:** לפי סוג ומספר: "image 1", "video 1", "audio 1". ‏Elements: `<<<id>>>` + הפרמטר `elements`. [KL] ב-Higgsfield: `start_image`/`end_image`, ו-`image_references` עד 10 (ב-i2v פריימי ביניים לפי סדר). ‏`video_references` עד 5 (בעריכה הבסיס ראשון). ‏`kling_element_ids` עד 7. [CAT] תחביר Element ב-Higgsfield: אין תיעוד רשמי / NOT FOUND. ‏Flash i2v: פריים ראשון בלבד. [KL]
- **טקסט בתמונה:** כותרת עד 3 מילים, פעם אחת. לכתוביות: "no burned-in subtitles, clean frame". [KL] ‏Kling צורב דיאלוג במירכאות ככתוביות, ולכן מסיימים ב-"no captions or subtitles". [WF:enhance]
- **עריכה/מסכה:** `mode: video-edit`. תבנית Enhance: `VIDEO / SHOTS / DIALOGUE / TEXT / SOUND`. [WF:enhance] מסכה: אין תיעוד רשמי / NOT FOUND.
- **פרמטרים:** 3–30 שניות (ברירת מחדל 10). 720p/1080p/4k (ברירת מחדל 1080p). ‏`dynamic_range: hdr` רק ב-1080p/4K. **אין פרמטר אודיו.** ‏Flash: ‏720p, 3–20 שניות, בלי HDR. [CAT][KL]
- **אורך:** ב-Enhance עד כ-2,840 תווים (בלוק עד 1,650). [WF:enhance] אחרת: אין תיעוד רשמי / NOT FOUND.
- **שליליים:** רק החרגות שמונעות כשל צפוי, בלי רשימות ארוכות. [KL]
- **טעויות:**
  - כמה פעלי מצלמה בשוט של 5 שניות. תנועה גדולה + מצלמה אגרסיבית + שינוי סצנה יחד. [KL]
  - משך שכתוב רק בפרומפט. חייבים לקבוע `duration`. [KL]
  - ב-Enhance: ‏cinematic/vivid/moody משנות גרייד. ‏soft/hazy מרונדרות כפרטים רכים. מקור 720px ומעלה, חלקים עד כ-15 שניות, הצבע לא נשמר. [WF:enhance]
- **דוגמה רשמית:** "Use Kling 4.0 to generate a 20-second cinematic video. A mech warrior drops from high above and slams into the ground. The shockwave instantly sends rubble and dust flying as the camera pushes in fast to emphasize the impact." [KL]
- **Kling 3.0 Omni:** ‏`multi_shots` + `multi_prompt` (פרומפט ומשך לכל שוט). [CAT] דוגמה רשמית: RV §1. [KL]
- **מקורות:** KL, CAT, WF:enhance.

### 1.4 Veo 3.1 (`veo3_1`, `veo3_1_lite`)
- **מתי:** שוט "גיבור" קצר וריאליסטי עם סאונד. [CAT]
- **מבנה:** "[Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]". הצילום (Cinematography) הוא הכלי החזק ביותר. כמה שוטים בטייק: `[00:00-00:02]`. [VEO]
```
[Shot + camera move], [subject], [action], [context]. [Style, light, mood].
A woman says, "We have to leave now." SFX: [sound]. Ambient noise: [soundscape].
```
- **רפרנסים:** ב-Higgsfield רק `start_image` אחת. אין רפרנסים ואין פריים סיום. ‏Lite: פתיחה וסיום. [CAT] ‏"Ingredients" (3 תמונות) קיים ב-Vertex [VEO], אבל לא ב-Higgsfield. [CAT]
- **טקסט בתמונה / אורך:** אין תיעוד רשמי / NOT FOUND.
- **עריכה/מסכה:** אין ב-Higgsfield. [CAT]
- **פרמטרים:** 4, 6 או 8 שניות (ברירת מחדל 8). ‏`quality` basic/high/ultra (ברירת מחדל basic). ‏`variant` ברירת מחדל fast. לגמר: veo-3-1-preview עם high/ultra. 16:9 או 9:16. אודיו מובנה. [CAT]
- **שליליים:** מתארים את המצב הרצוי: "a desolate landscape with no buildings or roads", ולא "no man-made structures". [VEO]
- **טעויות:** משך שאינו 4/6/8. שוכחים להחליף את ברירות המחדל fast/basic בגמר. [CAT]
- **דוגמה רשמית:** "Medium shot, a tired corporate worker, rubbing his temples in exhaustion, in front of a bulky 1980s computer in a cluttered office late at night. The scene is lit by the harsh fluorescent overhead lights and the green glow of the monochrome monitor. Retro aesthetic, shot as if on 1980s color film, slightly grainy." [VEO] (דוגמת timestamp: RV §3.)
- **מקורות:** VEO, CAT.

### 1.5 Cinema Studio 4.0 (`cinematic_studio_video_4_0`)
- **מתי:** "במאי" אוטומטי עם בקרות מצלמה, תאורה, ז'אנר ותקופה. יחד עם Seedance 2.5 ב-1080p, הכי יקר (16 קרדיט לשנייה). [CAT]
- **רפרנסים:** `start_image`/`end_image` רק ב-omni_reference. עד 30 תמונות, 10 סרטונים ו-10 קטעי אודיו. [CAT] תחביר בפרומפט: אין תיעוד רשמי / NOT FOUND.
- **עריכה:** `video_edit` ו-`video_extension`. אין מסכה. [CAT]
- **פרמטרים:** 4–30 שניות. עד 1080p, בלי טיוטה. אודיו מופעל. ‏`light_custom`: רשימה שהמקור הראשון בה הוא ה-key. [CAT]
- **טעויות:** ממציאים `camera_model_id` או `genre_id`. ה-API לא מחזיר אותם: משאירים null ומביימים בפרומפט. [CAT]
- **מבנה / טקסט / אורך / שליליים / דוגמה:** אין תיעוד רשמי / NOT FOUND. ידוע רק שיש "automatic prompt direction". [CAT]
- **Cinema Studio 3.5:** חובה `prompt_language: "en"` (ברירת המחדל zh). ‏`multi_prompt` עד 6 שוטים. ‏`style_prompt` עד 2,000 תווים. [CAT]
- **מקורות:** CAT.

### 1.6 Gemini Omni Flash 1.2 (`gemini_omni_flash_1_2`)
- **מתי:** אודיו של Google, 4K, המשך קליפ (`extend`), עריכה עם רפרנסים. [CAT]
- **מבנה:** אין נוסחה. שפה טבעית, בלי `task` (גיבוי בלבד). [OMNI]
```
[0-3s] [continuous shot, subject, action]. [3-6s] [next action].
In a single unbroken scene. No dialogue or voiceover. No text overlay on screen.
```
- **רפרנסים:** שפה טבעית לפי סדר, בלי תגיות: "the puppy from the first reference image". כשהתמונה לא אמורה לפתוח את הקליפ: "Do not use the reference image as the literal starting frame." [OMNI] ב-Higgsfield: 7 תמונות ו-3 סרטונים. [CAT] בסקיל הרשמי: 7 תמונות וסרטון אחד, ועם סרטון רק 5 תמונות. [HF-MC] יש סתירה, ולכן בודקים בסכמה. ב-1.1 לא מערבבים חריצי פריים עם חריצי רפרנס. [HF-MC]
- **טקסט בתמונה:** "No text overlay on screen." [OMNI]
- **עריכה:** "Edit the previous video by describing only the changes to make." קצר וממוקד. [OMNI] מסכה: אין תיעוד רשמי / NOT FOUND.
- **פרמטרים:** 3–15 שניות, 360p–4K, רק 16:9 או 9:16. ‏extend מוסיף 3–10 שניות לקליפ של 1–30 שניות. [CAT]
- **אורך:** בעריכה: "Overly lengthy descriptions can confuse the diffing engine." [OMNI] אחרת: אין תיעוד רשמי / NOT FOUND.
- **שליליים:** איסורים ישירים ("No dialogue or voiceover."). [OMNI]
- **טעויות:** בלי הוראה המודל מכניס קאטים. לשוט רציף: "In a single unbroken scene...". [OMNI]
- **דוגמה רשמית:** "[0-3s] A continuous handheld shot of a woman in a red coat standing still on a snowy city sidewalk looking forward. [3-6s] She slowly opens a bright yellow umbrella as soft snowflakes fall around her." [OMNI]
- **מקורות:** OMNI, CAT, HF-MC.

### 1.7 MiniMax H3 (`minimax_h3`, `minimax_h3_max`)
- **מתי:** ‏2K זול (2 קרדיט לשנייה), קיפריימים, רפרנסי תמונה, וידאו ואודיו. [CAT] נעול לבלוקים ב-`/faceless-video`. [WF:faceless]
- **מבנה אצל הספק:** [H3]
```
integrated_multimodal_description: [Shot 1] [Style], [opening composition]. [Action; camera move as a sentence]. [Shot 2] At 00:05.000, the camera cuts to [...]

overall_soundscape: [1-4 sentences]

non_diegetic_music: [1-3 sentences] or N/A
```
**מבנה ב-Higgsfield (faceless):** `Style:` ← `PALETTE LOCK:` ← "A single 10-second scene of FIVE hard-cut shots" ← `REFERENCES:` ← `SHOT 1 — 0.0s to 2.0s — …` + `HARD CUT.` ← `AUDIO:` ← `NEGATIVE:`. [WF:faceless]
- **רפרנסים:** אצל הספק `<Picture N>`, ‏`<Subject N>`, ‏`<Video N>`, ‏`<Audio N>`. [H3] ב-Higgsfield: `@Image1 = LOCATION (...)`, אחר כך דמויות ואביזרים, עד 7, ב-`image_references`. [WF:faceless] ‏Max: עד 12. [CAT]
- **טקסט בתמונה:** אצל הספק במירכאות, מילה במילה. [H3] ב-workflow הטקסט לא אמין, ולכן סמלים (⚠ $ ✓). [WF:faceless]
- **עריכה:** ‏Ref2VA עם `[video editing]`. [H3] ב-Higgsfield: אין תיעוד רשמי / NOT FOUND.
- **פרמטרים:** ‏2K, 4–15 שניות, batch 1–4. [CAT] ב-workflow: `duration: 10`, רק 16:9 או 9:16. [WF:faceless] ‏Max: ‏480p או 768p. [CAT]
- **אורך:** אין מגבלה מתועדת. המדריך ארוך ומובנה. [H3]
- **שליליים:** שורת `NEGATIVE:`. [WF:faceless]
- **טעויות:** אין חותמת זמן לשוט הראשון. דיאלוג רק בתוך `<d>[English] …</d>`. [H3] כשחוזרים פחות קאטים, מייצרים מחדש פעם אחת עם הקאטים כתובים. [WF:faceless]
- **דוגמה רשמית:** "integrated_multimodal_description: [Shot 1] Live-action, cinematic, a medium-wide shot frames a baker opening the shutters of a small street bakery before sunrise. The camera pushes in with small amplitude at slow speed as the middle-aged baker with a calm, slightly raspy voice (S1) … says: <d>[English] First batch of the morning.</d> …" (המלאה: RV §6). [H3]
- **מקורות:** H3, WF:faceless, CAT.

### 1.8 MAGI-2 (`magi_2`)
- **מתי:** אודיו מובנה במחיר נמוך (2.5 קרדיט לשנייה). איטי. [CAT]
- **מבנה:** ‏JSON caption עם `global_layer` ו-`timeline_segments[]`, אירוע עיקרי אחד בכל סגמנט. **זה Preview (10 שניות).** למודל ב-Higgsfield: אין תיעוד רשמי / NOT FOUND. [MAGI]
- **טקסט:** לפחות שנייה אחת שבה הטקסט כמעט סטטי. [MAGI] · **שליליים:** "Positive-State", שפה חיובית בלבד. [MAGI] · **אורך:** "a short hand-written prompt underuses it". [MAGI]
- **פרמטרים:** 4–30 שניות, 1080p קבוע, seed. [CAT]
- **רפרנסים / עריכה / טעויות / דוגמה ל-Higgsfield:** אין תיעוד רשמי / NOT FOUND.
- **מקורות:** MAGI, CAT.

### 1.9 Wan 3.0 / Prime (`wan3_0`, `wan3_0_prime`)
- **מה ידוע:** `enable_thinking` לשיפור ההיצמדות. פריים ראשון ואחרון. 2–30 שניות, עד 1080p. עד 10 תמונות, 5 סרטונים ו-5 קטעי אודיו. 3 / 5.5 קרדיט לשנייה. [CAT] ב-`/shorts` מוגדר כאפשרות "Basic": ‏720p, ‏30fps. [WF:shorts]
- **כל שדות הפרומפט:** אין תיעוד רשמי / NOT FOUND. ההנחיות של Wan 2.2 שייכות למודל אחר ולא מועברות. [RV]

### 1.10 Grok Video 1.5 (`grok_video_v15`)
- **מתי:** תנועה נועזת או מסוגננת מפריים פתיחה. [HF-MC]
- **מבנה:** ב-i2v רק תנועה וסאונד. שוט רציף: "It's one continuous shot that starts from the picture, with the same face, hair, clothes, and surroundings throughout, and no cut to anywhere else." [XAI]
- **רפרנסים:** ב-API: `<IMAGE_0>`, ‏`<AUDIO_0>` (ממוספרים מ-0). [XAI] ב-Higgsfield: `start_image` **או** עד 7 `image_references`, לא שניהם. אודיו אחד, ורק עם תמונה. [CAT][HF-MC] האם התגיות עובדות ב-Higgsfield: אין תיעוד רשמי / NOT FOUND.
- **טקסט:** "No words, letters, captions, or logos anywhere." [XAI]
- **פרמטרים:** 2–15 שניות. עד 1080p, אבל 1080p לא עובד עם מדיית רפרנס. [HF-MC][CAT]
- **אורך:** אין תיעוד רשמי / NOT FOUND. משך לדיאלוג: min(15, max(5, ceil(words/3 + lines + 1))). [XAI]
- **שליליים:** "Nobody else speaks, and there's no music." [XAI]
- **טעויות:** בלי שם מקום מפורש, הסצנה נחתכה למקום אחר אחרי חצי שנייה. כותבים את המקום ומבקשים שוט רציף. [XAI]
- **עריכה/מסכה ב-Higgsfield:** אין תיעוד רשמי / NOT FOUND.
- **דוגמה רשמית:** "The character from <IMAGE_0> comes to life and talks to the camera, keeping the exact look and art style of its picture. It says, in the voice from <AUDIO_0>: "<line>" The speaker's mouth moves with the words. Nobody else speaks, and there's no music." [XAI]
- **מקורות:** XAI, CAT, HF-MC.

### 1.11 FLUX 3 Video (`flux_3_video`, `flux_3_video_edit`)
- **מתי:** סטוריבורד של כמה פריימים, המשך וידאו, 4K עם אודיו. [CAT]
- **מבנה:** פריים פתיחה ← סיבה נראית ← תגובה פיזית ← תוצאה ← המשכיות ← אודיו. אירוע אחד, פעולה אחת ומצלמה אחת. [BFL]
```
Opening frame: [composition, subject, setting, light]. [Visible cause] makes [physical response]. It ends on [one stable final state]. One continuous unbroken take, same set and geometry, no cuts. Audio: [material sounds]. No on-screen text, no subtitles.
```
- **רפרנסים:** קיפריימים מופיעים על המסך פיקסל-מדויק. מקור השראה מתארים במילים. [BFL] ב-Higgsfield: פתיחה וסיום + עד 10 פריימי ביניים, ו-continuation. [CAT]
- **טקסט:** טיפוגרפיה, כתוביות ולוגואים שומרים לפוסט. [BFL]
- **עריכה:** `flux_3_video_edit` עורך בטקסט את 15 השניות הראשונות. [CAT] כללי פרומפט לעריכה: אין תיעוד רשמי / NOT FOUND.
- **פרמטרים:** 5–20 שניות, 720p עד 4K. [CAT] · **אורך:** אין תיעוד רשמי / NOT FOUND.
- **שליליים:** "no on-screen text, no subtitles". [BFL]
- **טעויות:** סתירות (מצלמה נעולה + tracking, או טייק רציף + קאטים). אחרי שתי החטאות משנים קונספט, לא תארים. [BFL] הפילטר דחה קרבות ואש. [CAT]
- **דוגמה רשמית:** "A weather presenter on camera in front of a stylized storm map, speaking directly to the lens: "Storm season is here, and this time, we're ready." Confident delivery, clean studio lighting. No on-screen text, no subtitles." [BFL]
- **מקורות:** BFL, CAT.

### 1.12 Genjutsu (`hf_mult_motion_control`, `hf_mult_replace_object`, `_flash`)
- **מתי:** העברת תנועה מסרטון לדמויות מתמונות, או החלפת אובייקט בסרטון. [WF:genjutsu]
- **מבנה:** משפט אחד, לכל היותר שניים, עד 40 מילים. המדיה נושאת את הזהות והתנועה. [WF:genjutsu]
- **רפרנסים:** תמונות ב-role `image` + בדיוק סרטון אחד ב-role `video`. ‏Motion: ‏1–49 תמונות (Lite: עד 10, ופלט עד 15 שניות). ‏Replace: ‏1–30 תמונות, סרטון של 4–30 שניות. [WF:genjutsu][CAT] תחביר בפרומפט: אין תיעוד רשמי / NOT FOUND.
- **טעויות:**
  - סרטון מניע קצר מכ-4 שניות נדחה. שניות לא שלמות או 25–60fps יוצאים יקרים ומשובשים: מעבירים ל-24fps. [WF:genjutsu]
  - טקסט צרוב בסרטון מועתק משובש. עם שני מבצעים התפקידים מתחלפים. הבגדים נסחפים. [WF:genjutsu]
- **טקסט / שליליים / מסכה / דוגמה:** אין תיעוד רשמי / NOT FOUND.

### 1.13 Isekai (`cameo`) · Intone (`intone`) · Lipsync (`sync_so`)
- **Isekai:** מחליף אנשים בסרטון של 4–30 שניות באנשים מתמונות. **רק בהסכמת המצולמים.** [CAT]
- **Intone:** ‏1–2 דמויות מדברות 1–6 הקלטות (2–30 שניות), תמונת לוקיישן, עד 5 שוטים. או: סנכרון שפתיים לסרטון קיים. עד 1080p. [CAT]
- **Sync Lipsync 3:** סגמנטים, בחירת דובר פעיל, `sync_mode`. [CAT]
- **כל שדות הפרומפט בשלושתם:** אין תיעוד רשמי / NOT FOUND.

---

## 2. תמונה

### 2.1 GPT Image 2 / 2.6 Sunburst / 2.6 Flare (`gpt_image_2`, `gpt_image_2_6` = `auto`, `gpt_image_2_6_flare`)
- **מתי:** ‏2.6 Sunburst הוא ברירת המחדל: מוצר, עריכה, טקסט, עיצוב, GIF ו-SVG. נאמן לזהות. ‏Flare נאמן לסטייל (אנימה, קומיקס). ‏GPT Image 2 זכאי ל-Unlimited. [CAT]
- **מבנה:** רקע ← נושא ← פרטים ← הגבלות ← ייעוד (פרסומת, UI). במשימה מורכבת: מקטעים עם תוויות. [OAI] במתכונים: תפקיד הרפרנס ← רשימת שימור ← תאורה כמו בצילום. [REC]
```
Image 1: [edit target]. Image 2: [style reference].
[Scene]. [Subject] with [key details]. [Framing, angle, light].
Text (EXACT, verbatim, no extra characters): "[copy]" in [font, size, color, placement].
Use: [ad / UI mock]. Keep [preserve list] unchanged.
```
- **רפרנסים:** "Image 1: … Image 2: …" לפי מספר ותפקיד. [OAI] ב-Katana: `@image1` לסטייל, `@image2` ללוקיישן. [WF:katana] ‏2.6 ו-Flare: עד 16 ב-`image_references`. ‏GPT Image 2: אחד. ‏SVG: בלי רפרנסים. [CAT][HF-MC]
- **טקסט בתמונה:** במירכאות או ב-CAPS. מילים קשות מאייתים אות אחר אות. "Ensure text appears once and is perfectly legible." [OAI] באריזה: "never invent, translate, or substitute words or characters". [REC]
- **עריכה/מסכה:** "change only X" + "keep everything else the same", ובכל סבב חוזרים על רשימת השימור. [OAI] מסכת alpha קיימת ב-API, אבל ל-2.6 ב-Higgsfield אין role של מסכה. [OAI][CAT]
- **פרמטרים:** ‏**GPT Image 2: ברירת המחדל `quality: low`, ולכן תמיד `high`.** ‏2.6: ברירת מחדל medium (עד max). ‏Flare: ברירת מחדל low. [CAT] במתכונים: `quality: high`, ‏2k. [REC][WF:ugc] ‏GIF: `output_format: gif`. ‏Flare נבחר לפי מזהה מודל, לא לפי `variant`. [HF-MC]
- **אורך:** אין תיעוד רשמי / NOT FOUND. הכלל הכללי: עד כ-200 טוקנים. [HF-PE]
- **שליליים:** אין שדה. "Do not add: extra characters, props…". [OAI]
- **טעויות:** מפרטי מצלמה מיושמים באופן רופף. מעל 2560x1440 ניסיוני. [OAI] יורשים זווית עקומה מתמונת המוצר: "do not inherit that viewpoint: straighten the product". [REC]
- **דוגמה רשמית:** "Create a photorealistic candid photograph of an elderly sailor standing on a small fishing boat. … Shot like a 35mm film photograph, medium close-up at eye level, using a 50mm lens. … No glamorization, no heavy retouching." (המלאה: research-image §1) · "Remove the flower from man's hand. Do not change anything else." [OAI]
- **מקורות:** OAI, CAT, REC, HF-MC.

### 2.2 Nano Banana 3 / Pro / 2.1 (`nano_banana_3`, `nano_banana_pro`, `nano_banana_2_1`)
- **מתי:** ‏NB3: ‏8K, ‏SVG, שקיפות, מסכה, רפרנסי וידאו. ‏2.1: דמות מצוירת חדשה, לא צילום ולא טקסט מדויק. ‏Pro: טקסט ודיאגרמות. [CAT] ‏Pro נעול ב-`/product-photoshoot` וב-`/thumbnail-generation`. [WF:product][WF:thumb]
- **מבנה:** "[Subject] + [Action] + [Location/context] + [Composition] + [Style/specs]". סצנה מסופרת, לא מילות מפתח. עריכה: "[Change] + [Target] + [Material/color details] + [Keep clause]". [NB3]
```
IMAGE REFERENCES: image 1 = [role]; image 2 = [role].
[Subject] [action] in [location], [composition], [style/camera/light].
Text: "[exact string]" in [named font], #[HEX].
Keep [elements] unchanged. Change nothing else.
```
- **רפרנסים:** לפי מספר ("image 2"), מיקום או סימון צבעוני ("circled in red"). לכל אחד תפקיד, ומה לא להעתיק. [NB3] מניפסט בשורה הראשונה: `IMAGE REFERENCES: image 1 = CHARACTER 1 face reference; image 2 = brand logo.` [WF:thumb] מקסימום: ‏nano_banana 8, ‏Pro 14, ‏2.1 ו-NB3 14 (‏NB3 גם 10 סרטונים). [CAT]
- **טקסט בתמונה:** כל מחרוזת במירכאות, ‏HEX, גופן בשם. ‏2K לטקסט צפוף, thinking ברמה high. [NB3]
- **עריכה/מסכה:** ‏**NB3: לבן = עורכים, שחור = משאירים.** ‏PNG ללא אובדן, בדיוק באותו גודל. בסיס אטום עד 2K. מסכה אחת בכל סבב, ולא יחד עם רפרנסי וידאו. [NB3][CAT] צבע המסכה ב-2.1 וב-Pro: אין תיעוד רשמי / NOT FOUND.
- **פרמטרים:** ‏`/product-photoshoot`: `resolution: "2k"`, הפרומפט מסתיים בשורה `resolution: 2k`, מדיה ב-`image_references`. [WF:product] ‏`/thumbnail-generation`: תמיד `resolution: "4k"` (ברירת המחדל 1k). [WF:thumb]
- **אורך:** אין תיעוד רשמי / NOT FOUND.
- **שליליים:** ניסוח חיובי ("empty cobblestone street"). ‏"no" רק להחרגה נקייה ("no logos, no watermarks") ולהסרה. [NB3] ב-`/product-photoshoot`: בלוק `[AVOID]` אחד. [WF:product]
- **טעויות:** עריכה שינתה אזורים אחרים: מוסיפים keep clause, ואם זה ממשיך עוברים למסכה. שרשרת ארוכה מורידה איכות: מסתעפים 1–2 צעדים ממאסטר. [NB3] ‏2.1 נותן פנים גנריות. [WF:katana] ‏`nano_banana_2` מגיש למעשה Pro. [HF-MC]
- **דוגמה רשמית:** "A matte ceramic espresso cup with a thin gold rim, steam rising from fresh crema, resting solidly on a travertine counter in morning window light. Low angle, cup in the left third with clean space on the right for copy." [NB3] מדריך נפרד ל-Pro ול-2.1: אין תיעוד רשמי / NOT FOUND.
- **מקורות:** NB3, CAT, WF:product, WF:thumb, WF:katana.

### 2.3 Seedream 5.5 (`seedream_5_5`; גם `seedream_v5_pro`)
- **מתי:** דף דמות (לא Realism), ועריכה שמשאירה את כל השאר זהה, כולל פנים בתמונה אמיתית. 1k–4k, ‏PNG שקוף. [CAT] ב-Katana: הדמיון הכי טוב, אבל נסחף. [WF:katana]
- **מבנה:** "Task > Subject and scene > Composition > Visual style > Constraints". [BP]
```
References: @Image 1 = [role]; @Image 2 = [role].
Task: [result or edit]
Subject: [most important first, 2-3 stable attributes]
Setting: / Composition: / Style: / Lighting:
Text in image: "[exact text]" on [surface]
Constraints: [inline; "plain surface with nothing printed" when no text]
```
- **רפרנסים:** `@Image 1`, `@Image 2` לפי סדר, כמוסכמה ולא כטוקן של ה-API. מצמידים כל רפרנס למקום שבו הוא משפיע. עד 10. [BP] ב-`/brand-asset-creation` מספרים מ-`Image0`. [WF:brand]
- **טקסט בתמונה:** מירכאות כפולות. טקסט קטן לא יציב. [BP]
- **עריכה/מסכה:** ארבע פעולות: הוספה, מחיקה, החלפה, שינוי. סימון במסגרות צבעוניות + תיאור, או `bbox` בסקאלה 0–1000. [BP] מסכה בינארית ב-Higgsfield: אין תיעוד רשמי / NOT FOUND.
- **פרמטרים:** דף דמות: ‏2K, ‏16:9. פנים ותלבושות: 3:4. [WF:charsheet] ‏faceless: `resolution: "1k"`. [WF:faceless] אין 4:5. [WF:thumb]
- **אורך:** 30–100 מילים, עד 4,000 תווים. [BP] לוקיישן ב-short-drama: ‏350–600 תווים בסינית, פתיחה ב-`电影剧照，` וסיום ב-`画面中没有任何人，没有人影。` [WF:short-drama]
- **שליליים:** אין שדה. כותבים בפרומפט, אבל שלילה לא מוחקת נטייה חזקה. [BP] ‏short-drama: המודל מתעלם מ-"no/not/without", ולכן חיובי בלבד. [WF:short-drama] ‏UGC ו-faceless כן כותבים "no …". [WF:ugc][WF:faceless]
- **טעויות:** משטחים גנריים (צנצנת, שלט) מצמיחים טקסט מזויף. [BP]
- **דוגמה רשמית:** "KEEP EXACTLY the framing, composition, slot layout, camera distances, poses, identity, body, product geometry and real label. Change only micro-realism: natural skin/material texture, gentle daylight and fine sensor noise, authentic phone photo, deep focus. … Avoid waxy skin, beauty filters, oversaturation, HDR glow, oversharpening and cinematic bokeh. No added watermark or text." [WF:ugc]
- **מקורות:** BP, CAT, WF:ugc, WF:short-drama, WF:charsheet, WF:faceless, WF:brand.

### 2.4 FLUX 3 Image / 3.1 Image (`flux_3_image`, `flux_3_1_image`)
- **מתי:** מיקום מדויק עם bounding boxes (עד 32), מסכה, עד 10 רפרנסים, 4K. [CAT]
- **רפרנסים:** עד 10 (‏9 עם מסכה). [CAT] ‏bbox: ‏`[y_min, x_min, y_max, x_max]` בטווח 0–1. דוגמה: `{"id": "obj_1", "desc": "a red hot-air balloon", "bbox": [0.08, 0.10, 0.45, 0.42]}`. [BFL]
- **מסכה:** ‏**3.1: לבן = משתנה, שחור = נשאר.** הפלט שומר על גודל התמונה הראשונה. [CAT]
- **טעויות:** ‏`flux_3_image` לקח כ-7 דקות לתמונה. [WF:katana] ‏3 Image Klein בלי upsampler נותן תוצאות חלשות. [BFL] האם `flux_3_image` הוא Klein: אין תיעוד רשמי / NOT FOUND.
- **מבנה / טקסט / אורך / שליליים / דוגמה:** אין תיעוד רשמי / NOT FOUND ("A general FLUX 3 prompting guide is not included yet"). [BFL]
- **FLUX.2 (`flux_2`, מודל נפרד):** "[Subject] + [Action/Pose] + [Style/Medium] + [Context/Setting] + [Lighting] + [Camera/Technical]". בלי negative prompts. 30–80 מילים. טקסט במירכאות, 1–4 מילים. [BFL]
- **מקורות:** CAT, BFL.

### 2.5 Ideogram 4.6 / 4.5 / Vector (`ideogram_4_6`, `ideogram_4_6_precise_edit`, `ideogram_vector`)
- **מתי:** טיפוגרפיה, מסכה, 2K או 4K. ‏Vector: יצירת SVG או המרה לווקטור. [CAT]
- **מבנה:** "Start with plain language" (לא אומת). ‏4.0 אומן על JSON עם השדות high-level description, style description ו-compositional deconstruction (לא אומת). [S] הסכמה: אין תיעוד רשמי / NOT FOUND.
- **רפרנסים:** עד 5. הראשונה היא המקור. [CAT] תחביר: אין תיעוד רשמי / NOT FOUND.
- **טקסט:** "Put any text you want in the image in quotation marks, near the start" (לא אומת). טקסט שאינו לטיני: מילה או שתיים (לא אומת). [S]
- **מסכה:** ‏**ב-Higgsfield: שחור = עורכים, לבן = משאירים** (הפוך מ-NB3 ומ-FLUX 3.1). חייבת להתאים למקור. ב-Precise Edit יש `context_window`. [CAT]
- **פרמטרים:** `magic_prompt` auto/on/off (ברירת מחדל auto). ב-4.6: `background: transparent`. [CAT]
- **שליליים:** ‏Magic Prompt הופך לעיתים שלילה לחיוב (לא אומת). [S]
- **טעויות:** ‏4.5 לא כיבד "no-text" והעתיק תכונות מדמות הרפרנס. [WF:katana]
- **אורך / דוגמה:** אין תיעוד רשמי / NOT FOUND.
- **מקורות:** CAT, S, WF:katana.

### 2.6 Recraft V4.1 (`recraft_v4_1`)
- **מתי:** לוגו, אייקונים, וקטור ונכסי מותג. לא לאנשים. [CAT] המחולל היחיד ללוגו SVG ב-`/brand-asset-creation`. [WF:brand]
- **מבנה:** סוג סימן ← מנגנון מרכזי ← לוגיקת צורה ← רישום סגנוני ← פלטה ← קומפוזיציה ← סיומת קבועה. רעיון אחד, בלי שם המותג. [WF:brand]
```
[Mark type] of [central mechanism], [shape logic], [style register], locked primary tone with locked accent on locked background, [composition]. Flat vector design, clean lines, no shadows, no texture, no text. Clean editable vector paths, SVG-friendly, minimal anchor points.
```
- **רפרנסים:** **אין. פרומפט בלבד, והמודל דוחה מדיה.** [CAT][HF-MC]
- **טקסט:** בלוגו: "no text" בסיומת. [WF:brand] טקסט בלוגו במירכאות (לא אומת). [S]
- **עריכה/מסכה:** אין. [CAT]
- **פרמטרים:** `model_type` standard / vector / utility / utility_vector. ‏`colors` עד 10 hex (בלוגו 1–3). ‏`background_color`. ‏3 מועמדים עם פרמטרים זהים, כל אחד `count:1`. [CAT][WF:brand]
- **אורך:** ‏V4: עד 10,000 תווים (לא אומת). [S]
- **שליליים:** ב-V4 אין שדה negative (לא אומת). [S] החרגות בסיומת. [WF:brand]
- **טעויות:** hex בתוך הטקסט: אסור, רק ב-`colors`. בווקטור אסור lens, camera, lighting, grain ו-3D. [WF:brand]
- **דוגמה רשמית (סיומת monoline):** "Monoline vector design, uniform stroke weight, rounded line caps, no fills, no shadows, no texture, no text. Clean editable vector paths, SVG-friendly, minimal anchor points." [WF:brand]
- **מקורות:** WF:brand, CAT, HF-MC, S.

### 2.7 Kling Image 4.0 / O1 (`kling_image_4_0`, `kling_omni_image`)
- **מה ידוע:** ‏4.0: עד 10 רפרנסים, בפרומפט `@image_N`. ‏Elements: `@element_N`. ‏2k/4k/8k, ‏`kling_element_ids`. ‏O1: עד 10, ‏1k/2k. [CAT] דוגמה ל-O1: "Change the style of Image 1 to that of Image 2" (לא אומת). [S]
- **מבנה / טקסט / מסכה / אורך / שליליים / טעויות:** אין תיעוד רשמי / NOT FOUND.

### 2.8 Soul 2.0 / Soul Cinema / Soul ID (`soul_2`, `soul_cinematic`, `soul_cast`, `soul_location`)
- **מתי:** ‏Soul 2.0: אדם פוטוריאליסטי חדש מטקסט. לא לחפצים, לא לעריכה ולא לשמירת פנים מרפרנס. ‏Soul Cinema: סטילס ופלייטים קולנועיים. [CAT] ‏Location: סביבות בלי אנשים. ‏Cast: טקסט בלבד, ‏16:9. [HF-MC]
- **מבנה:** ‏Soul 2.0 ב-Ad Multiplier: פסקה אחת של 140–190 מילים. הסדר: נושא ותנוחה ← בגדים עד הנעליים ← סטודיו לבן ← אור ← מצלמה. [WF:admult] פנים ב-short-drama, מילה במילה: [WF:short-drama]
```
front-view shot, face close up of a [ADJECTIVE] [AGE] [ORIGIN], with [FACE], [IDENTITY DETAILS, ]natural skin texture, and [HAIR]. [PRONOUN] has [LOOK], wearing a simple neckline outfit. Head-and-shoulders, whole head and hair visible, seamless bright white studio backdrop, soft even light on both sides of [her] face, neutral colour, true-to-life realism, gaze locked on the lens.
```
- **רפרנסים:** ‏Soul 2.0: תמונה אחת. ‏`style_id` עובד עם `soul_id`, לא עם רפרנס תמונה. ‏Location ו-Cast בלי מדיה. ‏Soul Cinema: עד תמונה אחת. [CAT][WF:katana][HF-MC] תחביר: אין תיעוד רשמי / NOT FOUND.
- **פרמטרים:** `quality` 1.5k או 2k. ‏Soul Cinema מוסיף 21:9. ‏0.12 קרדיט לתמונה. ‏Soul ID: ‏5–20 תמונות אימון (8–12 הכי טוב), פנים ברורות, אדם אחד בתמונה. [CAT][HF-MC]
- **אורך:** 140–190 מילים. [WF:admult] "focused, shorter prompts" (לא אומת). [S] יש סתירה: הולכים לפי ה-workflow.
- **שליליים:** חיובי בלבד. המודל מתעלם מ-"no/not/without". [WF:short-drama]
- **טעויות:** בפרומפט פנים לא כותבים "portrait" או "photo". [WF:short-drama] ‏Soul Cinema צייר אדם ב-6 מתוך 8 פלייטים, והתעלם מסגנונות מצוירים. [WF:katana] ל-Soul 2.0 אין prompt enhancer בקונקטור הזה. [WF:admult]
- **טקסט / מסכה:** אין תיעוד רשמי / NOT FOUND. המודל לא מיועד לעריכה. [CAT]
- **דוגמה רשמית:** תבנית הפנים למעלה. [WF:short-drama]
- **מקורות:** WF:short-drama, WF:admult, WF:katana, CAT, HF-MC, S.

### 2.9 MiniMax H3 Image (`minimax_h3_image`)
- **מה ידוע:** "Refer to images in order as Picture 1, Picture 2, and so on." עד 16. [MMX][CAT] ‏1k/2k/4k (ברירת מחדל 4k), ‏batch 1–4. [CAT] ‏`prompt_optimizer` מופעל ב-API [MMX]. ב-Higgsfield: אין תיעוד רשמי / NOT FOUND.
- **מבנה / טקסט / מסכה / אורך / שליליים / טעויות / דוגמה:** אין תיעוד רשמי / NOT FOUND.

---

## 3. טבלת השוואה

NOT FOUND = אין תיעוד רשמי. המספרים במקס' רפרנסים הם תמונות / סרטונים / קטעי אודיו.

| מודל | שליליים | מקס' רפרנסים (HF) | תחביר בפרומפט | מסכה | טקסט | אורך |
|---|---|---|---|---|---|---|
| Seedance 2.5 (Flash) | "no …" בסוף [REC][SD25] | 30/10/10 (Flash 10/5/5) [CAT] | `@image1` [WF:katana] | אין | "no subtitles" מפורש | NOT FOUND (כללי: ~200 טוקנים) |
| Happy Wan / Prime | בלוק הגבלות [WF:short-drama] | 50/10/10 [CAT] | "image reference N" | NOT FOUND | רק על אביזר | עד 20,000 תווים |
| Kling 4.0 | רק הכרחיים [KL] | 10/5 + 7 elements [CAT] | "image 1", `<<<id>>>` [KL] | NOT FOUND | עד 3 מילים. צורב דיאלוג | Enhance ~2,840 |
| Veo 3.1 | המצב הרצוי [VEO] | 1 (start) [CAT] | — | אין | NOT FOUND | NOT FOUND |
| Cinema Studio 4.0 | NOT FOUND | 30/10/10 [CAT] | NOT FOUND | אין | NOT FOUND | NOT FOUND |
| Gemini Omni 1.2 | איסור ישיר [OMNI] | 7/3 [CAT] (HF-MC: 7/1) | "first reference image" | NOT FOUND | "No text overlay" | עריכה: קצר |
| MiniMax H3 | `NEGATIVE:` [WF:faceless] | 7 ב-workflow. ‏Max: ‏12 | ספק `<Picture N>`. ‏HF `@Image1` | NOT FOUND | סמלים ב-HF | NOT FOUND |
| MAGI-2 | Positive-State [MAGI] | NOT FOUND | NOT FOUND | NOT FOUND | שנייה סטטית | ארוך (Preview) |
| Wan 3.0 | NOT FOUND | 10/5/5 [CAT] | NOT FOUND | NOT FOUND | NOT FOUND | NOT FOUND |
| Grok Video 1.5 | "Nobody else speaks…" [XAI] | 7 או start, ‏1 אודיו | API `<IMAGE_0>`. ‏HF: NOT FOUND | NOT FOUND | "No words…" | NOT FOUND |
| FLUX 3 Video | "no on-screen text" [BFL] | start/end + 10 [CAT] | קיפריימים לפי סדר | NOT FOUND | לפוסט | NOT FOUND |
| Genjutsu | NOT FOUND | 49 או 30 + וידאו 1 [CAT] | NOT FOUND | אין | NOT FOUND | עד 40 מילים |
| GPT Image 2.6 | "Do not add…" [OAI] | 16 (GPT Image 2: ‏1) [CAT] | "Image 1:", `@image1` | אין ב-HF | מירכאות/CAPS + איות | NOT FOUND |
| Nano Banana 3 / Pro | חיובי. "no" להחרגה נקייה [NB3] | 14 (+10 וידאו ב-NB3) [CAT] | "image 2", מניפסט | **NB3: לבן = עריכה** | מירכאות + HEX + גופן | NOT FOUND |
| Seedream 5.5 | בפרומפט [BP]. ‏short-drama: חיובי | 10 [BP] | `@Image 1` / `Image0` | סימון או bbox | מירכאות. קטן לא יציב | 30–100 מילים, ≤4,000 תווים |
| FLUX 3.1 Image | NOT FOUND (‏FLUX.2: אין) | 10 (9 עם מסכה) [CAT] | bbox JSON [BFL] | **לבן = שינוי** | NOT FOUND | NOT FOUND |
| Ideogram 4.6 | Magic Prompt הופך (לא אומת) | 5 [CAT] | הראשונה = מקור | **שחור = עריכה** | מירכאות בהתחלה (לא אומת) | NOT FOUND |
| Recraft V4.1 | בסיומת [WF:brand] | **0** [CAT] | — | אין | "no text" בלוגו | 10,000 (לא אומת) |
| Kling Image 4.0 | NOT FOUND | 10 [CAT] | `@image_N`, `@element_N` | NOT FOUND | NOT FOUND | NOT FOUND |
| Soul 2.0 | חיובי בלבד [WF:short-drama] | 1 (לא עם style_id) | NOT FOUND | אין | NOT FOUND | 140–190 מילים |
| MiniMax H3 Image | NOT FOUND | 16 [CAT] | "Picture 1" [MMX] | NOT FOUND | NOT FOUND | NOT FOUND |

**אזהרת מסכה:** ב-NB3 וב-FLUX 3.1 עורכים את **הלבן**. ב-Ideogram (Higgsfield) עורכים את **השחור**. כשמעבירים מסכה בין המודלים האלה, הופכים אותה. [CAT][NB3]


=== FILE: higgsfield-prompt-engineer/references/prompt-bank.md ===
# Higgsfield Academy — Prompt Bank (Camera Movements) — condensed study notes

Source: https://higgsfield.ai/academy/apps/prompt-bank (46 examples, 2 pages, all captured).
Philosophy stated by Higgsfield: the camera move is written SEPARATE from the scene — the move prompt keeps working when you swap the frame/scene. Each prompt is a copy-ready template with [bracketed] slots for scene-specific values.

## The universal anatomy of a camera-move prompt (pattern shared by all 46)
1. **One move only, named plainly** ("One continuous dolly in", "Pure TILT UP", "ONE violent whip pan left").
2. **Physical mechanism spelled out** — what physically moves: rotation vs travel vs optics (focal length) vs focus. E.g. zoom = "the entire move is optical, a focal-length change only"; dolly = "the camera physically approaches", "FOV never changes".
3. **Numbers in real-world units** — lens height in meters (0.8 / 1.5 / 1.6 / 1.7 / 2.2), distances (7→2 m), radius (2.5 m / 8 m), altitude (1.2→9 m, 3→25 m), arc degrees (60° / 200° / 360°), FOV in degrees (wide 84°, normal 47°, portrait/tele 29°, tight tele 18°), durations of snaps (0.4 s whip/crash, 1.2 s fast zoom ramps), slider throw (40 cm), offset lanes (0.6 m), follow distance (0.8 m behind shoulder).
4. **Speed profile** — constant speed, ease-in/ease-out, "decelerating into a static hold", "accelerating", "no speed ramps", "brief hold at the top".
5. **Negative constraints (the signature trick)** — an explicit list of every move it is NOT: "no pan, no tilt, no dolly, no truck, no arc, no zoom, no crane, no handheld drift, no speed ramps, no parallax" etc. Each move bans all its neighbors to stop the model from blending moves.
6. **Parallax/perspective physics stated explicitly** — zoom: "zero parallax, background keeps same apparent size"; dolly: "strong parallax, near objects sweep past frame edges"; tracking: "three clean parallax layers" (near/subject/far at different speeds).
7. **Framing rule during the move** — what stays anchored ("subject dead-center at constant size", "horizon stays level", "subject anchored in the lower third", "eyeline just above the lens").
8. **End state** — every prompt closes with the landing: "settle on a clear final composition and hold", or deliberately "ends mid-motion on a live frame — no cut to black, no fade, no freeze".

## Catalog (46 moves, 6 categories)

### Static (1)
- **Static shot** — camera planted, zero motion of any kind (no drift/shake/breathing/stabilization float/micro-drift); all motion comes from the scene; final framing pixel-identical to first.

### Pan & tilt (8)
- **Pan right / Pan left** — pure horizontal rotation from a fixed point ("like a standing head-turn"), ~90°, horizon level, new space enters only through rotation; landing subject stays out of frame until rotation brings it in; settle and hold. Bans travel/dolly/truck/arc/zoom/tilt.
- **Tilt up** — pure vertical rotation upward at constant speed from lower anchor to upper framing (subject lands in upper third); camera position never changes. Bans crane/pedestal/dolly/zoom.
- **Tilt down** — vertical rotation from [+35°] to [−10°], upper anchor → mid-path detail → lower landing framing; decelerate to static hold.
- **Pedestal up / Pedestal down** — whole camera body travels straight vertically (0.8↔2.2 m lens height), lens stays dead level and locked on heading; "framing slides up/down the subject like an elevator window"; horizontal position identical first/last frame.
- **Whip pan left / right** — static composition A → ONE violent 0.4-second full-blur smear rotation → lands on composition B with 2° overshoot-and-settle → static hold. Pure rotation between two static frames.

### Zoom & focus (7)
- **Zoom in** — locked tripod; purely optical; one slow even continuous zoom 84° → 29°/18°; no parallax; perspective constant.
- **Slow zoom out** — 18° → 84°, heavily fortified against the model faking it with a dolly: "NOT a dolly out, NOT a pull-back… camera position and height identical first/last frame; ZERO parallax; new space enters only at frame edges".
- **Fast zoom in / Fast zoom out** — static hold → ONE sharp ~1.2 s ramp between 84° and 18° → static hold on the other framing.
- **Crush zoom** — violent ~0.4 s crash zoom OUT (18°→84°) with real motion blur and a hard stop, between two locked static frames.
- **Dolly zoom (Vertigo)** — camera dollies forward 6→2.5 m WHILE lens zooms out 18→84°, perfectly synchronized; subject's head size stays EXACTLY constant; background stretches/elongates/recedes; both motions start and end together.
- **Rack focus** — tripod hard-locked; the ONLY change is focus: hold sharp on far plane A → one slow smooth rack to near plane B (no hunting, no overshoot) → optional follow focus if subject approaches; exactly one plane sharp at any moment, other melts to bokeh; composition never changes.

### Dolly & tracking (17)
- **Dolly in** — pure forward travel on rails at constant speed, locked lens height 1.5 m, FOV never changes, strong parallax, decelerates into static hold; dead-level travel.
- **Dolly out** — pure rearward travel, lens height 1.6 m; fortified against altitude gain: "the camera NEVER rises… a fixed horizontal set edge holds the exact same height in frame first to last".
- **Push in** — slow creeping forward drift 7→2 m, gimbal-float with "barely perceptible organic sway", "approach should feel like held breath", near-stop at end.
- **Push past** — forward travel on a lane offset ~0.6 m beside the subject; subject grows then exits at frame edge as camera continues without stopping to the reveal beyond; focus racks from subject to far point at the pass; "passes BESIDE the subject, never through them".
- **Tracking / Side tracking** — lateral glide parallel to subject at exactly the speed that keeps framing constant; strict 90° side view; three parallax layers (near objects briefly occluding subject / subject constant at center / background sliding slower).
- **Low tracking** — ground height below knee level, extreme slow motion (~1000 fps look), strict side view, never rises/tilts; ends mid-motion on a live frame (no fade/freeze).
- **Truck right / Truck left** — pure lateral travel, lens axis locked straight ahead, NO compensating pan; subject drifts toward opposite frame edge; lens points same world direction first and last frame.
- **Slider left / Slider right** — compact ~40 cm lateral move on a slider, soft ease-in/out both ends, slow constant pace, clean separation of depth planes; never exceeds the short throw.
- **Arc right / Arc left** — circular path ~60° around subject, locked radius 2.5 m and height, continuous pan keeps subject dead-center at constant size; "the subject stays planted… it is the camera that travels"; bans the "turntable effect" (subject spinning in place).
- **360 orbit** (listed Specialty) — full 360° circle, locked radius/height, one direction, one constant angular speed, returns exactly to opening framing; background streams through the full compass.
- **Follow shot** — locked 0.8 m behind the subject's shoulder, matching walking speed exactly; back of head anchored soft in left third; gentle bob transmitted from the stride; no overtaking.
- **Reverse tracking (walk-and-talk)** — camera travels backward at exactly the subject's walking speed; subject size perfectly constant; world flows past toward camera on both edges; fixed 47° FOV; focus locked on face; eyeline just above lens.
- **Vehicle tracking** — camera travels in tandem with the vehicle, velocity synced precisely (no drifting ahead/falling behind); vehicle steady at constant size while road and scenery rush past on every parallax layer.
- **Chase shot** — sweep in toward running subject then follow handheld; fast unstable, sharp jolts on impacts, imperfect reframes that always recover; shake eases at the end, settle on final composition.

### Aerial & crane (6)
- **Crane up** — jib rise 1.2→9 m with gentle continuous downward tilt keeping subject anchored in lower third as the world opens; one continuous vertical reveal easing into a high hold.
- **Crane down** — vertical descent from a high fixed point facing the target; tilt eases from steep down-angle to eye level; can inherit world motion (rolling ship) without auto-leveling; hold at top → smooth descent → ease-out.
- **Drone orbit** — constant-speed circular flight, 8 m radius, 4 m altitude, ~200° arc, horizon rotating continuously behind subject.
- **Drone push in** — skim low and fast over terrain toward target with gentle banking, climb along slope, pitch up hard tracking a rising subject overhead; "real flight inertia, no instant direction changes"; speed ramps to full throttle.
- **Aerial pullback** — start 2.5 m ahead at 3 m altitude → fly backward+upward continuously accelerating to ~40 m distance / 25 m altitude; subject stays centered while shrinking; horizon rises through frame.
- **Helicopter shot** — slow counter-clockwise long-lens orbit like a stabilized news gimbal, slight operator overshoots/corrections, compressed telephoto stacking through haze; then ONE snap-zoom punch-in on a detail (zoom within the take, not a cut) that overshoots, hunts focus a beat, locks; frame jolts on impact, damps, settles trembling.

### Specialty (7)
- **Handheld** — raw shoulder-rig: visible shake, operator breathing, rolling horizon, imperfect reframes that recover; path written as arrows (opening angle → half-circle drift → lean-in to CU → pull-back and hold); "never stabilized, no gimbal float".
- **POV** — camera is a person's eyes at 1.7 m walking start→end; vertical bob synced to steps, lateral sway, organic head micro-rotations; hands enter frame only for the interaction; walk stops on a trigger event.
- **Snorricam (body-mounted)** — rigid chest rig facing back at the subject; face/torso locked to frame center; the WORLD inherits the walk as bob and sway behind their shoulders.
- **Bullet time** — time near-freezes in the scene (droplets/debris locked mid-air, zero drift) while the camera alone sweeps a smooth arc at normal speed; settles on a striking new angle of the frozen instant before time releases.
- **Robot arm (motion control)** — one fast perfectly smooth path through 4 named positions (front ECU → side arc → low angle w/ slight dutch → top-down 3/4), ~1 s per glide, soft ease-in/out, brief readable holds at each; machined quality, no shake/whips/motion blur.
- **Timelapse (hybrid)** — single slow smooth pull-back while TWO time speeds coexist: world runs in time-lapse (day→night→morning→rain→day, smooth in-frame light morphs) while the subject moves in real time.
- **Crush zoom / 360 orbit** cross-listed above.

## FOV vocabulary (used across the whole Academy)
- 84° = wide
- 47° = "neutral"/normal (dialogue, walk-and-talk)
- 29° = portrait compression (close-ups, finds)
- 18° = tight telephoto (dramatic, crash zooms, dolly zoom endpoints)


=== FILE: higgsfield-prompt-engineer/references/community/blog-digest.md ===
# Higgsfield official blog — digest (snapshot 2026-12-27)

Index: https://higgsfield.ai/blog/sitemap.xml lists 409 URLs (posts and category pages). **48 posts were read in full** and are digested below, newest first. They were picked to cover product launches, prompt guides and recent how-tos; the "best X" listicles and "X vs Y" comparisons were skipped. The Appendix lists every other URL with its sitemap date, unread. Prices are as the post states them on its date. The **Plus plan reference rate changed** between posts: Oct–Nov posts use "$49 / 1,000 credits", and Dec posts use "$59 / 1,200 credits" (both from the posts' own footnotes; current pricing is UNVERIFIED).

## Added 2026-12-27 (12 new posts since 2026-12-20; 3 read, own summaries)
- 2026-12-27 https://higgsfield.ai/blog/inside-higgsfield-4-how-we-make-animated-films — how Higgsfield Animation (about 20 animators) mixes drawing, 3D and AI. Useful tip: Soul 2.0 with a Moodboard (reusable style from reference images) was used to get a hand-drawn look from the director's own sketches. Read in part.
- 2026-12-26 https://higgsfield.ai/blog/nano-banana-3-prompt-guide — 10 tested prompts. Cover six parts (subject, scene, light, camera, style, exact on-image text); name every clothing layer and light source; High thinking for text and layout, Medium for photos; a base portrait as reference keeps a character consistent; SVG output at 1K for logos. Prices 1.25/1.75/3.5/11 cr at 1K/2K/4K/8K (blog, checked 12-26; our live quote on 12-13 differed, so use the live quote).
- 2026-12-24 https://higgsfield.ai/blog/arena-zero-contest-win-for-an-original — Arena Zero Contest rules (see WHATS-NEW 00).
- Other new slugs, not read (UNVERIFIED): best-platforms-to-use-gpt-image-2-6, best-platforms-to-use-seedance-2-6, most-realistic-ai-photo-generators, how-to-make-product-photos-with-ai, best-ai-image-background-removers, best-platforms-to-use-nano-banana-3, how-to-generate-videos-meta-muse, best-ai-anime-generators, best-grok-image-alternatives.

## Added 2026-12-20 (16 new posts since the last snapshot; 9 read, own summaries)
- 2026-12-19 https://higgsfield.ai/blog/meet-higgsfield-anime-studio — Anime Studio guide: projects, Anime Cast (style/base/face/hair), 31 styles, genre/palette/tempo/fps/language settings, AI Director chat, consistent cast across episodes. See workflows/anime-studio.md.
- 2026-12-18 https://higgsfield.ai/blog/seedance-2-6-on-higgsfield — Seedance 2.6 / Flash: same length, 4K and 50-ref limits as 2.5; ByteDance claims better multi-action prompt following and steadier fast motion; Flash now 720p/1080p, 20 refs.
- 2026-12-18 https://higgsfield.ai/blog/how-to-make-videos-with-seedance-2-6 — how-to for 2.6 (read only by title; UNVERIFIED content).
- 2026-12-16 https://higgsfield.ai/blog/muse-2-0-on-higgsfield — Muse Image 2 / Video 2 settings, strengths (faithful edits, acting) and weak spots; promo 1 credit/s to Dec 22. https://higgsfield.ai/blog/best-ways-to-access-meta-muse (title only)
- 2026-12-14 https://higgsfield.ai/blog/kling-4-5-on-higgsfield — Kling 4.5 vs 4.0 table, settings, draft workflow and credit examples (45 s draft 45 credits, 1080p 112.5). Also title-only: kling-4-5-multi-shot-video, best-ways-to-use-kling-4-5.
- Other new slugs, not read (UNVERIFIED): how-to-make-anime-videos, how-to-make-an-ai-movie-trailer, how-to-generate-ai-videos-and-images-in-cursor-and-codex, higgsfield-chatgpt-for-marketing, ai-video-prompts, best-ai-photo-editors, best-krea-alternatives, best-openart-alternatives-2027.

## Cross-cutting lessons (the practical know-how)
1. **House prompt format for video** (Seedance 2.5, MAGI-2, HappyWan, Cinema Studio, and the community top shots all converge on it). Labelled blocks in a fixed order: GLOBAL STYLE / SCENE CONTEXT → CHARACTERS / CAST (age, build, wardrobe, one distinguishing detail; "@image1 is …") → LOCATION (MAP) → FIRST FRAME AND (SPATIAL) BLOCKING (who is where; MAGI-2 even uses x-percent positions) → timed shots ("0.0s to 3.6s: …", "Shot 1 … Hard cut") → OPTICS/CAMERA (one move per shot) → PHYSICS → LIGHTING (one named source, direction, colour) → AUDIO (named sounds, quoted dialogue with time ranges, "No music" when stitching) → POSITIVE LOCKS (count lock "exactly four, never five", side-of-frame lock, "never looks into the lens"). Sources: https://higgsfield.ai/blog/seedance-2-5-prompting-guide , https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work , https://higgsfield.ai/blog/happy-wan-prompt-guide , https://higgsfield.ai/blog/ai-video-prompt-mistakes
2. **Exclusions beat adjectives.** "Explicitly excluding what shouldn't appear… prevents more failures than adding more positive description" (https://higgsfield.ai/blog/seedance-2-5-prompting-guide). Fillers like "8k, hyperrealistic, best quality, add more people if it looks better, dynamic cinematic angles" are the *bad-prompt* examples (https://higgsfield.ai/blog/ai-video-prompt-mistakes).
3. **Name visible actions, not moods.** Write "one slow deep breath, turns her head", not "moody". Describe a move by its start and end points ("arcs from rear-three-quarter left… settles dead astern"), not "flies fast". Name every point of contact (hands, fingers) to avoid extra fingers. Name a single sun or source to avoid "two suns". (https://higgsfield.ai/blog/ai-video-prompt-mistakes)
4. **Settings and prompt must agree.** In Cinema Studio 4.0 the settings carry the light, focus and movement, so prompts can be under 90 words. Leaving Tempo on Auto cut 5 of 6 test clips into several shots; choose Single shot for one take. Change one setting at a time and test on a 5-s clip. (https://higgsfield.ai/blog/cinema-studio-4.0-full-tutorial , https://higgsfield.ai/blog/cinema-studio-4-0-complete-guide)
5. **Draft cheap, then finalize.** Seedance 2.5 480p draft for 10 s = 30 credits vs 160 at 1080p (https://higgsfield.ai/blog/why-ai-video-generations-fail). MAGI-2: test 4–6 s first (https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work). HappyWan: test 10 s at 720p (35 cr), then render up to 45 s (https://higgsfield.ai/blog/happy-wan-prompt-guide). Watch the full clip, especially **seconds 5–8** (https://higgsfield.ai/blog/why-ai-video-generations-fail).
6. **Consistency stack.** Soul ID (trained from 20–80 photos, 25–30 cr) → saved as an **Element** (@tag; category Character/Location/Prop; one image is enough) → tag @Character + @Location in every shot prompt with identical Film setup/Camera/Palette/Lighting. Fix a drifting face on a still *before* animating. (https://higgsfield.ai/blog/keep-ai-character-consistent , https://higgsfield.ai/blog/consistent-characters-locations)
7. **Two characters in one scene:** one sheet per character + count lock ("one Jerry and one Lucy"; "sheets carry identity only, not a split-screen layout") + scale lock (163 cm vs 125 cm, "Lucy ≈77% of Jerry's height") + position lock (screen-left/right, which hand holds the prop) + "location image = geography only, create new camera positions". (https://higgsfield.ai/blog/two-characters-one-scene-ai-video)
8. **Fix, don't regenerate:** if 2 or more stability checks fail, regenerate. If only one thing is wrong, use Edit video, Relight, Genjutsu Objects swap or Editing Room. (https://higgsfield.ai/blog/how-to-make-ai-video-look-filmed , https://higgsfield.ai/blog/edit-ai-video-without-regenerating)
9. **Agent pipelines:** MCP for chat use (plan credits), API for unattended use (billed in USD), CLI for Claude Code. Jobs are async: submit, then poll. Send an idempotency key. Outputs expire after **7 days**. Add "NO MUSIC. Natural ambient sound only." to each clip that will be stitched. **Unlimited and free generations apply only on higgsfield.ai, not via MCP or CLI.** (https://higgsfield.ai/blog/ai-video-generation-claude-agent-pipeline)

## Posts (newest first)

| Date | Post | Key takeaways |
|---|---|---|
| 2026-12-12 | [How to Add AI Video Generation to a Claude Agent Pipeline](https://higgsfield.ai/blog/ai-video-generation-claude-agent-pipeline) | 3 entry points (MCP / API wrapped as a tool / CLI from Claude Code). 5-stage pipeline: brief → scenario → generation call → result check → publish. A 10-s 720p Happy Wan clip ≈ $1.00 via API. Async jobs, cancel only while queued (otherwise 400), 429 `account_queue_full`, files kept 7 days (`expires_at`). "Claude can't watch the clip": QC needs extracted frames or a person. |
| 2026-12-12 | [Keep a Character's Face Consistent](https://higgsfield.ai/blog/keep-ai-character-consistent) | Soul ID from 20–80 photos (25–30 cr). An @character reference works within one Seedance generation; an Element works across clips. Face Swap on video opens Genjutsu Objects swap (4–30-s clips, up to 30 refs). Full run (Soul ID + 4 images + two 5-s 1080p Seedance clips) = 185.5 cr. Fix table: a profile-angle drift → add photos from that angle or generate that angle as a still first; new light → approve the face in that light on a still first; wide shots → move closer and add a full-height training photo. |
| 2026-12-11 | [Why AI Video Generations Fail](https://higgsfield.ai/blog/why-ai-video-generations-fail) | Failed (error) generations are refunded; finished-but-flawed clips are charged. A queued job cancelled on Higgsfield is refunded. 7-point pre-flight checklist: literal terms, a sharp front-facing reference, the same reference across related generations, described physics, short shots when consistency matters, a reference that matches the scene, review seconds 5–8. Case: *THE THAW* (Eric Hsiao, Seedance 2.5). |
| 2026-12-11 | [Turn Manga/Webtoon into Anime](https://higgsfield.ai/blog/how-to-turn-manga-into-anime-with-ai) | Clean and colour the panels, remove speech bubbles, upload the panels in reading order as **frames to Kling 4.0** (up to 10 frames). Prompt = opening instruction ("one video, frames as key scenes, in order, real time") + one block per scene with a time range, **one action + one camera move** each, dialogue inside its scene, order cues ("only after the line") + a sound line. Others' manga: personal use only. |
| 2026-12-10 | [Musical Cards](https://higgsfield.ai/blog/higgsfield-musical-cards) | 4-step editor: Style (Fairy tale, Claymation, Pixel art, 3D cartoon…) → Music (13 genres + Surprise me) → Occasion → Character (name/role, photo, "Add fact"). Length 20–120 s in 5-s steps (default 30), 9:16, captions on by default. ≈65 cr/20 s, 95/30 s, 365/120 s; credits are reserved first (105 for 30 s). The song language follows the facts' language. Tone has no setting: write it into the facts (Warm/Funny/Roast/Romantic). MCP: `/musical-cards`. |
| 2026-12-09 | [How to access MiniMax H3](https://higgsfield.ai/blog/how-to-access-minimax-h3) | A multi-platform access comparison (Hailuo, Higgsfield, Runway, Leonardo, Krea, Magnific, OpenArt, PixVerse). Changelog: H3 Max caps at 768p while base H3 reaches 2K (https://higgsfield.ai/creator-hub/changelog/2026-08). |
| 2026-12-08 | [Nano Banana 3 on Higgsfield](https://higgsfield.ai/blog/nano-banana-3-on-higgsfield) | Up to **8K**; Format PNG/JPG/WEBP/**SVG**; Background Auto/Opaque/Transparent (PNG/WEBP only); Thinking Minimal/Medium(default)/High; Web and Image search toggles; 1–4 per run; 11 aspect options incl. 21:9. 1.25/1.75/3.5/11 cr at 1K/2K/4K/8K (blog/website figures; live MCP quote 2026-12-13: 0.75 at 2K, 2 at 4K — use the quote). Edits one object or text line, keeps the rest; give **HEX codes and font names**. Rolling out gradually. "Say in the prompt what each reference is for." |
| 2026-12-08 | [HappyWan Prompt Guide](https://higgsfield.ai/blog/happy-wan-prompt-guide) | Order: subject, setting, action → camera, sound, lighting, style. Concrete nouns; plain film terms; **one camera move per shot**; quote dialogue with a time ("35.8–38.8s") and a voice description; place each person ("runner on the left"). Strong at camera, action, water/fire/weather and long takes; **weak at small details and hands, and at keeping one style across generations**, so pair it with other models. 1.75–6.75 cr/s (Prime 2.25–9.25). |
| 2026-12-07 | [Arena Prompt Battle](https://higgsfield.ai/blog/higgsfield-arena-prompt-battle) | $500K, 93 winners; a prompt plus ≥1 reference, two anonymous models generate, blind votes; ranked by voter agreement. Deadline extended to Dec 16 20:00 UTC. |
| 2026-12-07 | [Meet HappyWan](https://higgsfield.ai/blog/happy-wan-on-higgsfield) | Alibaba; 2–45 s, 480p/720p/1080p, native audio; modes References (50 img / 10 vid / 10 audio) · Frames · **Edit** · **Extend**; 21:9 added. 3.5 cr/s at 720p, 6.75 at 1080p. HappyWan Prime is a separate faster model. **Tip:** give each shot a time range that ends exactly at the chosen duration. If shots end early, the action stretches; if they run past it, actions blend or objects morph. |
| 2026-12-04 | [Video Ads with Claude (Full Workflow + Prompts)](https://higgsfield.ai/blog/full-ad-campaign-inside-claude) | Claude writes the brief, script and hooks; Higgsfield MCP makes the video, voice and captions. First ad = one prompt with a product reference, the benefit and the format. Then **Hook Multiplier** (new spoken openings) and **Ad Multiplier** (swap people/product/outfit/location in a 4–30-s ad, keeping motion, cuts and audio). 10-s 1080p Seedance 2.5 = 160 cr; 3 hooks = 192 cr. |
| 2026-12-03 | [Higgsfield Isekai](https://higgsfield.ai/blog/meet-higgsfield-isekai) | Photos → a personalised cartoon gift. 130+ scenes in the Motion Library (Individual/Couple/Family/Friends) or your own 4–30-s reference animation; up to 10 images (people + places). Prompt switch only with your own reference or a trimmed long scene. 27.5 cr / 10 s. Publish to the Community feed as a reusable scene. Isekai vs Genjutsu table in the post. |
| 2026-11-26 | [MAGI-2 Prompt Guide](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work) | 6 parts: subject, scene, action, light, camera, sound. Simple shots need 60–120 words; dialogue scenes need several hundred. End with locks. Quote dialogue; "no music" or Sound off. Over 15 s, use a timed shot list. 2.5 cr/s at 1080p. Mistakes: several unrelated events in one clip; describing dialogue instead of quoting it. |
| 2026-11-25 | [MAGI-2 on Higgsfield](https://higgsfield.ai/blog/higgsfield-magi-2) | Sand AI; 4–30 s, 1080p/25 fps, 6 aspect ratios; refs 10 img / 5 vid / 5 audio + start/end frames; text-instruction edits. Best with 1–2 actions and one camera move per clip. |
| 2026-11-23 | [GPU Harness](https://higgsfield.ai/blog/higgsfield-gpu-harness) | Cloud NVIDIA GPU computers, **71–197 cr per GPU-hour**, Blender/ArtCraft/open models/LoRAs (Hugging Face, Civitai). Driven from Claude, ChatGPT or Supercomputer; the workspace is saved when stopped. |
| 2026-11-21 | [Property Studio](https://higgsfield.ai/blog/higgsfield-property-studio) | Floor plan (PNG/JPEG/WebP/PDF ≤15 MB) → room recognition → 3D layout (walls, then furniture) → room-by-room script plus voice (library, own sample, or ready recording) → tour 45 s–4 min, 720p/1080p/4K. Up to 20 images (Render vs Reference per room, or Global style). **~1,500–2,000 cr per walkthrough.** Check room names before the layout step (it uses most of the credits); describe small changes rather than rebuilding. Beta. |
| 2026-11-21 | [Editing Room](https://higgsfield.ai/blog/higgsfield-editing-room) | Upload ≤10 min; auto shot split. Six tools: Swap person (Genjutsu, multi-shot, 2–30 s), Change angle (in-shot, 2–15 s), Change location (multi-shot, 2–30 s), Move camera (static shot → dolly/pan/orbit, 2–15 s), Relight (presets such as "Golden hard Rembrandt", custom sphere lights, or a prompt; 2–15 s), Edit with prompt (paint a brush area, ≤30 s). Edits stack; Split/Compare/Final views; 480–1080p; batch. Test with batch size 1. |
| 2026-11-20 | [Unlimited Seedance 2.5](https://higgsfield.ai/blog/seedance-unlimited) | As of Nov 21: unlimited Seedance 2.5 in the 3-day MCP free trial and on the Scale business plan (after business verification). All offers are time-limited; check "Active unlimited models". |
| 2026-11-20 | [MCP moves to CIMD](https://higgsfield.ai/blog/higgsfield-mcp-moves-to-cimd) | Dynamic Client Registration is switched off **Jan 1, 2027**; third-party MCP clients must use Client ID Metadata Documents. Users of ready-made clients need to do nothing. |
| 2026-11-18 | [Generate AI Videos in Claude with Higgsfield MCP](https://higgsfield.ai/blog/Generate-AI-Videos-From-Claude-with-Higgsfield-MCP) | Custom connector `https://mcp.higgsfield.ai/mcp`; Claude Code uses the CLI and Skills. 3-day free trial in Claude (card required; say "cancel auto-renewal"). 10-s Seedance 2.5 = 70 cr at 720p, 160 at 1080p. Also images ≤4K, voices and cloned voices, Ads Studio, Short Drama. |
| 2026-11-15 | [Short Drama Studio](https://higgsfield.ai/blog/higgsfield-short-drama-studio) | Script (PDF/DOCX/FDX/TXT/MD ≤10 MB) → Cast & World → Episodes. 15 styles (Higgsfield Cinematic default, K-Drama, 90's, Dark Academia, Anime, 2.5D, Classic/Painterly/Noir 3D, CGI, Classic/Painterly 2D…). Quality 480p draft/720p/1080p; "Attraction" Basic/Medium/High. Free "Generate faces" gives 4 options per character; Add look / Add state. **Tips:** draft at 480p, pick faces manually (cheaper), lock Cast & World before episodes. Desktop only. |
| 2026-11-09 | [Seedream 5.5](https://higgsfield.ai/blog/seedream-5-5-higgsfield) | Native transparent background (RGBA); edits up to 100 rounds keep unedited pixels; dense small text. Put the exact text in quotes and say where it goes. 2.5 cr at 1K/1.5K, 3.5 at 2K (4K added Nov 26 per the changelog). Default aspect 4:3. Not available in the US (changelog). |
| 2026-11-05 | [How to Make Cinematic AI Videos (Cinema Studio 4.0 full guide)](https://higgsfield.ai/blog/cinema-studio-4.0-full-tutorial) | One scene goal → one technique per layer (framing/Aperture = attention, Lighting = mood, Palette = colour, Movement/Tempo = energy). Make prompt and settings agree (Contre jour means light behind the subject). Split multi-shot scenes by timecode; hard rules only for what must not change; test on 5 s. |
| 2026-11-04 | [GPT Image 2.6](https://higgsfield.ai/blog/gpt-image-2-6-higgsfield) | **Flare** (fast drafts) vs **Sunburst** (precise: faces, products, text). PNG / animated **GIF** / **SVG** (preview). Quality Auto…Max, Reasoning effort, Temperature, markup-guided edits, ≤16 refs. GIF: one simple action, fixed camera; frames 3–30 at 512², 20–2000 ms per frame (9 frames × 200 ms = 1.8-s loop). If Flare changes details you need, rerun in Sunburst. |
| 2026-11-04 | [Shorts Studio](https://higgsfield.ai/blog/higgsfield-introduces-shorts-studio) | 9:16 AI-presenter shorts: up to 38 images/videos (characters/products/clothing), script, optional motion reference (10–120 s); 15 s/30 s/1 min/2 min; Basic vs High (90–1,920 cr); 25+ presets; generate on the web or "in Claude". Pre-post check: face stable, product label stable, speech matches script, face and product away from the 9:16 edges (UI zones). |
| 2026-11-04 | [Consistent Characters and Locations](https://higgsfield.ai/blog/consistent-characters-locations) | Location consistency is "the harder half". Make an establishing shot → save it as a Location Element → add a Character Element → generate each angle with **both tags** and identical settings → check each frame against the establishing shot. Elements ≠ Soul ID. |
| 2026-11-03 | [Mangaka](https://higgsfield.ai/blog/higgsfield-introduces-mangaka) | Idea or script → manga/comics/webtoon: story, characters, chapters/pages, page editing, export or publish; Recreate from templates. (Settings and pricing are in the post; only skimmed.) |
| 2026-10-28 | [Beginner's Guide to AI Video](https://higgsfield.ai/blog/how-to-make-ai-videos-beginners-guide) | Mistakes table: vague prompts; text-to-video for a specific person (use image-to-video); starting at 1080p (start at 720p); changing several variables; judging only the first frame; too-short prompts. Tip: have Claude or ChatGPT draft the prompt. |
| 2026-10-28 | [Blender plugin](https://higgsfield.ai/blog/higgsfield-blender-plugin) | A floating bar over the viewport with the full model catalogue; results go into the open scene; Blender Bridge via MCP. |
| 2026-10-27 | [Cinema Studio 4.0 Complete Guide](https://higgsfield.ai/blog/cinema-studio-4-0-complete-guide) | Settings: Genre (General/Action/Epic/Drama/Comedy/Horror/Noir), Era (1960s–2020s), Tempo (Auto/Chaotic/Dynamic/Calm/Single shot), Camera body (Modern/35mm/8mm/DV), 5 lenses, Aperture f/1.4–f/11, 30+ moves, Emotion wheel (8) tagged to @character, 50+ palettes, lighting presets (Silhouette, Practicals, Window, Overhead fall, Contre jour, Soft cross), ≤50 refs, ≤30 s, ≤1080p. Prompt order: subject → setting → action → sequence. 10 s = 30/70/160 cr at 480/720/1080p. Sample MCP request wording is in the post. |
| 2026-10-25 | [Playable Ads and Games](https://higgsfield.ai/blog/higgsfield-playable-ads-and-games) | Playable Ads (Enterprise; export to nine ad networks) and Playable Games (all plans), Manual or Auto mode, also via Claude MCP. |
| 2026-10-25 | [Higgsfield Academy](https://higgsfield.ai/blog/higgsfield-academy) | AI Creation: First Steps details. See academy-catalog.md. |
| 2026-10-24 | [Make AI Video Look Filmed](https://higgsfield.ai/blog/how-to-make-ai-video-look-filmed) | Plan light, one move per shot, focus depth. **Stability check:** full screen; scrub first/middle/last frames; keep the steadiest of a batch; watch with sound on, then off. Product/background/edges → Edit video; light → Relight; camera → Recreate with one move; sound → Recreate with sound described. |
| 2026-10-22 | [Content Factory](https://higgsfield.ai/blog/higgsfield-introduces-content-factory) | "What if…" faceless videos 15 s–5 min, 1–4 episodes, 50+ presets, a TikTok/IG link as format reference (does not copy words or story). Claude: `/content-factory What if …`. Also a Supercomputer skill. 15.75 cr per 15 s episode. Tips: one clear question, escalating consequences, a stated tone, references chosen for a reason, fact-check claims. |
| 2026-10-20 | [Kling 4.0](https://higgsfield.ai/blog/kling-4-0-on-higgsfield) | 3–30 s, 720p/1080p, **up to 10 keyframes**, up to 15 refs (10 img + 5 vid), stereo audio, multilingual voices and on-screen text, prompts ≤8,000 tokens, 21:9. 13.75 cr/5 s at 720p, 120 cr/30 s at 1080p. With keyframes, the prompt describes the action and camera *between* them. Strong at fights and sports. |
| 2026-10-19 | [Higgsfield CLI](https://higgsfield.ai/blog/higgsfield-cli) | Install: `brew install higgsfield-ai/tap/higgsfield` / `npm i -g @higgsfield/cli` / curl install.sh; `higgsfield auth login`; `higgsfield generate cost …` then `generate create <model> --mode omni_reference --start-image <job_id> --prompt …`; `--json`; batch loop over prompts.txt; `model list/get`. Tested on v1.1.26. |
| 2026-10-17 | [Higgsfield Community](https://higgsfield.ai/blog/higgsfield-community) | Open Projects (with or without prompts), Shots with **Recreate**, rating points (+3 profile, +2 first recreate, +15 Academy course, +4 first Open Project, +30 per verified project, +1 per paid recreate up to 15/mo), credit milestones, Grants. Publish modes Feature/Series/Carousel. |
| 2026-10-13 | [Two Characters, One Scene](https://higgsfield.ai/blog/two-characters-one-scene-ai-video) | See cross-cutting #7. The full 18-s two-sibling prompt with @image1…@image10 is in the post (Cinema Studio 4.0). |
| 2026-10-12 | [Katana](https://higgsfield.ai/blog/higgsfield-katana) | A Claude skill: reference edit (your video or a library preset) + up to 5 photos → the edit rebuilt with your assets, matching shot order, timing, cuts on music, and the track. `/katana`, `/katana/<preset>`, or a plain request. Images attached in Claude chat are NOT passed through; use the Higgsfield upload window or a direct media URL (no IG/TikTok profile links). Presets: Personalized edits / Style transfer / Motion transfer; community presets need a 3–30-s video, ≤40 images and an @-prompt. |
| 2026-10-07 | [Why Your AI Video Doesn't Follow the Prompt](https://higgsfield.ai/blog/ai-video-prompt-mistakes) | A 6-step build (lock the cast → block → camera as a physical setup → beat-by-beat actions with contact points → physics and one-source light → audio and finish with exclusions) and 7 bad→good prompt pairs (campfire cast, two suns, mood words, a warping jet, a football play). Pre-generate checklist. Popcorn for storyboarding complex scenes. |
| 2026-10-03 | [New AI Influencer](https://higgsfield.ai/blog/new-ai-influencer) | A character built from **19 menu settings** (no prompts), 3-level intensity scale (Average…Extreme), can carry your own face; the Motion tab animates it via Genjutsu. |
| 2026-09-16 | [Inside Higgsfield #2: How We Built Supercomputer](https://higgsfield.ai/blog/how-we-built-supercomputer) | Origin: creators ran an LLM on one screen and Higgsfield on the other. Supercomputer carries prompts, references, assets and context; "Free Mode" lessons. |
| 2026-09-16 | [Change One Element Without Regenerating](https://higgsfield.ai/blog/edit-ai-video-without-regenerating) | Genjutsu (object or motion), Seedance 2.5 Edit (region), Video Relight compared; when you still must regenerate. |
| 2026-09-08 | [Soul 2.0 vs Nano Banana Pro](https://higgsfield.ai/blog/soul-2-vs-nano-banana-pro) | Soul 2.0 for cinematic/editorial portraits, presets, **Soul HEX** colour control, Soul ID series, Moodboards; NB Pro for one-reference quick shots, packaging text and stylised art. Tips: one Moodboard per series; HEX instead of colour words; train Soul ID before a series. |
| 2026-08-31 (upd. 11-02) | [Genjutsu](https://higgsfield.ai/blog/higgsfield-genjutsu) | Motion Transfer (+20 Styles or a custom style image) and Object Swap; 1 clip of 4–30 s, ≤30 refs, 30+ presets, ≤1080p, the prompt is optional. 15 s: MT 45/105/300 cr, OS 48/112/320 cr (480/720/1080p). **Genjutsu Lite** (Oct 20): ≤10 refs, auto mode, 720p 96 / 1080p 192 cr per 15 s. |
| 2026-08-13 | [Seedance 2.5 Complete Prompting Guide](https://higgsfield.ai/blog/seedance-2-5-prompting-guide) | Block order: GLOBAL STYLE → SCENE → CHARACTERS → LOCATION → FIRST FRAME AND BLOCKING → Shot 1…n ("Hard cut") → OPTICS/CAMERA → PHYSICS → LIGHTING → AUDIO. 10 tested prompts (UGC airplane-selfie ad, K-pop 4-member 24-beat with MEMBER COUNT LOCK and a dual-quality [FILM]/[REPORTER CAM] system, noir, horror, documentary…). Findings: references beat text for identity; **genre and lighting settings do more than prose**; multi-character scenes are hardest; shot-by-shot beats a single paragraph; **don't max out the 50 refs** because clutter reduces coherence. |
| 2026-08-06 (upd. 11-10) | [Seedance 2.5 on Higgsfield](https://higgsfield.ai/blog/seedance-2-5-on-higgsfield-2026) | 30 s, native 4K, audio in the same pass, region edit, 50 refs, ~20% better adherence than 2.0. UI selectors: Era, Genre, Lighting, Camera, Emotional control, Physics (realistic/superhero/hyperbolic), Soul Hex colour transfer, motion control, R2V motion guidance, Draw to Video, Extend/Transition/Reverse, Web 3D scene builder, montage pacing. |
| 2026-07-03 | [Supercomputer Guide](https://higgsfield.ai/blog/higgsfield-supercomputer-guide) | One agent plans the steps, picks the models, **shows the cost before running**, and executes on approval; no re-uploading between tools. |

## Appendix — all other blog URLs in the sitemap (not read; date = sitemap lastmod)
- 2026-12-12 https://higgsfield.ai/blog/how-to-make-real-estate-video-ads-with-ai
- 2026-12-12 https://higgsfield.ai/blog/ai-video-production-workflow-social-media-agencies
- 2026-12-12 https://higgsfield.ai/blog/top-tier-ai-video-plans-filmmakers-2026
- 2026-12-12 https://higgsfield.ai/blog/guides
- 2026-12-12 https://higgsfield.ai/blog/Comparisons
- 2026-12-11 https://higgsfield.ai/blog/soungyun-park-woojin-park-mute
- 2026-12-11 https://higgsfield.ai/blog/best-ai-video-editing-tools-professionals-2026
- 2026-12-11 https://higgsfield.ai/blog/credits-vs-unlimited-ai-video-generation
- 2026-12-11 https://higgsfield.ai/blog/creatorstories
- 2026-12-10 https://higgsfield.ai/blog/best-ai-video-translators
- 2026-12-10 https://higgsfield.ai/blog/best-ai-video-generators-long-videos
- 2026-12-10 https://higgsfield.ai/blog/connect-ai-ad-creatives-to-revenue
- 2026-12-10 https://higgsfield.ai/blog/how-to-upscale-video-with-ai
- 2026-12-10 https://higgsfield.ai/blog/best-all-in-one-subscription-ai-images-video
- 2026-12-10 https://higgsfield.ai/blog/editorials
- 2026-12-09 https://higgsfield.ai/blog/ai-video-platforms-dedicated-support-onboarding
- 2026-12-09 https://higgsfield.ai/blog/best-platforms-happy-wan
- 2026-12-09 https://higgsfield.ai/blog/higgsfield-vs-heygen-2026
- 2026-12-09 https://higgsfield.ai/blog/higgsfield-vs-kling-2026
- 2026-12-08 https://higgsfield.ai/blog/how-to-make-ai-avatar-2026
- 2026-12-08 https://higgsfield.ai/blog/higgsfield-appoints-amy-shapero-cfo
- 2026-12-08 https://higgsfield.ai/blog/higgsfield-vs-adobe-firefly-2026
- 2026-12-08 https://higgsfield.ai/blog/higgsfield-vs-magnific-2026
- 2026-12-08 https://higgsfield.ai/blog/news
- 2026-12-07 https://higgsfield.ai/blog/higgsfield-1-5b-annualized-revenue-run-rate
- 2026-12-06 https://higgsfield.ai/blog/best-ai-tools-for-ad-creative-testing-in-2026
- 2026-12-05 https://higgsfield.ai/blog/best-ai-music-video-generators
- 2026-12-05 https://higgsfield.ai/blog/Best-Enterprise-AI-Video-Platforms-in-2026
- 2026-12-05 https://higgsfield.ai/blog/best-canva-alternatives-for-ai-videos-and-images
- 2026-12-05 https://higgsfield.ai/blog/best-ai-video-ad-tools-for-small-business-in-2026
- 2026-12-05 https://higgsfield.ai/blog/best-ai-meme-generators-in-2026
- 2026-12-05 https://higgsfield.ai/blog/best-cinematic-ai-video-generators
- 2026-12-04 https://higgsfield.ai/blog/best-ai-video-background-removers
- 2026-12-04 https://higgsfield.ai/blog/best-ai-explainer-video-makers
- 2026-12-04 https://higgsfield.ai/blog/best-image-to-video-ai-generators-2026
- 2026-12-04 https://higgsfield.ai/blog/best-ai-video-upscalers-2026
- 2026-12-04 https://higgsfield.ai/blog/best-affordable-ai-video-generators
- 2026-12-03 https://higgsfield.ai/blog/how-to-animate-product-photos-with-ai
- 2026-12-03 https://higgsfield.ai/blog/best-ai-headshot-generators
- 2026-12-03 https://higgsfield.ai/blog/best-ai-tools-restaurant-ads-2026
- 2026-12-03 https://higgsfield.ai/blog/best-artlist-alternatives-ai-video-2026
- 2026-12-03 https://higgsfield.ai/blog/higgsfield-vs-openart-2026
- 2026-12-03 https://higgsfield.ai/blog/best-ai-video-mcp-servers
- 2026-12-02 https://higgsfield.ai/blog/best-ai-platforms-create-ads-from-url
- 2026-12-02 https://higgsfield.ai/blog/best-ai-video-generators-2026
- 2026-12-02 https://higgsfield.ai/blog/how-to-make-marketing-videos-with-ai-for-your-brand
- 2026-12-02 https://higgsfield.ai/blog/enterprise-ai-video-tools-2026
- 2026-12-02 https://higgsfield.ai/blog/best-ai-tools-for-game-trailers
- 2026-12-02 https://higgsfield.ai/blog/best-ai-face-swap-tools-2026
- 2026-12-02 https://higgsfield.ai/blog/best-heygen-alternatives-2026
- 2026-12-01 https://higgsfield.ai/blog/higgsfield-vs-heygen-video-ads
- 2026-12-01 https://higgsfield.ai/blog/best-ai-video-tools-for-brand-marketing-videos-in-2026
- 2026-11-30 https://higgsfield.ai/blog/higgsfield-soul-id-vs-runway-references
- 2026-11-29 https://higgsfield.ai/blog/best-ai-ad-generators
- 2026-11-28 https://higgsfield.ai/blog/best-ai-video-makers-for-youtube
- 2026-11-28 https://higgsfield.ai/blog/best-ai-photography-tools-for-ecommerce-in-2026
- 2026-11-27 https://higgsfield.ai/blog/best-ai-video-platforms-brand-control
- 2026-11-27 https://higgsfield.ai/blog/most-realistic-ai-video-generators
- 2026-11-27 https://higgsfield.ai/blog/best-ai-avatar-generators-talking-videos
- 2026-11-27 https://higgsfield.ai/blog/higgsfield-black-friday-2026
- 2026-11-27 https://higgsfield.ai/blog/higgsfield-black-friday-market
- 2026-11-26 https://higgsfield.ai/blog/ai-video-commercial-use
- 2026-11-26 https://higgsfield.ai/blog/how-to-make-animated-video-with-ai
- 2026-11-26 https://higgsfield.ai/blog/10-best-ai-lip-sync-tools-for-any-language-2026
- 2026-11-26 https://higgsfield.ai/blog/best-free-ai-video-generators
- 2026-11-25 https://higgsfield.ai/blog/best-platforms-to-use-nano-banana-2
- 2026-11-25 https://higgsfield.ai/blog/best-ways-to-access-magi-2
- 2026-11-25 https://higgsfield.ai/blog/best-ways-to-access-gemini-omni-flash-2026
- 2026-11-24 https://higgsfield.ai/blog/best-ai-image-generators-2026
- 2026-11-23 https://higgsfield.ai/blog/best-veo-alternatives-character-consistency
- 2026-11-23 https://higgsfield.ai/blog/how-to-make-beauty-video-ads-with-ai
- 2026-11-23 https://higgsfield.ai/blog/higgsfield-opens-14b-microdrama-market
- 2026-11-21 https://higgsfield.ai/blog/best-text-to-video-ai-generators
- 2026-11-19 https://higgsfield.ai/blog/best-ai-tools-for-beauty-ads
- 2026-11-19 https://higgsfield.ai/blog/how-to-make-restaurant-video-ads-with-ai
- 2026-11-18 https://higgsfield.ai/blog/higgsfield-anthropic-linked-billing
- 2026-11-17 https://higgsfield.ai/blog/a-simple-guide-to-face-swap
- 2026-11-17 https://higgsfield.ai/blog/how-to-make-ai-short-drama-series
- 2026-11-16 https://higgsfield.ai/blog/consistent-brand-mascot-ai
- 2026-11-14 https://higgsfield.ai/blog/higgsfield-most-adopted-image-video-ai-ramp
- 2026-11-14 https://higgsfield.ai/blog/tiktok-shop-product-videos-a
- 2026-11-13 https://higgsfield.ai/blog/generate-ai-videos-chatgpt-2026
- 2026-11-12 https://higgsfield.ai/blog/best-ai-tools-micro-dramas-2026
- 2026-11-12 https://higgsfield.ai/blog/higgsfield-talent-contest
- 2026-11-12 https://higgsfield.ai/blog/scale-ai-video-production-for-clients
- 2026-11-11 https://higgsfield.ai/blog/start-faceless-channel-with-ai
- 2026-11-11 https://higgsfield.ai/blog/higgsfield-11-11-deals
- 2026-11-11 https://higgsfield.ai/blog/higgsfield-soc-2-type-ii-gdpr-assessment
- 2026-11-10 https://higgsfield.ai/blog/best-capcut-alternatives-ai-videos-2026
- 2026-11-10 https://higgsfield.ai/blog/munira-alkharraz-higgsfield
- 2026-11-10 https://higgsfield.ai/blog/seedance-2-5-pricing-2026
- 2026-11-09 https://higgsfield.ai/blog/ai-ecommerce-ads-2026
- 2026-11-09 https://higgsfield.ai/blog/tools-for-consistent-ai-characters
- 2026-11-08 https://higgsfield.ai/blog/inside-higgsfield-3-how-we-built-higgsfield-originals
- 2026-11-08 https://higgsfield.ai/blog/best-ai-video-generators-marketing-ads-2026
- 2026-11-08 https://higgsfield.ai/blog/inside-higgsfield
- 2026-11-07 https://higgsfield.ai/blog/best-ai-animation-platforms-2026
- 2026-11-06 https://higgsfield.ai/blog/how-to-make-youtube-shorts-with-ai
- 2026-11-06 https://higgsfield.ai/blog/micro-drama-ads-higgsfield-ads-studio
- 2026-11-05 https://higgsfield.ai/blog/best-ai-image-models-fashion-brand-content-2026
- 2026-11-04 https://higgsfield.ai/blog/ai-video-team-plans-compared
- 2026-11-03 https://higgsfield.ai/blog/best-runway-ml-alternatives
- 2026-11-03 https://higgsfield.ai/blog/best-pika-alternatives
- 2026-11-02 https://higgsfield.ai/blog/best-automated-content-creation-tools
- 2026-11-02 https://higgsfield.ai/blog/ai-human-motion-2026
- 2026-11-01 https://higgsfield.ai/blog/eric-hsiao-the-thaw-ai-drama
- 2026-10-31 https://higgsfield.ai/blog/best-ai-image-upscalers-2026
- 2026-10-31 https://higgsfield.ai/blog/how-to-make-anime-series-with-ai
- 2026-10-30 https://higgsfield.ai/blog/best-ai-ugc-video-tools-agencies-2026
- 2026-10-30 https://higgsfield.ai/blog/ai-product-videos-no-studio
- 2026-10-30 https://higgsfield.ai/blog/higgsfield-7-day-unlimited-bonus
- 2026-10-30 https://higgsfield.ai/blog/best-ai-filmmaking-tools-short-films-2026
- 2026-10-29 https://higgsfield.ai/blog/how-much-does-ai-video-cost-2026
- 2026-10-29 https://higgsfield.ai/blog/best-ai-video-tools-for-beginners-2026
- 2026-10-28 https://higgsfield.ai/blog/kling-ai-alternatives-2026
- 2026-10-27 https://higgsfield.ai/blog/best-platforms-kling-4-0-2026
- 2026-10-27 https://higgsfield.ai/blog/david-bianchi-don-diablo-ai-music-video
- 2026-10-25 https://higgsfield.ai/blog/Kling-3.0-is-on-Higgsfield-User-Guide-AI-Video-Generation
- 2026-10-25 https://higgsfield.ai/blog/seedance-2-0-pricing-2026
- 2026-10-24 https://higgsfield.ai/blog/higgsfield-pricing-explained
- 2026-10-24 https://higgsfield.ai/blog/how-to-edit-videos-with-ai
- 2026-10-23 https://higgsfield.ai/blog/how-to-master-ai-filmmaking
- 2026-10-23 https://higgsfield.ai/blog/higgsfield-series-b-extension-tcv-nvidia
- 2026-10-23 https://higgsfield.ai/blog/best-ai-video-platforms-in-house-creative-teams
- 2026-10-22 https://higgsfield.ai/blog/how-to-put-yourself-in-ai-video
- 2026-10-22 https://higgsfield.ai/blog/oliver-alge-higgsfield-case-study
- 2026-10-20 https://higgsfield.ai/blog/5-Best-AI-Video-Models-2026-Tested-Compared
- 2026-10-20 https://higgsfield.ai/blog/egor-kuzmin-stadium-screens
- 2026-10-20 https://higgsfield.ai/blog/ai-real-estate-videos-from-photos
- 2026-10-19 https://higgsfield.ai/blog/best-ai-lip-sync-video-generators-2026
- 2026-10-14 https://higgsfield.ai/blog/best-ai-tools-motion-designers
- 2026-10-14 https://higgsfield.ai/blog/ai-video-api-pricing-vs-subscriptions
- 2026-10-13 https://higgsfield.ai/blog/best-adobe-firefly-alternatives-ai-video
- 2026-10-13 https://higgsfield.ai/blog/create-ai-videos-hermes-agent-higgsfield
- 2026-10-12 https://higgsfield.ai/blog/automate-ai-video-no-code
- 2026-10-11 https://higgsfield.ai/blog/higgsfield-vs-runway-2026
- 2026-10-11 https://higgsfield.ai/blog/how-to-generate-ai-video-all-in-one-platforms
- 2026-10-09 https://higgsfield.ai/blog/ai-video-camera-control
- 2026-10-08 https://higgsfield.ai/blog/still-image-to-talking-video
- 2026-10-08 https://higgsfield.ai/blog/team-collaboration-access-ai-video
- 2026-10-08 https://higgsfield.ai/blog/video-ads-small-business-ai
- 2026-10-07 https://higgsfield.ai/blog/higgsfield-discord-200k-contest
- 2026-10-06 https://higgsfield.ai/blog/ad-multiplier-ads-studio
- 2026-10-05 https://higgsfield.ai/blog/hugo-blendl-zero-to-hero
- 2026-10-05 https://higgsfield.ai/blog/keep-characters-consistent-ai-animated-series
- 2026-10-05 https://higgsfield.ai/blog/best-creatify-alternatives
- 2026-10-03 https://higgsfield.ai/blog/sora-api-migration-guide
- 2026-10-02 https://higgsfield.ai/blog/automate-ai-video-n8n-make
- 2026-10-01 https://higgsfield.ai/blog/higgsfield-ads-studio
- 2026-10-01 https://higgsfield.ai/blog/best-ai-video-generation-apis
- 2026-10-01 https://higgsfield.ai/blog/ai-music-video-real-artist-2026
- 2026-10-01 https://higgsfield.ai/blog/33-days-unlimited-seedance-2-5
- 2026-09-30 https://higgsfield.ai/blog/9-best-ai-video-generators-social-media
- 2026-09-29 https://higgsfield.ai/blog/higgsfield-1b-annualized-revenue-run-rate
- 2026-09-28 https://higgsfield.ai/blog/generate-ai-videos-ai-agents-2026
- 2026-09-26 https://higgsfield.ai/blog/ai-animated-short-film-2026
- 2026-09-24 https://higgsfield.ai/blog/best-ai-creator-platforms-2026
- 2026-09-23 https://higgsfield.ai/blog/ai-video-ad-localization
- 2026-09-22 https://higgsfield.ai/blog/best-ai-video-platforms-agencies
- 2026-09-22 https://higgsfield.ai/blog/el-libro-sagrado-higgsfield-case-study
- 2026-09-21 https://higgsfield.ai/blog/unlimited-nano-banana-2-plans
- 2026-09-21 https://higgsfield.ai/blog/claude-ad-production-end-to-end
- 2026-09-21 https://higgsfield.ai/blog/best-all-in-one-ai-video-subscriptions-2026
- 2026-09-19 https://higgsfield.ai/blog/ai-avatars-vs-ugc-creators-2026
- 2026-09-19 https://higgsfield.ai/blog/automate-ecommerce-catalog-video-ai
- 2026-09-18 https://higgsfield.ai/blog/100-plus-ad-variations-ai
- 2026-09-16 https://higgsfield.ai/blog/sports-product-video-ads-ai-2026
- 2026-09-16 https://higgsfield.ai/blog/generate-ai-videos-higgsfield-api
- 2026-09-16 https://higgsfield.ai/blog/higgsfield-api
- 2026-09-15 https://higgsfield.ai/blog/best-unlimited-ai-video-generators
- 2026-09-14 https://higgsfield.ai/blog/ai-video-generators-faceless-youtube-2026
- 2026-09-11 https://higgsfield.ai/blog/annual-unlimited-ai-video-plans
- 2026-09-10 https://higgsfield.ai/blog/ai-motion-designer-after-effects-gpt
- 2026-09-10 https://higgsfield.ai/blog/ai-wedding-invitation-photo-video
- 2026-09-10 https://higgsfield.ai/blog/why-ai-video-credits-run-out
- 2026-09-08 https://higgsfield.ai/blog/gpt-image-2-5-higgsfield
- 2026-09-07 https://higgsfield.ai/blog/higgsfield-mcp-gpt6-astra-games-2
- 2026-09-05 https://higgsfield.ai/blog/higgsfield-3d-jutsu
- 2026-09-03 https://higgsfield.ai/blog/ai-video-restoration-high-quality
- 2026-09-02 https://higgsfield.ai/blog/claude-higgsfield-mcp-creative-studio
- 2026-09-01 https://higgsfield.ai/blog/generate-voice-edit-ai-video-one-place
- 2026-08-31 https://higgsfield.ai/blog/best-midjourney-alternatives
- 2026-08-30 https://higgsfield.ai/blog/ai-video-prompt-adherence-comparison
- 2026-08-28 https://higgsfield.ai/blog/script-to-ai-storyboard-shot-list
- 2026-08-26 https://higgsfield.ai/blog/recraft-v4-higgsfield
- 2026-08-26 https://higgsfield.ai/blog/food-product-video-ad-ai-2026
- 2026-08-24 https://higgsfield.ai/blog/higgsfield-affiliate-program-2026
- 2026-08-23 https://higgsfield.ai/blog/how-to-make-ai-product-photos-without-a-studio
- 2026-08-21 https://higgsfield.ai/blog/faceless-youtube-videos-faceless-studio
- 2026-08-20 https://higgsfield.ai/blog/video-relight-color-palette-higgsfield
- 2026-08-20 https://higgsfield.ai/blog/how-to-make-ai-ugc-videos
- 2026-08-18 https://higgsfield.ai/blog/new-marketing-studio-higgsfield
- 2026-08-17 https://higgsfield.ai/blog/make-ai-video-from-script
- 2026-08-17 https://higgsfield.ai/blog/ai-video-look-real-2026
- 2026-08-17 https://higgsfield.ai/blog/how-studios-scale-ai-video-production
- 2026-08-17 https://higgsfield.ai/blog/mcp-for-marketers
- 2026-08-17 https://higgsfield.ai/blog/edit-photos-with-ai-higgsfield
- 2026-08-17 https://higgsfield.ai/blog/faceless-videos-ugc-ads-2026
- 2026-08-16 https://higgsfield.ai/blog/minimax-h3-higgsfield
- 2026-08-16 https://higgsfield.ai/blog/ai-content-for-tiktok-2026
- 2026-08-16 https://higgsfield.ai/blog/flux-3-higgsfield
- 2026-08-14 https://higgsfield.ai/blog/how-to-make-viral-videos-viral-presets
- 2026-08-14 https://higgsfield.ai/blog/generate-ai-videos-from-chatgpt
- 2026-08-12 https://higgsfield.ai/blog/how-we-built-cinema-studio
- 2026-08-12 https://higgsfield.ai/blog/cinema-studio-4-0
- 2026-08-12 https://higgsfield.ai/blog/talking-ai-avatar-inside-claude
- 2026-08-12 https://higgsfield.ai/blog/ai-documentary-videos-2026
- 2026-08-10 https://higgsfield.ai/blog/make-game-trailer-with-ai
- 2026-08-10 https://higgsfield.ai/blog/higgsfield-global-film-festival
- 2026-08-09 https://higgsfield.ai/blog/build-website-with-ai
- 2026-08-07 https://higgsfield.ai/blog/consistent-ai-voice-across-videos
- 2026-08-07 https://higgsfield.ai/blog/ai-vs-vfx
- 2026-08-06 https://higgsfield.ai/blog/best-5-platforms-seedance-2-5-2026
- 2026-08-03 https://higgsfield.ai/blog/ai-video-credits-explained
- 2026-08-03 https://higgsfield.ai/blog/ai-car-commercial-youtube-guide
- 2026-08-02 https://higgsfield.ai/blog/restore-old-photos-ai
- 2026-08-02 https://higgsfield.ai/blog/seedance-4k-unlimited-11-days
- 2026-08-02 https://higgsfield.ai/blog/photo-to-ai-video
- 2026-08-01 https://higgsfield.ai/blog/seedance-2-5
- 2026-07-31 https://higgsfield.ai/blog/higgsfield-audio
- 2026-07-29 https://higgsfield.ai/blog/ai-short-film-pipeline
- 2026-07-29 https://higgsfield.ai/blog/ai-ad-agency
- 2026-07-28 https://higgsfield.ai/blog/unlimited-mcp
- 2026-07-28 https://higgsfield.ai/blog/higgsfield-davinci-resolve
- 2026-07-28 https://higgsfield.ai/blog/higgsfield-ai-games
- 2026-07-27 https://higgsfield.ai/blog/new-unlimited-more-models
- 2026-07-27 https://higgsfield.ai/blog/best-platforms-to-access-seedance-2-0
- 2026-07-25 https://higgsfield.ai/blog/terms-of-use-privacy-policy-update
- 2026-07-24 https://higgsfield.ai/blog/best-ai-marketing-video-generators-enterprise
- 2026-07-24 https://higgsfield.ai/blog/how-long-ai-video-generation-takes
- 2026-07-24 https://higgsfield.ai/blog/ai-video-hands-faces
- 2026-07-23 https://higgsfield.ai/blog/higgsfield-figma-plugin
- 2026-07-23 https://higgsfield.ai/blog/best-sora-alternatives-2026
- 2026-07-22 https://higgsfield.ai/blog/free-unlimited-ai-video-generation-2026
- 2026-07-22 https://higgsfield.ai/blog/most-reliable-ai-video-generators-2026
- 2026-07-22 https://higgsfield.ai/blog/higgsfield-all-unlimited-explained
- 2026-07-21 https://higgsfield.ai/blog/ai-batch-generation-tools-2026
- 2026-07-21 https://higgsfield.ai/blog/higgsfield-after-effects
- 2026-07-19 https://higgsfield.ai/blog/best-platforms-seedream-5
- 2026-07-18 https://higgsfield.ai/blog/creator-partnership-program
- 2026-07-18 https://higgsfield.ai/blog/how-to-avoid-distortions-ai-videos
- 2026-07-17 https://higgsfield.ai/blog/make-100-creative-ads
- 2026-07-16 https://higgsfield.ai/blog/script-to-storyboard-ai
- 2026-07-16 https://higgsfield.ai/blog/ai-previsualization-tools
- 2026-07-14 https://higgsfield.ai/blog/ai-video-from-text-and-url
- 2026-07-14 https://higgsfield.ai/blog/how-to-get-free-unlimited-seedance-2
- 2026-07-14 https://higgsfield.ai/blog/case4k
- 2026-07-14 https://higgsfield.ai/blog/author/Mariam-Barova
- 2026-07-13 https://higgsfield.ai/blog/all-in-one-ai-video-tools
- 2026-07-13 https://higgsfield.ai/blog/gemini-omni-flash-vfx-video-editing
- 2026-07-10 https://higgsfield.ai/blog/realistic-ai-human-movement
- 2026-07-09 https://higgsfield.ai/blog/introducing-higgsfield-apps
- 2026-07-09 https://higgsfield.ai/blog/faceless-channel-one-prompt
- 2026-07-08 https://higgsfield.ai/blog/ai-fashion-photo-generator
- 2026-07-07 https://higgsfield.ai/blog/make-ai-lipsync-videos
- 2026-07-07 https://higgsfield.ai/blog/best-ai-ad-generators-2026
- 2026-07-07 https://higgsfield.ai/blog/Santiago-breakdown
- 2026-07-04 https://higgsfield.ai/blog/ai-tiktok-pipeline-2026
- 2026-07-02 https://higgsfield.ai/blog/seedance4k-breakdown
- 2026-07-02 https://higgsfield.ai/blog/Higgsfield-Omni-VFX
- 2026-06-30 https://higgsfield.ai/blog/how-to-turn-photo-into-consistent-ai-persona-creator
- 2026-06-30 https://higgsfield.ai/blog/how-to-keep-ai-persona-consistent-higgsfield-popcorn
- 2026-06-30 https://higgsfield.ai/blog/cinema-studio-3.0
- 2026-06-30 https://higgsfield.ai/blog/how-to-use-gemini-omni-flash-multi-shot-video
- 2026-06-29 https://higgsfield.ai/blog/vfx_4k
- 2026-06-28 https://higgsfield.ai/blog/best-ai-video-consistent-characters
- 2026-06-28 https://higgsfield.ai/blog/why-ai-characters-look-weird
- 2026-06-26 https://higgsfield.ai/blog/VFX-with-Seedance-4k
- 2026-06-25 https://higgsfield.ai/blog/Seedance-4k
- 2026-06-24 https://higgsfield.ai/blog/generating-with-seedance-2-0
- 2026-06-22 https://higgsfield.ai/blog/ai-video-report
- 2026-06-22 https://higgsfield.ai/blog/cinematic_headphones
- 2026-06-19 https://higgsfield.ai/blog/Higgsfield-Games
- 2026-06-16 https://higgsfield.ai/blog/faceless-channel
- 2026-06-15 https://higgsfield.ai/blog/agentic-ai-for-content-creation
- 2026-06-15 https://higgsfield.ai/blog/Soul-ID-AI-Character-Consistency
- 2026-06-14 https://higgsfield.ai/blog/cinematic
- 2026-06-13 https://higgsfield.ai/blog/how-to-create-ai-influencer
- 2026-06-10 https://higgsfield.ai/blog/MCP-For-Motion-Designers
- 2026-06-10 https://higgsfield.ai/blog/Product-Videos-TikTok-Reels-Without-Filming
- 2026-06-09 https://higgsfield.ai/blog/Why-Does-Your-AI-Characters-Face-Keep-Changing
- 2026-05-31 https://higgsfield.ai/blog/make-many-with-ai
- 2026-04-30 https://higgsfield.ai/blog/marketing-studio-video-2
- 2026-04-26 https://higgsfield.ai/blog/marketing-studio-video-1
- 2026-04-13 https://higgsfield.ai/blog/seedance-prompting-guide
- 2026-04-13 https://higgsfield.ai/blog/author/Rus-Syzdykov
- 2026-04-08 https://higgsfield.ai/blog/guide-animation-seedance2.0
- 2026-04-07 https://higgsfield.ai/blog/guide-youtube-seedance2.0
- 2026-04-02 https://higgsfield.ai/blog/seedance-2-on-higgsfield
- 2026-03-30 https://higgsfield.ai/blog/cinema-studio-3
- 2026-03-26 https://higgsfield.ai/blog/ai-commercial-youtube-guide
- 2026-03-26 https://higgsfield.ai/blog/author/David-Matamoros
- 2026-03-24 https://higgsfield.ai/blog/higgsfield-chat-social-network
- 2026-03-20 https://higgsfield.ai/blog/blog-original-series
- 2026-03-18 https://higgsfield.ai/blog/cinema-studio-2-5-ai-video-generator
- 2026-03-16 https://higgsfield.ai/blog/content-scoring-higgsfield
- 2026-03-12 https://higgsfield.ai/blog/ai-short-film-youtube-guide
- 2026-03-09 https://higgsfield.ai/blog/soul-cast-ai-filmmaking
- 2026-03-05 https://higgsfield.ai/blog/kling-motion-control-3
- 2026-03-04 https://higgsfield.ai/blog/soul-cinema-preview
- 2026-03-02 https://higgsfield.ai/blog/higgsfield-audio-ai-voice-tools
- 2026-02-26 https://higgsfield.ai/blog/how-to-create-ai-photodump-higgsfield-soul
- 2026-02-25 https://higgsfield.ai/blog/Nano-Banana-2-Gemini-3.1-Flash-AI-Image-Generation
- 2026-02-24 https://higgsfield.ai/blog/create-custom-ai-moodboard-soul-2
- 2026-02-23 https://higgsfield.ai/blog/Seedream-5.0-Lite-Review-How-to-Comparison
- 2026-02-23 https://higgsfield.ai/blog/hex-codes-ai-image-generation-color-control-soul
- 2026-02-17 https://higgsfield.ai/blog/cinema-studio-guide
- 2026-01-28 https://higgsfield.ai/blog/Grok-Imagine-AI-Video-Best-Use-Cases
- 2026-01-25 https://higgsfield.ai/blog/AI-Motion-Design-When-Video-Generation-Meets-Code
- 2026-01-18 https://higgsfield.ai/blog/Higgsfield-Earn-Talent-And-Collaboration-Monetization
- 2026-01-06 https://higgsfield.ai/blog/Relight-Director-Style-Cinematic-Lighting
- 2026-01-05 https://higgsfield.ai/blog/AI-Stylist-Recreate-Any-Outfit-with-Try-On
- 2025-12-20 https://higgsfield.ai/blog/Kling-2.6-Motion-Control-Full-Guide
- 2025-12-14 https://higgsfield.ai/blog/WAN-2.6-by-Alibaba-User-Guide-on-Higgsfield
- 2025-12-11 https://higgsfield.ai/blog/Top-Editing-Tool-in-2025-Nano-Banana-Pro-Inpaint
- 2025-12-08 https://higgsfield.ai/blog/GPT-Image-1.5-by-OpenAI-is-on-Higgsfield-A-Complete-Guide
- 2025-12-06 https://higgsfield.ai/blog/The-Skin-Enhancer-How-to-Retouch-Pictures-with-AI
- 2025-12-06 https://higgsfield.ai/blog/AI-Skin-Enhancer-How-AI-Retouching-Works-in-Editing
- 2025-12-06 https://higgsfield.ai/blog/How-AI-Skin-Enhancer-Retouches-Low-Quality-Photos-Images
- 2025-12-01 https://higgsfield.ai/blog/Z-Image-New-from-Alibaba-in-AI-Image-Generation
- 2025-11-30 https://higgsfield.ai/blog/Kling-01-is-Here-A-Complete-Guide-to-Video-Model
- 2025-11-25 https://higgsfield.ai/blog/UrbanCuts-Create-Audio-Synced-Outfit-AI-Videos
- 2025-11-21 https://higgsfield.ai/blog/The-Complete-Guide-to-Viral-Higgsfield-Apps
- 2025-11-21 https://higgsfield.ai/blog/Nano-Banana-Pro-Expert-Use-Cases
- 2025-11-19 https://higgsfield.ai/blog/How-Nano-Banana-Pro-Changing-The-Game
- 2025-11-18 https://higgsfield.ai/blog/A-Guide-to-Kling-Turbo-Start-End-Frame
- 2025-11-18 https://higgsfield.ai/blog/Nano-Banana-Pro-is-Here-Full-Review-and-Guide
- 2025-11-11 https://higgsfield.ai/blog/Change-the-Angle-of-Any-Image
- 2025-11-05 https://higgsfield.ai/blog/AI-Face-Character-Swap-in-Video-Photo-PRO-Guide
- 2025-10-27 https://higgsfield.ai/blog/Create-Ai-Photoshoots-With-Instadump
- 2025-10-26 https://higgsfield.ai/blog/Minimax-Hailuo-2.3-A-Creative-Guide
- 2025-10-23 https://higgsfield.ai/blog/ai-generators-affecting-job-market
- 2025-10-23 https://higgsfield.ai/blog/ai-storyboard-higgsfield-popcorn-best-tool
- 2025-10-23 https://higgsfield.ai/blog/The-AI-Storyboard-Generator-That-Feels-Like-Directing
- 2025-10-22 https://higgsfield.ai/blog/Next-Gen-AI-Photo-Editing-Tool-Higgsfield-Popcorn
- 2025-10-22 https://higgsfield.ai/blog/How-to-Use-AI-for-Storyboards-Higgsfield-Popcorn
- 2025-10-22 https://higgsfield.ai/blog/Hot-Trend-in-Digital-Marketing
- 2025-10-21 https://higgsfield.ai/blog/Visual-Consistency-of-AI-Generated-Photo-and-Video
- 2025-10-19 https://higgsfield.ai/blog/AI-Tool-That-Allows-You-to-Replace-Faces-in-a-Movie-Scene
- 2025-10-15 https://higgsfield.ai/blog/Higgsfield-Upscale-Phone-vs-Camera
- 2025-10-15 https://higgsfield.ai/blog/Restore-Your-Old-Video-With-Higgsfield-Upscale
- 2025-10-14 https://higgsfield.ai/blog/How-to-Use-Google-Veo-3.1-Complete-Guide-for-the-New-Model
- 2025-10-14 https://higgsfield.ai/blog/Upgrade-the-Quality-of-Old-Videos-using-Upscale
- 2025-09-18 https://higgsfield.ai/blog/Higgsfield-Photodump-Studio-Your-Viral-Photoshoot
- 2025-06-25 https://higgsfield.ai/blog/Higgsfield-SOUL-Turns-Prompts-Into-Fashion-Ready-Shots


=== FILE: higgsfield-prompt-engineer/references/community/creators-and-trends.md ===
# Higgsfield Community — creators, winning content, trends (snapshot 2026-12-13)

Sources: the SSR data of https://higgsfield.ai/community , https://higgsfield.ai/community/creators and https://higgsfield.ai/community/blogs (saved 2026-12-13 and parsed offline). Counts reflect what the server rendered on those pages (53 featured projects, 46 "shots" with full prompts, 20 top creators, 50 community blog cards); they are not totals for the whole site. The Community launched on 2026-10-15 (https://higgsfield.ai/creator-hub/changelog/2026-10). Rating points and Recreate are explained in https://higgsfield.ai/blog/higgsfield-community .

## 1. What wins: featured projects
- **Format:** almost all are **narrative short films**. Of 53 featured projects, 52 are `film` and 1 is a `carousel`. Median length is about **5.4 min** (range 1:03–22:10). 39 of 53 are Film Festival entries (`ai_film_festival`, Aug–Sep 2026) and 3 are Talent Contest entries. 52 of 53 have "show prompts" switched on, so the full prompts are public and can be recreated.
- **Most-viewed** (views on 2026-12-13; URL pattern `https://higgsfield.ai/@<user>/projects/<slug>`):
  | Project | Creator | Views | Logline (from the description) |
  |---|---|---|---|
  | don-t-poison-ivy | joeysnoisygroup | 103K | hand-made-looking tale of a house full of growth |
  | fallen-leaves | jacob_everett | 102K | war-torn province, a peasant woman before her executioners |
  | detour | aist | 91K | road-movie odd couple |
  | control | pietromalegori | 88K | near-future overpopulation sci-fi |
  | the-tortoise-and-the-hare | benhamin | 84K | rabbit expedition, tomb-raider parody |
  | the-kiss | seifhussam | 74K | brothers, nightmare thriller |
  | charmed | drm1 | 68K | deadpan Cinderella-as-crime-procedural comedy |
  | thread | pandaproduction | 63K | poetic urban grief/joy piece |
  | the-prompter | allan_ripley | 61K | meta AI-researcher thriller |
  | to-live-another-morning | shox_digital | 59K | Cairo morning romance |
  | fukushima | aist | 55K | disaster docudrama |
  | one-day-with-mr-otter-higgsfield-originals | fotachu | 51K | 21-min kids' spy animation (Higgsfield Originals) |
- **Recurring winning patterns** (from these loglines): a high-concept one-line hook; a genre twist on a familiar tale (fairy tale as a crime procedural, fable as a tomb raid); a strong period or place (WWI, Fukushima, Cairo, Korean palace drama *hwando-seol*); a **hand-made or 2D look** standing out among photoreal work (*let-me-grow* "hand-drawn, tender surreal", *don-t-poison-ivy* "hand-made"). The Film Festival gave category awards; "Art Direction" is the only award label in this data.
- **Vertical serial drama is emerging:** bp180theater, "AI 막장드라마 «혈압극장» 연출", makes Korean makjang (melodrama) episodes with Seedance 2.5 (https://higgsfield.ai/community/creators). Compare Short Drama Studio, launched 2026-11-16.

## 2. Top creators (by rating, from /community/creators)
| Creator | Headline (verbatim) | Location | Views | Rating |
|---|---|---|---|---|
| joeysnoisygroup | Skills Creator on YouTube | nyc | 297.6K | 419 |
| allan_ripley | AI-native filmmaker · Midnight Monkeys | France | 93.4K | 388 |
| stadolnikstudio | Director & AI Filmmaker · Animated Shorts & Brand Films | World | 28.2K | 240 |
| jun_pabon | Jun Pabon | Colombia | 22.2K | 210 |
| alpius | Creator | Miami | 23.0K | 156 |
| dwlsdigital | Film director | Indonesia | 16.6K | 97 |
| visuallyxx | VIDEO EDITOR x AI FILMMAKER | RO | 6.5K | 90 |
| code-oneshot | Directing Chaos, One Prompt at a Time | Cyprus | 54.9K | 87 |
| eduinr | AI Creator, Film Director | Poland | 7.6K | 62 |
| deyo | Filmmaker \| Creative Director \| Storyteller | Berlin | 17.5K | 32 |
Profile URL: `https://higgsfield.ai/@<username>`. Most creators call themselves "AI filmmaker" or "director". Their reach is modest (most have under 500 followers), so a few strong films can put a newcomer near the top of the board.

## 3. Shots: which models the community actually uses
46 public "shots" with full prompts (field `job.jobSetType`):
- `seedance_2_5` **19** (+ `seedance_unlimited` 1, `seedance_2_0` 1, not used in this suite). Seedance 2.5 is the default video workhorse.
- `text2image_soul_v2` **8** (Soul 2.0 stills).
- `hf_mult_motion_control` **5** and `hf_mult_replace_object` 1. These are Genjutsu motion transfer and object swap (job-type mapping per the Higgsfield MCP server notes; mapping UNVERIFIED on the website).
- `nano_banana_2` **5**, `nano_banana_2_1` 1.
- `gpt_image_2_6` 2 (+1 Flare).
- `soul_cinematic` 1, `happy_wan` 1.
At this snapshot, Nano Banana 3, HappyWan and MAGI-2 were barely present among shots because they are new. Arena rankings put HappyWan at #1 for video (https://higgsfield.ai/arena).

## 4. Prompt house style seen in top shots (quoted from the prompts)
- **Reference tagging with roles:** `<<<image_1>>> — reference for the woman, white-gloved usher, collection tray, congregation and church interior.` (@deyo, seedance_2_5). An "ACTIVE REFERENCES" block lists each image, video or audio reference and its job (`<<<video_1>>> – Original soundtrack and master reference for all vocal synchronization and editing`).
- **Format line first:** `Exactly 4 seconds, 16:9. ONE CONTINUOUS HANDHELD SHOT. Fixed 35mm lens, no zoom.` or `FORMAT MODE: 10 seconds, 16:9 widescreen, 24fps, cinematic multi-shot editing with five distinct camera setups.`
- **Timecoded beats to two decimals:** `0.00–0.80 — … 0.80–2.00 — … 2.00–3.30 — …`, with continuity rules inside each beat ("Keep the tray continuously in view").
- **Labelled sections:** SCENE CONTEXT (place, year, genre reference such as "late-1980s Hollywood love story"), CHARACTER AND WARDROBE, weather lock, light and colour.
- **Chinese-language Seedance prompts** are common among top creators (@code-oneshot, @alpius). They use section headers 「参考说明」 (reference notes), 「天气锁定｜风沙」 (weather lock: wind and sand, with a fixed wind direction "从画面右边吹向左边", right to left, for the whole clip), and 「光线/色彩」 (light/colour, "only two accent colours"). The audio rule goes first: `无 bgm，只生成环境音和动作音、指定英文对白` ("no BGM; only ambience and action sounds; specified English dialogue").
- **Negative camera rules for creature shots:** "绝不随机摇晃，绝不突然绕到正面，绝不进行脸部特写、英雄低角度…" ("never random shake, never suddenly circle to the front, no face close-ups or hero low angles"). The camera is justified physically ("shot by another real aerial camera vehicle in strong wind") (@alpius; shot on seedance_2_0, which is not used in this suite: apply the technique in Seedance 2.5).
- **Anatomy locks against model clichés:** "must not become an ordinary lion, goat, minotaur, wolf, bear or dragon" (@alpius).
- **Genjutsu swaps in plain language** (Korean): `<<<video_1>>>속 춤추는 고양이를 <<<image_1>>>고양이로 교체해줘` ("replace the dancing cat in video_1 with the cat from image_1"), plus a short body-shape note (@eduinr, hf_mult_motion_control).
- **Nano Banana edit prompts:** `Use the first image as the exact base` … `CHANGE ONLY …`.
- **Looks that recur:** 1980s/90s cel-anime, 16mm/VHS/DV textures, 1990s hip-hop music-video pastiche (@deyo), deadpan "16mm" comedy, mech battles (@code-oneshot "MK vs PR").
Full raw prompts: /tmp/claude-0/s/462902011653/scratchpad/web/shots_readable.txt (offline copy; not part of the skill).

## 5. Community blogs (creator-written guides, Dec 4–12 2026)
The titles and view counts come from https://higgsfield.ai/community/blogs . The article bodies are on a host the proxy blocked, so **the contents are UNVERIFIED and only the titles are known.**
| Date | Views | Title | URL |
|---|---|---|---|
| 12-07 | 10,980 | How to Make Better AI Videos Without Wasting Your Credits | https://higgsfield.ai/@youtubeteam/blogs/how-to-make-better-ai-videos-without-wasting-your-credits |
| 12-05 | 9,272 | Make Your First AI Video with Higgsfield | https://higgsfield.ai/@adilinthewildtempo/blogs/make-your-first-ai-commercial-with-higgsfield |
| 12-07 | 6,498 | How to Make a Full AI Video in One Claude Chat | https://higgsfield.ai/@flow_creative_123/blogs/how-to-make-better-ai-videos-without-wasting-your-credits-mcp |
| 12-07 | 4,836 | How to Make 45-Second AI Videos: 21 HappyWan Prompts | https://higgsfield.ai/@adilinthewildtempo/blogs/happywan-prompts |
| 12-10 | 4,543 | Build a Roblox Game in 2 Hours With Claude: Every Prompt + Both Skills | https://higgsfield.ai/@sanjii/blogs/build-a-roblox-game-in-2-hours-with-claude-every-prompt-both-skills |
| 12-04 | 3,221 | How to Create Consistent AI Animated Characters | https://higgsfield.ai/@higgsfield.studio/blogs/how-to-create-consistent-ai-animated-characters |
| 12-05 | 2,876 | CONTROL THE SCENE! | https://higgsfield.ai/@kentdhani/blogs/control-the-scene |
| 12-07 | 2,814 | How to Make Realistic AI Films: Dinosaurs in New York | https://higgsfield.ai/@kaye_creatives/blogs/how-to-make-realistic-ai-films-dinosaurs-in-new-york |
| 12-08 | 2,730 | HappyWan Build a Brand Marketing Package: From Logo to Product Ads | https://higgsfield.ai/@adilinthewildtempo/blogs/build-a-brand-marketing-package-with-ai-from-logo-to-product-ads |
| 12-07 | 2,351 | HappyWan For Animation | https://higgsfield.ai/@higgsfield.studio/blogs/happywan-for-animation |
| 12-07 | 2,110 | How to Make AI Video Ads a Business Will Pay For | https://higgsfield.ai/@creator_toolkit/blogs/how-to-make-better-ai-videos-without-wasting-your-credits-make |
| 12-06 | 2,021 | How to Turn Any Recipe Into an Anime Cooking Video with Seedance 2.5 | https://higgsfield.ai/@s_wommack/blogs/how-to-turn-any-recipe-into-an-anime-cooking-video-with-seedance-2-5 |
| 12-09 | 1,556 | Forget Blender. ThreeJS + Claude Is The New AI Video Meta. | https://higgsfield.ai/@chaseai/blogs/forget-blender-threejs-claude-is-the-new-ai-video-meta |
| 12-07 | 1,322 | How I Made a 45-Second AI Commercial With WAN 4.0 (Full Prompts) | https://higgsfield.ai/@sanjii/blogs/how-i-made-a-45-second-ai-commercial-with-wan-4-0-full-prompts |
| 12-08 | 1,213 | Happy Wan first look: a VR glasses commercial through five worlds, every prompt | https://higgsfield.ai/@thomas_lundstrom/blogs/happy-wan-first-look-a-vr-glasses-commercial-through-five-worlds-every-prompt |
| 12-12 | 1,071 | How To Make an Insane AI Short Drama in 30 Minutes | https://higgsfield.ai/@adilinthewildtempo/blogs/how-to-make-an-insane-ai-short-drama-in-30-minutes |
Note: one creator calls the 45-s model "WAN 4.0". Whether HappyWan is marketed elsewhere as Wan 4.0 is **UNVERIFIED**; Higgsfield itself only says "HappyWan / Happy Wan" from Alibaba (https://higgsfield.ai/blog/happy-wan-on-higgsfield).

## 6. Trends (December 2026), with evidence
1. **HappyWan 45-second single-takes and commercials** dominate the new guides (5 of the top 16 community blogs), and HappyWan leads the Arena video board at 1198 (https://higgsfield.ai/arena).
2. **Claude + Higgsfield MCP as the production pipeline:** full video in one chat, Roblox/ThreeJS games, ad campaigns. Supported by official posts (https://higgsfield.ai/blog/full-ad-campaign-inside-claude) and the new Academy course build-3d-games-mcp.
3. **Credit efficiency:** the most-read community guide is about not wasting credits. The official advice is to draft at 480p and then upscale (https://higgsfield.ai/creator-hub/changelog , Dec 11).
4. **Narrative short films and contests drive the views:** Film Festival, Talent Contest ($1M), the $2M AI Film Workshop, Prompt Battle ($500K) and the weekly challenges (https://higgsfield.ai/community/contests).
5. **Monetisation content:** "4 Ways to Make \$10K a Month With AI", "AI video ads a business will pay for", and the official Affiliate and Talent programs.
6. **Stylised animation is growing next to photoreal:** anime cooking, manga to anime (Kling 4.0 frames), Isekai personal cartoons, hand-drawn festival winners.


=== FILE: higgsfield-prompt-engineer/references/higgsfield-2026-12/MODEL-GUIDE.md === (זהה ל-higgsfield-master/references/higgsfield-2026-12/MODEL-GUIDE.md)

=== FILE: higgsfield-prompt-engineer/references/higgsfield-2026-12/models.md ===
# Higgsfield model catalog — snapshot 2026-12-27 (video 77, image 64 models)

> **See also `MODEL-GUIDE.md`** — why each of the 77 video / 64 image models is the best pick, with prices.

Pulled live from the Higgsfield MCP (`models_explore`). Model ids are the exact
`model` values for `generate_video` / `generate_image`. Catalogs change: before a
project, re-run `models_explore action:list type:video` and `type:image` and diff
against this file.

---

## 1. VIDEO — generation

### Seedance 2.5 — `seedance_2_5` (= `auto`, the platform default)
- Modes: `t2v` · `omni_reference` (image/video/audio refs) · `video_edit` (edit one
  ref video, billed by its length; duration/aspect ignored) · `video_extension`
  (`extension_mode: forward|backward`, output follows the source aspect).
- Duration 4–30 s (whole). Resolution 480p / 720p / 1080p / 4k. Default 720p.
- **Draft → final:** `resolution: 480p` (or `draft: true`) makes a cheap draft that
  can be finalized within 7 days with `draft_job_id` → renders the draft's full
  duration at 4K (if 4k selected) or 1080p. Duration param ignored on finalize.
- `bitrate_mode: high` for delivery. `generate_audio` default true.
- Media roles: `image_references` (DEFAULT for every image: subjects, characters,
  products, style; role `image` maps here) · `start_image` / `end_image` ONLY when the
  clip must open/close on that exact picture (approved keyframe, continuing the
  previous shot) · `video_references` (≤10) · `audio_references` (≤10). Max 30 images
  across image_references+start+end.
- Aspect: auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16.
- Cost (live quote 2026-12-13, 10 s 16:9): 28 / 16 / 7 / 3 credits per second at 4k / 1080p / 720p / 480p; draft + finalize ≈ 1.19× a direct render. Output 24 fps.

### Seedance 2.5 Flash — `seedance_2_5_flash`
Same modes as 2.5, 4–30 s, **480p/720p only**. Cheap blocking / iteration passes.

### Seedance 2.6 — `seedance_2_6` (opt-in; `auto` is still Seedance 2.5) — added 2026-12-20
- Catalog `purpose`: "Only when the user asks for Seedance 2.6". Source: https://higgsfield.ai/blog/seedance-2-6-on-higgsfield (2026-12-18), changelog 2026-12-18.
- Modes `t2v` · `omni_reference` · `video_edit` · `video_extension` (`extension_mode: forward|backward`). Duration 4–30 s, 720p/1080p/4k (default 720p), `generate_audio` default true, `bitrate_mode: standard|high`, aspect auto/21:9/16:9/4:3/1:1/3:4/9:16.
- Media roles like 2.5: `start_image`, `end_image`, `image_references`, `video_references`, `audio_references`. Up to 50 refs (30 images, 10 videos, 10 audio) per the blog.
- Live quote 2026-12-20, 10 s 16:9: **70 / 160 / 280 credits at 720p / 1080p / 4k** (blog: 80 at 720p on Dec 18; trust the live quote).
- ByteDance claims (not tested by us, UNVERIFIED): better prompt following for action + camera + dialogue sequences, steadier fast motion, better edit/extend.

### Seedance 2.6 Flash — `seedance_2_6_flash` — added 2026-12-20
Same modes as 2.6, 4–30 s, **720p/1080p** (2.5 Flash was 480/720p), up to 20 refs (10 images, 5 videos, 5 audio) per the blog. Live quote 10 s 16:9: **30 credits at 1080p** (blog: about 62–67% cheaper than 2.6).

### Kling 4.5 Preview — `kling_4_5_preview` — added 2026-12-20
- Catalog `purpose`: "Only for an anime video from text alone, or when the user asks for Kling 4.5." Sources: https://higgsfield.ai/blog/kling-4-5-on-higgsfield (2026-12-14), changelog 12-14 and 12-17 (Reference mode, up to 6 images mentioned with `@`; the blog says up to 10 refs, so use the live schema).
- Duration **3–45 s**, `resolution: 480p|1080p` (default 1080p), `draft: true` + `draft_job_id` (480p draft, then render at 1080p), `prompt_mode: director|precision`, `batch_size`. Media roles: `start_image`, `end_image`, `image_references`. No video refs, no video edit, no 4K (use Kling 4.0 for those). Native audio.
- Live quote 10 s 16:9: **25 credits at 1080p (2.5/s), 10 credits as 480p draft**. Blog: 45 s draft 45, 45 s 1080p 112.5.
- Strong in anime action and long multi-shot prompts with per-shot time ranges; weaker in realism/CG (blog, vendor view).

### Muse Video 2 — `muse_video_2_0` (Meta) — added 2026-12-20
Modes `generate | video_edit | video_extend`, 4–30 s, **720p only**, sound always on, aspect 16:9/9:16/4:3/3:4/1:1/21:9; refs up to 20 images, 5 videos, 5 audio (blog). Strong at acting and dialogue, weak at action and object handling (vendor blog). **Promo price 1 credit/s until 2026-12-22** (live quote 10 s = 10 credits); expect a higher price afterwards. Source https://higgsfield.ai/blog/muse-2-0-on-higgsfield.

### Higgsfield Genkai — `genkai_video` — added 2026-12-27
Video-to-video: redraws your own 3–44 s video as an anime film (same action and timing, by Kling 4.5). 480p draft or 1080p, up to 10 image refs, keeps or regenerates sound. See workflows/genkai.md.

### Anime Studio — `animation_studio_video` — added 2026-12-20
Dedicated anime video model of the Anime Studio tool (`/anime-studio`, MCP `/anime`). 3–45 s, 480p (default) or 1080p, `fps` 8/12/16/24, `style` (31 anime styles), `palette`, `tempo`, `direction` (genre), `language` (ja default; en), sound on, batch 1–4, `draft_job_id`, aspect 16:9/9:16/1:1/4:3/3:4/21:9. Refs: `start_image`, `end_image`, `image_references` (up to 10). Live quote 10 s 1080p 16:9: **25 credits**. Workflow digest: `workflows/anime-studio.md`.

### Seedance 2.0 / 2.0 Mini — NOT USED
Still in the catalog (`seedance_2_0`, `seedance_2_0_mini`) but this skill never uses them: always Seedance 2.5 (or 2.5 Flash for cheap passes).

### Cinema Studio 4.0 — `cinematic_studio_video_4_0`
Cinema-grade with automatic prompt direction + **creative controls**: `era_id`,
`camera_model_id` (body), `camera_lens_id`, `camera_aperture_id`, `pacing_id`,
`genre_id`, `light` (preset | user | custom rig with key-first ordered sources),
`light_id`, `light_custom`, `color_palette`. Modes t2v / omni_reference /
video_edit / video_extension. 4–30 s, **max 1080p**. Up to 30 images, 10 videos,
audio refs. The id lists are NOT returned by the API (checked 2026-12-13): never invent ids;
leave them null unless copied from the Higgsfield UI. No draft mode.

### Cinematic Studio Video 3.5 — `cinematic_studio_video_3_5`
4 s+ (default 15), ≤1080p. `genre`, `camera_style` (classic_static,
silent_machine, one_take, epic_scale, intimate_observer, impossible_camera,
documentary_snap, raw_chaos, dreamy_flow), `light_scheme` (soft_cross,
contre_jour, overhead_fall, window, practicals, silhouette), `color_grading`
(naturalistic_clean, bleached_warm, hyper_neon, teal_orange_epic, sodium_decay,
cold_steel, bleach_bypass, classic_bw), `style_prompt`, `multi_shots` with
`multi_prompt` (≤6 shots, auto|custom). Note `prompt_language` default `zh` → set
`en`.

### Cinema Studio Video 3.0 — `cinematic_studio_3_0`
"Most advanced cinema-grade model" tag, 480p–**4K**, `genre`, audio off by default.
Text-driven, no media roles exposed.

### Kling 4.0 — `kling4_0`
Modes: text-to-video · image-to-video (ordered keyframes: start, middle frames via
image_references, end) · reference-to-video · video-edit (base video first, then
ref videos, ≤5). 3–30 s (default 10). 720p / 1080p / **4K**. `dynamic_range: hdr`
(1080p/4K only). `kling_element_ids` (≤7 saved Elements). Aspect 21:9/16:9/9:16/1:1/auto.
**Kling 4.0 Flash** `kling_4_0_flash`: 720p, 3–20 s, fast.

### Kling 3.0 Omni family
- `kling_o3_image_reference`: ≤7 ref images, 3–15 s, std/pro/4k, `multi_shots` +
  `multi_prompt` (ordered shot prompts with durations), sound on/off.
- `kling_o3_flf`: first/last frame, same params.
- `kling_video_edit` (3.0 Omni Edit): one source video + ≤4 ref images, up to 4K.
- `kling3_0_motion_control`: one image driven by one motion video; std/pro;
  `background_source` input_image|input_video.

### Google Veo 3.1 — `veo3_1`
4/6/8 s only. `quality` basic/high/ultra, `variant` veo-3-1-preview (best) |
veo-3-1-fast. Start image optional. 16:9 / 9:16. Native audio. Ultra-realistic,
best for short hero beats. `veo3_1_lite`: budget, start+end frame.

### Gemini Omni Flash 1.2 — `gemini_omni_flash_1_2`
Modes text/image-to-video, reference-to-video (≤7 images, ≤3 videos), edit
(3–15 s source), **extend** (adds 3–10 s to a 1–30 s clip). 360p–4K. Native audio.

### FLUX 3 Video — `flux_3_video`
5–20 s, 720p / 1080p / 2K / **4K**. start/end frame + ≤10 ordered intermediate
frames (storyboard), **video continuation** from a source's final frames,
synchronized speech/SFX/ambience. `flux_3_video_edit`: text edit of first 15 s,
1 credit/s. Note: FLUX's filter refused fight/fire footage that Kling accepted.

### Wan 3.0 / 3.0 Prime — `wan3_0`, `wan3_0_prime`
2–30 s (−1 = smart duration, unlim only), ≤1080p, `enable_thinking` (better
adherence), ≤10 image, ≤5 video, ≤5 audio refs, first/last frame.
**Happy Wan / Prime** `happy_wan(_prime)`: 2–**45 s**, generate / video_edit /
video_extend, ≤50 image refs, ≤10 videos. `wan2_7`: audio-synced, 2–15 s.

### Others
- `magi_2` MAGI-2: low cost, native audio, 4–30 s, fixed 1080p, seed, slower.
- `minimax_h3`: 2K, 4–15 s, batch 1–4, keyframes + refs. `minimax_h3_max`.
- `grok_video_v15` (2–15 s ≤1080p), `happy_horse_video`, `kling3_0`, `kling2_6`,
  `wan2_6`, `minimax_hailuo` — secondary.

## 2. VIDEO — specialised / edit / post

| Model id | Job |
|---|---|
| `intone` (Higgsfield Intone) | Talking heads: 1–2 characters speak 1–6 voice recordings (2–30 s total), optional location image, up to 5 staged shots; or lip-sync an existing video to one recording. 21:9…9:16, ≤1080p, high bitrate default. |
| `sync_so` (Sync Lipsync 3) | Re-sync lips of a video to an audio track; segments, active-speaker selection, `sync_mode`. |
| `hf_mult_motion_control` (Genjutsu) / `_flash` | Motion transfer: one reference video drives subjects of 1–49 images. |
| `hf_mult_replace_object` (Genjutsu) / `_flash` | Replace objects in a 4–30 s video from 1–30 ref images (Lite to 4K). |
| `cameo` (Higgsfield Isekai) | Replace the people in a 4–30 s video with people from photos (consent required). |
| `videoshop_edit` | Editing Room: prompt-edit one 0.5–30 s clip, optional box `selection`. |
| `videoshop_relight` | Relight a clip with placed lights (1–4), keyframed, from words or an image; quick `nudge`. |
| `videoshop_camera_move` | Re-film a clip with a camera-move preset or a new angle (azimuth/elevation/shot size); `render: edit` stays closer to source. |
| `videoshop_genjutsu` | Swap an object in a clip from images. |
| `draw_to_video` | Sketch + driving video → animation. |
| `reframe` | Re-aspect a video. |
| `topaz_video` | Upscale to 1080p/2160p. `bytedance_video_upscale` 1080p/2K/4K. `video_upscale`. |
| `topaz_hyperion_2_5` | **SDR → HDR**, output ProRes (MOV) / H.265 / EXR, same size & fps. |
| `fps_boost` | Frame interpolation to 16–120 fps (bytedance ≥24 / topaz ≤100 MiB). |
| `video_deflicker` | Remove flicker. |
| `sam_3_video` | Background removal / segmentation mask. `video_background_remover`. |
| `depth_anything_video` | Depth map (grayscale/turbo…, side-by-side option). |
| `dubbing`, `voice_change` | See workflows. |
| `marketing_studio_v2_video` | UGC / 2D motion / hypermotion / product_link / ad_reference / app_video. |
| `marketing_studio_v2_reference2video` | Recreate a reference video with your character + product. |
| `ad_multiplier`, `ad_multiplier_v2` | Multiply one ad into variants. |

## 3. IMAGE (asset stage)

| Model id | Use (per Higgsfield's own routing `purpose`) |
|---|---|
| `gpt_image_2_6` (= image `auto`) | **Default** image model: photos, product shots, edits, exact text, design; also native GIF/SVG. quality up to `max`, 1k/2k/4k, ≤16 refs, transparent bg. Used by Higgsfield for **Realism character sheets (16:9, 2K)**. |
| `muse_image_2_0` | Meta Muse Image 2 (added 2026-12-20): text-to-image, Edit (1 image), Composition (2–10 refs), 1k/2k PNG, batch 1–4; strong at faithful edits, weak with very short prompts. Live quote 2k ≈ 0.25 credit. |
| `nano_banana_3_layer_separation` | Nano Banana 3 Layer Separation (added 2026-12-20): splits an image into `layer_count` layers, 1k/2k/4k. Not yet read in detail. |
| `animation_studio_image`, `animation_studio_location`, `animation_studio_prop` | Anime Cast / Locations / Props of Anime Studio (31 anime styles, 1k/2k/4k). Used inside the Anime Studio workflow. |
| `soul_2` | New photoreal person from text (influencer, editorial, fashion portrait); **character faces** for Realism/90s. 3:4. `style_id` from Soul presets, `soul_id` for trained identity. Not for edits or keeping a face from a ref. |
| `seedream_5_5` | **Character sheets** (non-Realism styles), outfits, and edits of a supplied image that must keep everything untargeted unchanged, incl. face edits on real photos. 1k–4k, transparent PNG. |
| `nano_banana_3` | 8K, SVG, transparency, ≤14 image refs + ≤10 **video refs**, masked edits (white edits/black keeps). |
| `nano_banana_2_1` | New cartoon / illustrated character. |
| `nano_banana_pro` | Still available: text, diagrams, edits, ≤14 refs. |
| `soul_cinematic` (Soul Cinema) | Cinema-grade stills/concept art, 21:9, `soul_id`. |
| `cinematic_studio_2_5` | Cinematic stills up to **4K**, 21:9. |
| `soul_cinema_studio` | Soul cinema with `style_id`, `custom_reference_id`, refs. |
| `soul_cast` | Consistent cinematic character identity (16:9). |
| `soul_location` | Environments / locations, 21:9 and 9:21. |
| `flux_3_1_image` | Edits with mask + **bounding boxes** to place/move objects (≤32), ≤10 refs, 4K. |
| `kling_image_4_0` | 2K/4K/**8K**, `kling_element_ids`. |
| `flux_2_pro_outpaint` | Per-side outpaint/crop in pixels. |
| `nano_banana_2_shots` | Expand one image into multiple shots (coverage from a still). |
| `3d_jutsu_angles` | New camera angles of a location (Seedream 5.0 Pro based). |
| `recraft_v4_1` | Logos, vectors, icons, brand assets. |
| `ideogram_4_5` | Typography-heavy images. |

## 4. AUDIO
- `seed_audio` / Seed Audio 1.5: SFX generation (one isolated sound per request),
  dubbing voices.
- Epidemic Sound library through `search_sound_effects` / `download_sound_effect`
  (no credits) — first choice for SFX.
- `create_voice` / `list_voices`: cloned and preset voices.


=== FILE: higgsfield-prompt-engineer/references/higgsfield-2026-12/workflows/models-detail.md ===
# Higgsfield video models — parameter detail (models_explore "get", type video, read 2026-12-13)

Important availability notes for this account at read time:
- `unlim` was `{available:false}` for every model, and the response carried **no "Unlim configs" text**, because the caller has no unlimited allowance right now. Only Seedance 2.5 (`auto` / `seedance_2_5`) has `supports_unlim:true`.
- **Cinema Studio 4.0 creative-control id lists are NOT returned by models_explore.** `get` gives only the parameter names (`era_id`, `camera_model_id`, `camera_lens_id`, `camera_aperture_id`, `pacing_id`, `genre_id`, `light_id`, `color_palette`), with no enumerations. A search for them also returned nothing, and none of the preset workflows read earlier list them either. The ids must come from another source, such as the Cinema Studio UI or a preset workflow. Do not invent ids; leave them null and direct through the prompt instead.

---

## 1. cinematic_studio_video_4_0 — Cinema Studio 4.0 (Higgsfield)
"Cinema-grade video generation with automatic prompt direction and camera, lighting, pacing, genre, era, and color controls."

| Param | Values / range | Default |
|---|---|---|
| mode | t2v, omni_reference, video_edit, video_extension | t2v |
| duration | 4–30 s, whole number | 5 |
| resolution | 480p, 720p, 1080p | 720p |
| generate_audio | bool | **true** |
| bitrate_mode | standard, high | standard |
| extension_mode | backward, forward (required for video_extension only, otherwise forbidden) | null |
| era_id | creative-control id (film era) | null |
| camera_model_id | creative-control id (camera body) | null |
| camera_lens_id | creative-control id (lens) | null |
| camera_aperture_id | creative-control id (aperture) | null |
| pacing_id | creative-control id (montage pacing) | null |
| genre_id | creative-control id (film genre) | null |
| light | preset (Cinema Studio scheme), user (saved lighting preset), custom (placed rig) | null |
| light_id | control id with light=preset; saved preset id with light=user; "custom" for a rig | null |
| light_custom | ordered array, first = key light: `{direction (required), color, brightness:int, diffuse:int}` | null |
| color_palette | `{type: preset or user, id}` | null |

- **light_custom directions (26):** top, bottom, left, right, front, back, top-left, top-right, bottom-left, bottom-right, front-top, front-bottom, front-left, front-right, back-top, back-bottom, back-left, back-right, front-top-left, front-top-right, front-bottom-left, front-bottom-right, back-top-left, back-top-right, back-bottom-left, back-bottom-right.
- **Media:** start_image and end_image (omni_reference only); image_references (max 30 including start and end images); video_references (max 10); audio_references (max 10).
- **Modes:** video_edit is billed by the reference video's duration and ignores duration and aspect ratio. video_extension ignores aspect ratio.
- **Aspect ratios:** auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16.
- **Tags:** cinematic, director, reference, audio/video reference, video-edit, video-extension.
- **Unlim:** not supported.
- **Differences from Seedance 2.5:** essentially the same mode, media and duration contract, plus the Cinema Studio look controls and automatic prompt direction. No 4K and no draft mode.

## 2. seedance_2_5 / `auto` — Seedance 2.5 (Bytedance), the default video model
`get auto type=video` resolves to Seedance 2.5. In `list`, `seedance_2_5` carries the purpose "Only when the user asks for Seedance 2.5"; otherwise pass `auto`.

| Param | Values / range | Default |
|---|---|---|
| mode | t2v, omni_reference, video_edit, video_extension | t2v |
| duration | 4–30 s, whole number | 5 |
| resolution | 480p, 720p, 1080p, **4k** | 720p |
| generate_audio | bool | **true** (set false for silent plates) |
| bitrate_mode | standard, high | standard |
| extension_mode | backward, forward (video_extension only) | null |
| draft | bool: a 480p draft that can be finalized within 7 days; automatically on at 480p unless draft_job_id is set | false |
| draft_job_id | finalizes a completed draft at 4K if 4K is selected, otherwise 1080p (also when resolution is 480p). Renders and bills the draft's full duration; duration is ignored | null |

- **Media:** the same roles as CS 4.0 (start_image and end_image in omni_reference only; image_references max 30 in total; video_references max 10; audio_references max 10).
- **Image roles:** put every image in `image_references` by default (role "image" maps there). Use start_image or end_image only when the shot must open or close on that exact picture, for example an approved keyframe or a continuation.
- **Aspect ratios:** auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16.
- **Unlim:** `supports_unlim:true`, but not available to this account now.
- **Field notes** from the Katana and UGC digests: 16/7/3 cr/s at 1080p/720p/480p (live quote 2026-12-13, 10 s 16:9; 4k 28); output is 24 fps; draft plus finalize costs about 1.19× a direct render; never send audio refs for plates; use `bitrate_mode:"high"`.

## 3. kling4_0 — Kling 4.0 (Kling)
"Generate video from text, ordered keyframes, references, or edit an input video."

| Param | Values / range | Default |
|---|---|---|
| mode | text-to-video, image-to-video, reference-to-video, video-edit | text-to-video |
| resolution | 720p, 1080p, 4k | 1080p |
| dynamic_range | sdr, **hdr** (HDR needs 1080p or 4K) | sdr |
| duration | 3–30 s, whole number | 10 |
| kling_element_ids | up to 7 ready Kling element IDs or reference UUIDs | — |

- **Media:**
  - start_image and end_image, both counted in the 10-image limit.
  - image_references (max 10): ordered middle frames in image-to-video (multi-keyframe), reference images in other modes.
  - video_references (max 5): in video-edit, the base video goes first, then the reference videos.
- **Aspect ratios:** 21:9, 16:9, 9:16, 1:1, auto.
- **No native audio parameter.**
- **Unlim:** not supported.
- **Uses:**
  - It is the engine behind Enhance Video (a 1:1 re-render with a timed brief).
  - It is the only model listed here with HDR and ordered multi-keyframe image-to-video.

## 4. veo3_1 — Google Veo 3.1 (Google)
"Ultra-realistic, top-tier cinematic quality."

| Param | Values | Default |
|---|---|---|
| duration | 4, 6, 8 s | 8 |
| quality | basic, high, ultra | basic |
| variant | veo-3-1-preview (best quality), veo-3-1-fast (faster) | veo-3-1-fast |

- **Media:** start_image only (image-to-video); omit it for text-to-video. No references, no end frame.
- **Aspect ratios:** 16:9 and 9:16 only.
- **Tags:** ultra-realistic, cinematic, quality, audio (native audio is implied by the tag; there is no toggle).
- **Unlim:** not supported.
- **Best for:** short hero shots of 8 s or less with built-in sound. Pick variant `veo-3-1-preview` plus quality high or ultra for final shots.

## 5. cinematic_studio_video_3_5 — Cinematic Studio Video 3.5
No provider or description string was returned.

| Param | Values / range | Default |
|---|---|---|
| resolution | 480p, 720p, 1080p | 720p |
| duration | ≥4 s, whole number (no max stated) | 15 |
| genre | auto, action, horror, comedy, noir, drama, epic | auto |
| generate_audio | bool | **false** |
| enhance_prompt | bool (automatic prompt rewrite) | false |
| prompt_language | en, zh | **zh**: set "en" for English prompts |
| multi_shots | bool, splits the video into shots driven by multi_prompt | false |
| multi_shot_mode | auto (model plans the shots), custom (uses multi_prompt) | custom |
| multi_prompt | up to 6 × `{prompt (required), duration:int}` | — |
| camera_style | classic_static, silent_machine, one_take, epic_scale, intimate_observer, impossible_camera, documentary_snap, raw_chaos, dreamy_flow | null |
| light_scheme | soft_cross, contre_jour, overhead_fall, window, practicals, silhouette | null |
| color_grading | naturalistic_clean, bleached_warm, hyper_neon, teal_orange_epic, sodium_decay, cold_steel, bleach_bypass, classic_bw | null |
| style_prompt | free-form visual style, ≤2000 chars | null |

- **Media:** start_image, end_image, image_references, video_references and audio_references, at most **15 media in total** across all roles.
- **Aspect ratios:** auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16.
- **Unlim:** not supported.
- **Gotcha:** prompt_language defaults to zh, so always send `prompt_language:"en"` with English prompts.
- **Strength:** this is the only model here with explicit enumerated look controls (camera_style, light_scheme, color_grading) plus a per-shot multi_prompt of up to 6 shots.

---

## Related models seen in the same search (for routing)
- **cinematic_studio_3_0** (Cinema Studio Video 3.0): 4–15 s; 480p–4k; genre auto/action/horror/comedy/noir/drama/epic; generate_audio defaults to false; image, start_image and end_image.
- **cinematic_studio_video_v2:**
  - Duration 3–12 s.
  - genre: auto, action, horror, comedy, western, suspense, intimate, spectacle.
  - mode: pro or std; sound: on or off.
  - speedramp: auto, custom, linear, slowmo, speedup, impact.
  - multi_shots supported; cfg_scale 0–1 (default 0.5).
- **cinematic_studio_video** (v1): 5 or 10 s; slow_motion; sound.
- **grok_video_v15:** 2–15 s, 480p–1080p; start_image, ≤7 image_references, 1 audio reference (needs an image ref).
- **hf_mult_motion_control** (Genjutsu): motion transfer, 1–49 image refs plus exactly 1 video ref, 480p–1080p.
  - `hf_mult_motion_control_flash` (Genjutsu Lite): ≤10 images, output capped at 15 s.
- **videoshop_camera_move** (Editing Room Camera Move): re-films a 0.5–30 s clip.
  - mode `move` takes a move_id preset slug; mode `angles` takes an angle object `{azimuth, elevation, shot ws/ms/cu/auto, preset, text, zoom}` or text.
  - render `reference` (a new generation) or `edit` (closer to the clip, priced as an edit).
  - 480p–1080p.
  - Useful for adding the camera energy that Seedance plates lose.


=== FILE: higgsfield-prompt-engineer/references/official-higgsfield-skills/higgsfield-generate/references/media-inputs.md ===
# Media Inputs

How to pass reference images, videos, audio, and videos for analysis. Mirrored from MCP server media-handling logic.

## Path or UUID — both work

Each media flag accepts either a local file path or a UUID. The CLI auto-uploads paths before submission and auto-detects whether a UUID is an upload id (from `higgsfield upload create`) or a previous job id.

```bash
# Local path — CLI uploads automatically
higgsfield generate create nano_banana_flash --prompt "stylize in watercolor" --image ./photo.png --wait

# Upload id (from higgsfield upload create)
higgsfield generate create nano_banana_flash --prompt "..." --image <upload_id> --wait

# Job id from a previous generation
higgsfield generate create seedance_2_5 --prompt "anim" --mode omni_reference --start-image <previous_job_id> --wait

# Video analysis — CLI uploads the file, Virality Predictor returns a text score/report plus an Open report link.
# The output is text, but the task is still video analysis.
higgsfield generate create brain_activity --video ./ad.mp4 --wait
```

Type auto-detected from extension:

- Image: `png`, `jpg`/`jpeg`, `webp`, `gif`
- Video: `mp4`, `mov`, `webm`
- Audio: `mp3`, `wav`, `m4a`, `ogg`

## Roles by model family

Each model declares a closed set of accepted roles or `*_references` params. Pass the right flag; the CLI rejects unknown media locally before submission.

| Model | Accepted roles | Notes |
|---|---|---|
| Most image models (`nano_banana_flash`, `flux_2`, `seedream_v4_5`, `gpt_image_2`, …) | `image` | 1+ references, often up to 8. |
| `nano_banana_2_lite` | `image_references` | Up to 14 image references. Use repeated `--image-references` or short alias `--image`; `aspect_ratio=auto` requires at least one reference. |
| `gemini_omni_flash_1_1` | `start_image`, `end_image`, `image_references`, `video_references` | Choose a mode first. `reference-to-video` uses `--image-references` / `--video-references`; `image-to-video` uses `--start-image` and optional `--end-image`; `edit` uses one `--video-references`. Do not mix frame slots with reference slots. Check the live schema for limits. |
| `gpt_image_2_5` | `image_references` | Use repeated `--image-references` or the short alias `--image`. |
| `gpt_image_2_6`, `gpt_image_2_6_flare` | `image_references` | Up to 16 references via repeated `--image-references` or `--image`, including GIF output. SVG output accepts no references. |
| `seedance_2_5` | `start_image`, `end_image`, `image_references`, `video_references`, `audio_references` | Use `--mode omni_reference` for reference generation. `t2v` accepts no media. |
| `seedance_2_0` | `image`, `start_image`, `end_image`, `video`, `audio` | Audio is via `medias` (role `audio`), NOT via `--generate-audio`. |
| `brain_activity` | `video` | Virality Predictor analyzes one uploaded clip and returns a text score report plus an Open report link; no prompt required. Treat "analyze this video" / "score this ad" as this video-analysis flow even though the output is text. Raw `.glb` and `.bin` artifacts stay in JSON/debug output, not normal chat output. |
| `grok_video_v15` | `start_image` | Required single start frame. CLI also accepts `--image` and maps it to `start_image`. |
| `kling3_0` | `start_image`, `end_image` | Image-to-video with optional last-frame transition. |
| `kling3_0_turbo` | `start_image` | Fast text-to-video or single start-frame animation. Max 1 reference; CLI also accepts `--image` and maps it to `start_image`. |
| `kling2_6` | `start_image` | Single frame anchor. |
| `veo3_1` | `start_image` | Max 1 reference. |
| `marketing_studio_video` | `image`, `start_image`, `end_image` | Plus `avatars`, `product_ids`, `assets` as separate fields. |
| `multi_image_to_3d` | `image` | 1–4 object/product reference images. Returns a 3D asset rather than an image/video. |
| `seed_audio` | `audio_references` or `image_references` | Default text-to-audio model. Requires `--prompt`; optional references use repeated `--audio-references`/`--image-references` (short aliases: `--audio`/`--image`). Audio and image references are mutually exclusive. |
| `mirelo_text_to_audio` | (none) | Text-to-audio / SFX generation. Pass `--prompt` and `--duration`; do not pass media inputs. |
| `sonilo_music` | (none) | Text-to-music generation. Pass `--prompt` and `--duration`; do not pass media inputs. |
| `z_image`, `recraft_v4_1`, `soul_cast`, `soul_location` | (none) | Prompt-only. Reject media inputs. |

For a single-start-frame model such as `grok_video_v15`, `--image` can be shorthand for `--start-image`. For models with several media slots, use explicit role flags. When in doubt:

```bash
higgsfield model get <model_id>   # shows the accepted media roles for this model
```

## Multiple images

Most image models accept multiple references — repeat the `--image` flag:

```bash
higgsfield generate create nano_banana_flash --prompt "..." \
  --image ./a.png --image ./b.png --image <upload_id> \
  --wait
```

Single-reference video models (`grok_video_v15`, `veo3_1`, `kling3_0_turbo`, `kling2_6`) reject extra images — the CLI errors locally before submission with `Model accepts only one image reference`.

3D asset generation with `multi_image_to_3d` accepts 1–4 images. Repeat `--image` for front/side/back/detail views:

```bash
higgsfield generate create multi_image_to_3d \
  --image ./front.png --image ./side.png --image ./back.png \
  --should_texture true \
  --wait
```

## Audio reference (Seedance)

`seedance_2_5` accepts `--audio-references` (or `--audio`) in `omni_reference` mode. Its `--generate_audio` flag separately controls output audio.

For `seedance_2_0`, audio references work differently. Pass via `medias` with role `audio`:

```bash
higgsfield generate create seedance_2_0 \
  --prompt "person speaking" \
  --start-image ./headshot.png \
  --audio ./voice.mp3 \
  --duration 8 \
  --wait
```

**Do NOT pass `--generate-audio` to `seedance_2_0`** — the model schema doesn't declare it. Use the audio media role instead.

Seed Audio is the default text-to-audio model. It can run prompt-only, or use optional audio/image references:

```bash
higgsfield generate create seed_audio \
  --prompt "glass breaking in a large hall" \
  --wait

higgsfield generate create seed_audio \
  --prompt "same voice, calmer delivery" \
  --audio-references ./voice.wav \
  --wait
```

Sonilo and Mirelo are specialist/legacy alternatives. Use them only when the user names them or Seed Audio is not appropriate:

```bash
higgsfield generate create sonilo_music \
  --prompt "cinematic synthwave track" \
  --duration 12 \
  --wait

higgsfield generate create mirelo_text_to_audio \
  --prompt "glass breaking in a large hall" \
  --duration 4 \
  --wait
```

## Schema mismatches

The CLI returns specific error messages for known shape mismatches:

- `Model accepts only --image (no roles)` — the model uses the legacy `input_images` shape, not `medias` with roles. Drop role-prefixed flags and use plain `--image`.
- `Model does not accept media inputs` — the model is prompt-only or non-media (`z_image`, `recraft_v4_1`, `mirelo_text_to_audio`, `sonilo_music`, `soul_location`, `soul_cast`, `wan2_6` for some configs). Drop all media flags.
- `Unknown media role "<role>"` — the role isn't in this model's media schema. Run `higgsfield model get <model>` and check accepted media roles or `*_references` params.
- `Missing required params: medias` for `brain_activity` — pass exactly one clip with `--video <path-or-id>`.

## Seeing what a model accepts

```bash
higgsfield model get <model_id> --json | jq '{aspect_ratios, durations, parameters, medias}'
```

Returns the full schema: aspect ratios (closed enum or open), durations (closed list or `min/max` range), parameters (with descriptions and defaults), and media roles per slot.


=== FILE: higgsfield-prompt-engineer/references/official-higgsfield-skills/higgsfield-generate/references/model-catalog.md ===
# Model Catalog

The full lineup of generation models available through Higgsfield. Each entry has its own sweet spot — pick the one that matches your brief. For the actual `--model` ID to pass to `higgsfield generate create`, run `higgsfield model list --json` and look up by display name.

Preferred defaults for examples and quick-start guidance in this repo:
- **Images/design/text:** `gpt_image_2_6` (general/high-fidelity) and `nano_banana_flash` (Nano Banana 2, character/cartoon). The id `nano_banana_2` resolves to Nano Banana Pro.
- **Video:** `seedance_2_5` (SOTA all-purpose video).
- **Character/stylized image work:** `text2image_soul_v2`.
- **Ads/UGC/product demos:** `marketing_studio_video` or `marketing_studio_image`.
- **Audio:** `seed_audio` (general text-to-audio, voice-style, SFX, ambience, and music-like audio).
- **Video analysis:** Virality Predictor (`brain_activity`) for attention, hook, retention, and virality scoring. It may appear under text/analysis because the output is a report, but the input and intent are video analysis.

---

## Image models

| Model | Provider | What it's for |
|---|---|---|
| Nano Banana 2 (`nano_banana_flash`) | Google | **Fast everyday default for character work.** Edits, general generation, character / cartoon / animated-style outputs. The reach-for-this model when the brief calls for character or cartoon-style image generation. |
| Nano Banana 2 Lite | Google | **Lightweight Nano Banana 2.** Fast reference-driven image generation and edits when the brief is simple or cost/speed matters more than Pro-level fidelity. Supports up to 14 image references. |
| Nano Banana Pro (`nano_banana_pro`; alias `nano_banana_2`) | Google | **Top-tier Nano Banana.** Same canvas as Nano Banana 2 with extra fidelity and accuracy on harder briefs. Use when the user names it. |
| Nano Banana | Google | Reliable, budget-friendly entry in the Nano Banana family — picks up the same realistic look at a lighter price point. |
| Higgsfield Soul 2.0 | Higgsfield | **Aesthetic UGC, fashion editorial, character generation.** When the brief leans editorial, lifestyle, or "looks like a magazine cover". Soul-aware (accepts a Soul Character reference). Curated styles: `higgsfield preset list soul-v2`, then `--style_id <id>` (not with an image reference). |
| Soul Cinema (`soul_cinematic`) | Higgsfield | **Cinematic stills, film-grade lighting.** The pick when the user asks for "cinematic" or wants concept-art mood. |
| Soul Cinema Studio (`soul_cinema_studio`) | Higgsfield | Cinematic Soul stills with optional `style_id` presets and `enhance_prompt`. A separate model from `soul_cinematic`, with different params. |
| Soul Cast | Higgsfield | **Distinctive, characterful personas.** Use only when the user names it. Text-only (no reference image), `16:9` only. |
| Soul Location | Higgsfield | **Best-in-class environments and locations.** Unmatched for pure scene and place generation without a person in frame. |
| Seedream 5.0 Pro (`seedream_v5_pro`) | Bytedance | **Faces, character sheets, and complex scene edits with faces.** Up to 10 image references, resolution `1k`/`1.5k`/`2k`. |
| Seedream 4.5 | Bytedance | Earlier face-anchored scene-edit model. Use when the user names it. |
| Seedream 5.0 Lite | Bytedance | Same Seedream lineage as 4.5 with faster turnaround for visual-reasoning and instruction-based edits. |
| Z Image | Tongyi-MAI | **Fastest in the catalog.** Built for speed, drafts, and LoRA-driven stylization. The pick when the brief is "fast and cheap, let me iterate". |
| Flux 2.0 | Black Forest Labs | Precise prompt adherence with multiple variants (pro, flex, max). A strong creative alternative when the user wants a different look from the Banana family. |
| Flux Kontext Max | Black Forest Labs | **Context-aware editing and style transfer.** Strong for anime, stylized looks, typography remix — when defaults feel too generic. |
| Kling O1 Image | Kling | Versatile photorealistic image generation with broad aspect-ratio support. |
| GPT Image 1.5 | OpenAI | Earlier-generation OpenAI image model with editing and text-rendering capabilities. |
| GPT Image 2 | OpenAI | High-fidelity image generation and editing. Used by `higgsfield-product-photoshoot` under the hood. |
| GPT Image 2.6 Sunburst (`gpt_image_2_6`) | OpenAI | **Default high-fidelity image generation.** General images, reference-guided editing, design, typography, native animated GIF and SVG output. Raster formats: PNG/JPEG/WebP. SVG takes no references. |
| GPT Image 2.6 Flare (`gpt_image_2_6_flare`) | OpenAI | Separately selectable Flare model with the same format controls. Use when explicitly requested; do not send a `variant` parameter. |
| GPT Image 2.5 (`gpt_image_2_5`) | OpenAI | Earlier image generation and editing model with Flare/Sunburst variants. Use when the user names it; check its live controls separately. |
| Grok Imagine | xAI | Expressive, high-contrast, bold creative outputs. Worth trying for anime and stylized looks. |
| Recraft V4.1 | Recraft | **Clean graphic and vector-style design assets.** Logos, icons, flat illustrations, brand marks, and controlled-palette visuals. Use `model_type=vector` for vector-like output and `standard` for raster-style graphics. |
| Cinema Studio Image 2.5 | Higgsfield | Cinematic still frames up to 4K, dramatic film look. |
| Marketing Studio Image | Higgsfield | **Branded image ads.** Retrieval-augmented over the user's avatars and products — runs inside the Marketing Studio flow. |
| Auto | Higgsfield | **Smart routing layer.** Picks the best image model from the prompt automatically. Use when the user's intent is open and you don't want to commit to a specific model. |

## Video models

| Model | Provider | What it's for |
|---|---|---|
| Gemini Omni Flash | Google | **Fast multimodal reference-to-video.** Use for prompt-guided video generation from image references and optionally one video reference, especially when the brief benefits from Google's Gemini/Veo-style understanding without making it the default over Seedance 2.5. |
| Seedance 2.0 | Bytedance | Video generation up to 4K. Use when native 4K output is required. Native audio on by default (`generate_audio`); modes `std`/`fast` (`fast` is 480p/720p only). |
| Seedance 2.5 | Bytedance | **SOTA all-purpose video; the default for serious motion, cinematic and production briefs.** Supports 4–30s output up to 1080p, reference-driven generation, editing and extension. Modes `t2v` / `omni_reference` / `video_edit` / `video_extension`. |
| Kling 3.0 | Kling | **Lower-cost option** for single-plane scenes that don't need heavy motion. Multi-shot, audio sync, motion transfer. |
| Kling 3.0 Turbo | Kling | **Fast Kling option for simple motion.** Text-to-video and single start-frame animation when the user explicitly wants speed, lower cost, or a quick Kling 3.0 variant. |
| Seedance 1.5 Pro | Bytedance | A budget-friendly Seedance for clean single-take shots. |
| Marketing Studio | Higgsfield | **All advertising and commercial video** — UGC, unboxing, TV spot, product showcase. The default whenever the brief is "make an ad". See `marketing-modes.md`. |
| Cinema Studio 4.0 (`cinematic_studio_video_4_0`) | Higgsfield | **Cinema-grade execution** when the user asks for Cinema Studio. Modes `t2v` / `omni_reference` / `video_edit` / `video_extension`, up to 1080p, camera/lens/light/genre controls. |
| Cinema Studio 3.0 (`cinematic_studio_3_0`) | Higgsfield | Previous Cinema Studio release, up to 4K. Use when the user names it or needs 4K. |
| Veo 3.1 Lite | Google | **Fast and cost-effective Veo.** Built for batch and volume work. |
| Google Veo 3.1 | Google | Ultra-realistic, top-tier cinematic quality. Quality tiers basic/high/ultra. Format set is constrained — verify accepted aspect ratio and duration before submitting. |
| Gemini Omni Flash 1.1 (`gemini_omni_flash_1_1`) | Google | Reference-driven video with native audio. Use `reference-to-video` mode and explicit reference flags; inspect the live schema for other modes. |
| Minimax Hailuo | Hailuo | **Cheap with strong physics.** Solid budget pick when natural-physics motion matters; no audio in current variants. |
| Wan 2.7 | Wan | Synchronized audio with character-consistent video. The newer Wan release. |
| Wan 2.6 | Wan | Open-weight, stylized, experimental creative. Cheap option when the brief is intentionally artistic. |
| Kling 2.6 | Kling | Cinematic motion with advanced physics — earlier Kling release alongside 3.0. |
| Grok Video 1.5 | xAI | **Bold image-to-video from a required reference frame.** Use when the user wants stylized, anime-like, high-contrast, or experimental motion from one starting image. Requires one `--start-image` or `--image`; duration 2–15s; resolution `480p`, `720p`, or `1080p` (`1080p` not with reference media). |
| Grok Imagine (video) | xAI | Text and image-to-video with audio support. Worth trying for stylized creative briefs. |
| Cinema Studio Video | Higgsfield | Cinematic compositions with dramatic mood. Use Cinema Studio 4.0 as the modern default. |
| Cinema Studio Video v2 | Higgsfield | Refined cinematic camera and color with genre control. Use Cinema Studio 4.0 as the modern default. |

Also available but not profiled here — use them when the user names them, and check params with `higgsfield model get <id>` first:

- **Image:** `grok_image_2_0`, `seedream_5_0_flash`, `openai_hazel`.
- **Video:** `minimax_h3`, `minimax_h3_max`, `wan3_0`, `wan3_0_prime`, `seedance_2_0_mini`, `flux_3_video`, `flux_3_video_edit`, `kling_video_edit`, `happy_horse_video`.
- **Audio (TTS):** `inworld_text_to_speech`, `qwen_audio_tts`, `text2speech_v2`.

---

## 3D models

| Model | Provider | What it's for |
|---|---|---|
| Multi-Image to 3D | Meshy | **Create an actual 3D asset from object/product reference images.** Takes 1–4 images and returns a 3D mesh/GLB-style asset. Use repeated `--image`; add `--should_texture true` when texture matters. |

---

## Audio models

| Model | Provider | What it's for |
|---|---|---|
| Seed Audio 1.0 | Bytedance | **Default audio generation.** Use for text-to-audio, sound effects, ambience, foley, impacts, environmental audio, voice-style generations, and music-like audio. Requires `--prompt`; optional references use `--audio-references`/`--image-references`. |
| Sonilo Music | Sonilo | **Generate music from text.** Use for backing tracks, instrumental beds, jingles, and musical moods. Requires `--prompt` and `--duration`; returns audio and does not take media inputs. |
| Mirelo Text to Audio | Mirelo | **Generate non-speech audio from text.** Use for sound effects, ambience, foley, impacts, transitions, and environmental sounds. Requires `--prompt` and `--duration`; returns audio and does not take media inputs. |

---

## Text / analysis models

| Model | Provider | What it's for |
|---|---|---|
| Virality Predictor (`brain_activity`) | Higgsfield | **Objective attention proxy for video creative testing.** Scores how effectively a clip captures and sustains attention, useful for hook validation, virality potential, ad review, and product/content focus. Takes a video input and returns a text report with overall score, peak second, sustain, and an Open report link. Raw `.glb` / `.bin` render artifacts stay in JSON/debug output. |

---

## Picking flow

Match by intent and requested deliverable. Explicit model choices and specialized workflow pins take priority. Otherwise, a standalone animated GIF or SVG uses `gpt_image_2_6` before the subject/style rules below. Set the output format before submitting; do not start a video or conversion pipeline for a native GIF. When the user names a model, keep it for follow-ups and verify its requested format support. Only the models listed under **Auto-pick** are chosen without being asked; every other model is used only when named or when the user explicitly asks for what it offers.

### Image — auto-pick

1. **Brand product visual (Pinterest pin, lifestyle, hero banner, ad pack, virtual try-on, restyle)** → use `higgsfield-product-photoshoot` instead. NOT this skill.
2. **Branded ad image with presenter avatar + product (Marketing Studio shape with RAG over user assets)** → Marketing Studio Image.
3. **Soul Character (reference id from `higgsfield-soul-id`)** → Soul 2.0 for stills; Soul Cinema (`soul_cinematic`) for cinematic vibe.
4. **New original person — UGC creator, influencer, editorial, fashion** → Soul 2.0.
5. **Cinematic still frame** → Soul Cinema (`soul_cinematic`).
6. **Character sheet, one-shot face from reference photos, or face edit on a real photo** → Seedream 5.0 Pro (`seedream_v5_pro`).
7. **Locations / environments / no-people scenes** → Soul Location.
8. **Logo, icon, vector-like illustration, brand mark, controlled-palette graphic** → Recraft V4.1. Use `--model_type vector` for vector-style output.
9. **Cartoon or illustrated characters, heavily textured photos** → Nano Banana 2 (`nano_banana_flash`).
10. **Default for everything else** → GPT Image 2.6. General generation, editing, design, UI, banners, product concepts, anything with on-image text.

### Image — only when asked

- **Cheaper or faster:** Nano Banana 2 Lite (`nano_banana_2_lite`) for quick reference edits; Z Image for fast drafts.
- **Named by the user:** GPT Image 2.6 Flare, GPT Image 2.5, Nano Banana Pro, Soul Cast, Soul Cinema Studio, Seedream 5.0 Lite, Seedream 4.5, Flux 2, Flux Kontext Max, Kling O1 Image, Grok Image, GPT Image 2, Cinema Studio Image 2.5, Auto, and the unprofiled models listed above.

### GPT Image 2.6 formats

Inspect `higgsfield model get gpt_image_2_6 --json` (or `gpt_image_2_6_flare`) for the current controls. Both models accept `--output_format png|jpeg|webp|gif|svg`; omitting it produces PNG. Select the requested format before the first job. An animation description in `--prompt` alone still produces a PNG.

- **Animated GIF:** `--output_format gif`. Optional `--size`, `--frame_count`, and `--frame_duration_ms` control the animation; defaults are `288x288`, 9 frames and 200 ms per frame. Preserve requested values and validate limits against the live schema. References are allowed.
- **SVG:** `--output_format svg`, with no `--image` or `--image-references`. For editing/vectorizing an existing reference, report this restriction and resolve a compatible workflow instead of silently discarding the reference. Deliver the returned SVG URL unchanged; a raster preview is not the SVG file.
- **Flare:** select `gpt_image_2_6_flare` as the model ID, not `--variant flare` on Sunburst or GPT Image 2.5.

```bash
higgsfield generate create gpt_image_2_6 --prompt "A cute cat blinking in a seamless loop" --output_format gif --size 288x288 --frame_count 9 --frame_duration_ms 200 --wait
higgsfield generate create gpt_image_2_6 --prompt "A simple clean vector cat icon" --output_format svg --wait
higgsfield generate create gpt_image_2_6_flare --prompt "A simple clean vector coffee cup icon" --output_format svg --wait
```

Keep explicit MP4/video requests on the video route. Requests to write a GIF/SVG prompt only return text without starting generation. After a successful submission, wait for that job and use its actual result URL; do not create extra variants merely to repair a reply.

### Video — auto-pick

1. **All advertising / commercial video (UGC, unboxing, TV spot, product showcase, branded ad)** → Marketing Studio. See `marketing-modes.md`.
2. **Everything else** → Seedance 2.5 — multi-shot, consistent identity, motion-heavy, image-to-video (`--mode omni_reference --start-image`), editing, extension, 4–30s. Do not downgrade because another model's schema looks simpler.
3. **The user asks for 4K** → Seedance 2.0 (Seedance 2.5 tops out at 1080p). Say why you switched.

### Video — only when asked

- **Cheaper or faster:** Kling 3.0 Turbo, Veo 3.1 Lite, or Seedance 1.5 Pro.
- **Named by the user:** Cinema Studio 4.0, Cinema Studio 3.0, Kling 3.0, Kling 2.6, Veo 3.1, Veo 3, Minimax Hailuo, Wan 2.7, Wan 2.6, Gemini Omni Flash, Grok Video 1.5, Grok Imagine (video), the earlier Cinema Studio Video variants, and the unprofiled models listed above.

### Video analysis — pick this default

1. **Evaluate a finished clip's hook, virality potential, attention, retention, or distraction risk** → Virality Predictor (`brain_activity`). It takes `--video`, needs no prompt, and returns a text score/report plus an Open report link rather than generated media.

### 3D — pick this default

1. **Create an actual 3D mesh/model/GLB from one or more object/product reference images** → Multi-Image to 3D (`multi_image_to_3d`). Pass 1–4 repeated `--image` flags. Use `--should_texture true` for textured assets; use rigging/animation flags only when the user explicitly wants a rigged or animated asset.
2. **Create a picture that merely looks like a 3D render** → use an image model instead, usually GPT Image 2.6 or Nano Banana 2 (`nano_banana_flash`) depending on the brief.

### Audio — pick this default

1. **Default audio generation (text-to-audio, voice-style, SFX, ambience, foley, impacts, environmental audio, or music-like audio)** → Seed Audio 1.0 (`seed_audio`). Requires `--prompt`; use optional `--audio-references`/`--image-references` only when references are provided.
2. **Create music, backing tracks, jingles, or instrumental beds with the specialist legacy music model** → Sonilo Music (`sonilo_music`) only when the user names Sonilo or Seed Audio is not appropriate. Requires `--prompt` and `--duration`.
3. **Create SFX with the specialist legacy SFX model** → Mirelo Text to Audio (`mirelo_text_to_audio`) only when the user names Mirelo or Seed Audio is not appropriate. Requires `--prompt` and `--duration`.
4. **Add soundtrack/audio to a generated video ad** → use Marketing Studio Video with `--generate_audio true`, not Seed Audio/Sonilo/Mirelo.

### Things to keep in mind

- **Don't invent model names.** Run `higgsfield model list` if you're unsure — submitting an unknown model returns `unknown model "..."`.
- **Don't downgrade for schema convenience.** If Seedance 2.5 fits the intent, validate or submit it first; do not choose Seedance 1.5 only because it lists a requested duration more explicitly.
- **Do not misroute video analysis because the output is text.** A request like "analyze this video" or "score this ad" maps to Virality Predictor (`brain_activity`) when the user provides or references a finished video.
- **Do not misroute 3D style into 3D asset generation.** `multi_image_to_3d` is for actual mesh/GLB-style assets from reference images. A prompt like "make a 3D render" is usually image generation.
- **Do not treat audio generation as an audio media input.** `seed_audio`, `mirelo_text_to_audio`, and `sonilo_music` create audio from text. `--audio` is for reference audio on video models like Seedance 2.0 or an alias for `audio_references` on Seed Audio.
- **Audio on Seedance 2.0**: reference audio comes through the media inputs with role `audio`. Native audio generation is a separate `generate_audio` flag, on by default.
- **Prompt-only models reject reference media.** Z Image, Recraft V4.1, Soul Cast, Soul Location, and some Wan configs are prompt-only; pass no media flags to them. Virality Predictor is different: it returns text but requires a video input.
- **Route branded product visuals through `higgsfield-product-photoshoot`** — its prompt enhancer adds 10 mode-specific templates on top of GPT Image 2. Direct GPT Image 2.6 generation here is the right call for everything that isn't a product photoshoot.
- **Cinema Studio ids** (`cinematic_studio_video_4_0`, `cinematic_studio_3_0`) do not appear in `higgsfield model list`; check them with `higgsfield model get <id>`. Prefer 4.0 when the user asks for Cinema Studio without a version.
- **When the user names a specific model, use it.** The auto-picks cover the common intents — the rest of the catalog exists for users who know what they want.

---

## Media role conventions

Each model accepts a fixed set of media roles or `*_references` params. When unsure, run `higgsfield model get <model>` and inspect the schema.

| Model | Accepted media roles |
|---|---|
| Gemini Omni Flash | `image_references` (0–7) and `video_references` (0–1); with a video reference, max 5 image references |
| Nano Banana 2 Lite | `image_references` (0–14); `aspect_ratio=auto` requires at least one image reference |
| Seedance 2.0 | `image`, `start_image`, `end_image`, `video`, `audio` |
| Seedance 2.5 | `start_image`, `end_image`, `image_references`, `video_references`, `audio_references`; use `omni_reference` for reference generation |
| Kling 3.0 | `start_image`, `end_image` |
| Cinema Studio 4.0 | `start_image`, `end_image` (`omni_reference` only), `image_references`, `video_references`, `audio_references`; up to 30 images |
| Kling 3.0 Turbo | `start_image` (max 1; CLI also accepts `--image`) |
| Kling 2.6 | `start_image` |
| Grok Video 1.5 | `start_image` (max 1) or `image_references`, not both; `audio_references` need an image reference |
| Veo 3.1 | `start_image` (max 1) |
| Veo 3 | `image` (max 1) |
| Marketing Studio (video) | `image`, `start_image`, `end_image` |
| Virality Predictor (`brain_activity`) | `video` |
| Multi-Image to 3D | `image` (1–4) |
| Seed Audio 1.0 | `audio_references` or `image_references` (optional; mutually exclusive) |
| Mirelo Text to Audio | (no media — pass `--prompt`) |
| Sonilo Music | (no media — pass `--prompt` and `--duration`) |
| Most image models | `image` (1+) |
| Z Image, Recraft V4.1, Soul Cast, Soul Location | (no media — prompt-only) |

For simple image-to-video, the `start_image` role is what you want. For pure video models that only declare `image`, the `image` flag is auto-remapped to `start_image` by the CLI.

## Aspect ratios and durations

These are model-specific. The CLI clamps unsupported values to the nearest allowed one (with a `Note: adjustments applied` warning) when the model declares a closed set. When in doubt:

```bash
higgsfield model get <model>
```

Common patterns:

- **Seedance 2.5**: duration 4–30s; resolution `480p`, `720p`, or `1080p`. Use `t2v` for prompt-only generation and `omni_reference` for reference inputs. Use Seedance 2.0 when native 4K is required.
- **Seedance 2.0** image: `auto`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`. Duration 4–15s. Resolution `480p`, `720p`, `1080p`, or `4k`. Optional `--bitrate_mode standard|high`, default `standard`.
- **Kling 3.0**: `16:9`, `9:16`, `1:1`. Duration 3–15s. Modes `std`/`pro`/`4k`. Sound `on`/`off`.
- **Kling 3.0 Turbo**: `16:9`, `9:16`, `1:1`. Duration 3–15s. Resolution `720p` or `1080p`. Optional single `start_image` only.
- **Soul 2.0**: `1:1`, `16:9`, `9:16`, `4:3`, `3:4`, `3:2`, `2:3`. Quality `1.5k` or `2k` maps to backend `720p`/`1080p`.
- **Soul Cinema** (`soul_cinematic`, `soul_cinema_studio`): same as Soul 2.0 plus `21:9`. Quality `1.5k` or `2k`. `style_id` is accepted only by `soul_cinema_studio`.
- **Soul Location**: `1:1`, `4:3`, `3:4`, `16:9`, `9:16`, `3:2`, `2:3`, `21:9`, `9:21`. No quality/resolution selector; dimensions are fixed by aspect ratio.
- **Veo 3.1**: `16:9` or `9:16`. Duration `4`, `6`, or `8` only. Quality `basic`/`high`/`ultra`.
- **Marketing Studio (video)**: `auto`/`21:9`/`16:9`/`4:3`/`1:1`/`3:4`/`9:16`. Resolution `480p`, `720p`, or `1080p`.
- **Cinema Studio 4.0**: `auto`/`21:9`/`16:9`/`4:3`/`1:1`/`3:4`/`9:16`. Resolution `480p`, `720p`, or `1080p`. Native audio on by default.

## When you submit an unknown value

The CLI reports two kinds of feedback:

- **Adjustments** — a non-fatal coercion. E.g. you passed `aspect_ratio=99:99` and the model accepts a closed set; the CLI picks the closest match and continues. The adjustments map is included in the response.
- **Validation error** — a fatal mismatch. E.g. an unknown declared parameter, or a media role the model doesn't accept. The CLI returns an error and does not submit.


=== FILE: higgsfield-prompt-engineer/references/official-higgsfield-skills/higgsfield-generate/references/prompt-engineering.md ===
# Prompt Engineering

## Basics

Higgsfield models reward concrete, sensory prompts.

- **Subject + setting + style**: "a red fox curled in a snowy pine forest, golden hour, cinematic"
- **Camera**: lens (35mm, 85mm), angle (low, overhead), motion (dolly in, tracking shot)
- **Lighting**: rim light, neon glow, moody backlight
- **Style/medium**: oil painting, watercolor, photograph, anime, 3D render

Keep it under ~200 tokens. Models distort with very long prompts.

## Image-to-image

When passing `--image`, the prompt should describe what changes, not redescribe the input.

Bad: "a man with brown hair in a leather jacket holding coffee, made into anime"
Good: "transform into anime style, vibrant colors, soft cel shading"

## Image-to-video

`--start-image` anchors the first frame. Prompt describes motion.

- Verbs: zooms in, dollies left, sweeping pan, slow push, fast whip
- Subject motion: "the dancer spins", "smoke rises slowly"
- Don't redescribe the static frame — model already has it.

## Negative phrasing

Most models don't expose a `negative_prompt`. Phrase positively:
- Instead of "no blur" → "tack sharp"
- Instead of "no people" → "uninhabited landscape"

## Aspect ratio guidance

- `16:9` — landscape, cinematic
- `9:16` — vertical, social
- `1:1` — square, profile / icon
- `4:3`, `3:4`, `21:9` — model-dependent, check `higgsfield model get <jst>`

## Safety

Models reject prompts with `nsfw` or `ip_detected` terminal status. Avoid:
- Real public figures
- Sexual content
- Trademarks / branded characters


=== FILE: higgsfield-prompt-engineer/references/official-higgsfield-skills/higgsfield-generate/references/troubleshooting.md ===
# Troubleshooting

## Authentication

- `Session expired.` → `higgsfield auth login`
- `Stored credentials are for ... but current environment ...` → `higgsfield auth login` for the current API URL.
- `Not authenticated.` → first `higgsfield auth login`.

## Validation

- `Missing required params: prompt` — user gave no prompt. Ask.
- `Missing required params: medias` on Virality Predictor (`brain_activity`) — pass exactly one video via `--video <path-or-id>`. Virality Predictor does not need `--prompt`.
- `Invalid values: <param>=<v> (allowed: ...)` — pick from allowed enum.
- `Unknown params: <name>` — schema doesn't accept this flag. Run `higgsfield model get <jst>` and check.

## Job lifecycle

- `Job ended with status "failed"` — server-side failure. Often prompt content / safety. Try rephrasing.
- `nsfw` / `ip_detected` — content policy. Rephrase.
- `Timeout after 10m` — model is slow today. Bump `--timeout 30m` or retry.

## Rate limits

`Higgsfield API error (HTTP 429)` — too many requests. Back off.

## CloudFlare / DataDome

If `Failed to decode response. Body: <html>...captcha-delivery...` appears, the server's anti-bot fired. Wait 30s and retry. If persistent, ping the team.

## Cost

`higgsfield generate cost <jst> ...` returns credit estimate without submitting. Useful when the user asks "how much will this cost?".

For workflows, use `higgsfield generate cost workflow <workflow_name> ...`, for example `higgsfield generate cost workflow reframe --duration 7.1 --resolution 1080p`. Do not use `higgsfield generate workflow cost ...`.


=== FILE: higgsfield-prompt-engineer/references/seedance-25/SEEDANCE-25-OS.md ===
---
name: seedance-25
description: "Create, improve, extend, edit, or troubleshoot Seedance 2.5 videos and paste-ready prompts, especially on 即梦/Dreamina. Use for text/image/video/audio/reference-to-video, first/last frame, 4–30s clips, 30–180s ultra-long video, native video extension, timestamp control, smart/advanced/video editing, BGM removal, green-screen compositing, creative transfer, viewpoint change, voice reference, multi-person consistency, white-model rendering, seamless transitions, multi-panel storyboards, or Seedance 2.0-to-2.5 prompt migration. Also use when a beginner describes a video idea without knowing modes or prompt terminology. Do not use for non-Seedance models or image-only generation."
---

# Seedance 2.5 OS

Turn an ordinary-language idea into a usable Seedance 2.5 workflow and a prompt the user can paste directly. Do the translation work for the user; teach only when asked.

## Beginner fast lane

Use this path for most requests.

1. Read the idea and infer the simplest viable mode.
2. If the idea is already clear, do not interview the user. Draft immediately.
3. If one missing choice would materially change the result, ask at most two plain-language questions and include a default.
4. Otherwise use these defaults:
   - Surface: 即梦 Web / Seedance 2.5.
   - Duration: 10 seconds for one simple beat; 30 seconds when the idea contains a short beginning, turn, and ending.
   - Frame: 9:16 for short-form/social intent; otherwise 16:9.
   - Resolution: 720p.
   - Sound: natural ambience and motivated effects; no subtitle and no BGM unless requested.
   - Direction: one clear intention; make camera, light, performance, and sound serve it.
5. Return settings, any reference-role map, and one paste-ready prompt. Do not make the user assemble fragments.

## Route the request

| User need | Load |
|---|---|
| Single clip, image-to-video, first/last frame, character prompt | [references/prompting.md](references/prompting.md) |
| Exact limits, formats, durations, resolution, language support | [references/capabilities.md](references/capabilities.md) |
| 30-second story, 30–180s ultra-long video, native extension, timestamp script | [references/long-video.md](references/long-video.md) |
| Smart/advanced/video edit, BGM removal, green screen, viewpoint, creative transfer, seamless transition | [references/editing.md](references/editing.md) |
| Several images/videos/audio clips, audio-only input, identity or role conflicts | [references/references.md](references/references.md) |
| White model, Maya/Blender preview, multi-panel storyboard | [references/white-model-storyboard.md](references/white-model-storyboard.md) |
| A generated take failed or drifted | [references/troubleshooting.md](references/troubleshooting.md) |
| The user wants a ready-made pattern | [references/prompt-recipes.md](references/prompt-recipes.md) |

Load [references/safety.md](references/safety.md) whenever a real person, voice, copyrighted character, brand, graphic harm, sexual content, or evasion-like wording appears.

## Choose the 2.5 workflow before writing

Use the smallest workflow that matches the actual job:

- **Basic generation:** text, first frame, first/last frame, or multimodal references for a new 4–30s clip.
- **Ultra-long video:** one coherent 30–180s story generated as a long-form piece.
- **Native extension:** continue accepted footage forward or backward; preserve the existing portion.
- **Smart edit:** modify an uploaded video with text instructions.
- **Advanced edit:** use annotations such as a box, arrow, line, label, or point on a locally uploaded video.
- **Video edit:** revise an already generated video while preserving the source.
- **White-model render:** transfer camera, blocking, motion, space, or render treatment from a 3D preview.

Do not force a long story into repeated short generations when ultra-long mode is available and continuity matters. Do not regenerate a correct video when only one layer needs editing.

## Replace obsolete 2.0 assumptions

Treat these as 2.5 resets:

- Do not assume one visible beat is the universal maximum. A 30s or ultra-long prompt may contain several ordered beats when each has a timestamp and readable transition.
- Do not default to chained clips for length. Prefer ultra-long mode for a complete 30–180s story; prefer native extension for continuing an accepted clip.
- Do not reuse 2.0 reference ceilings. Load the 2.5 capability sheet before quoting numbers.
- Do not assume audio-only reference is unsupported.
- Do not treat negative instructions such as “no subtitle” or “no BGM” as inherently ineffective. State them clearly, and repeat them once as a global constraint when important.
- Do not limit video reference to raw motion transfer. 2.5 can use a reference for creative rhythm, emotion, camera language, or concept, but still assign one authority per dimension.
- Do not solve a local defect by rewriting the whole prompt. Use edit mode, annotations, and a time range.
- Do not treat green screen, white model, viewpoint modification, seamless transition, or multi-panel storyboards as hacks; route them as first-class workflows.

## Build every prompt in four layers

Use only the layers the request needs:

1. **Reference declaration:** map each `@图片` / `@视频` / `@音频` to identity, scene, motion, camera, timing, voice, music, or another single primary role. State exclusions when leakage is plausible.
2. **One-line overview:** subject + place + event + genre/look + exceptional camera idea.
3. **Visible progression:** write a story line for a simple clip or timestamped segments for multi-beat work. Each segment may include image content, camera, action, dialogue, sound, and a visible endpoint.
4. **Global lock:** repeat only constraints that must hold throughout—identity, costume, scale, scene continuity, sound policy, subtitle/BGM policy, and failure-prone anatomy or props.

For edit work, replace the four-layer structure with: `annotation/position + exact target + A→B change + active time range + what must remain unchanged`.

## Control complexity

Give every controlled dimension one owner. Identity, motion, camera, scene, timing, audio, and style may come from different references, but no dimension may have two competing owners. Remove references that own nothing.

For multiple beats, write causal order: initial state → trigger → decisive change → response → endpoint. Let the camera cover the important change rather than decorating the prompt with several unrelated moves.

## Fact and observation gate

Load [references/capabilities.md](references/capabilities.md) before stating a limit. Its numbers come from the linked 即梦 Seedance 2.5 guide and describe that documented surface/version. For APIs, routers, pricing, model IDs, regions, or other products, verify current official documentation; never generalize the 即梦 Web limits to every surface.

Never claim to have watched, heard, measured, or verified an attachment or returned take unless the current client actually exposed it. If it cannot be inspected, use the user's description and label it as user-reported.

## Output contract

Unless the user asks for another format, return:

1. **Recommended setup:** mode, duration, frame, resolution, and required uploads.
2. **Reference map:** only when references exist.
3. **Paste-ready prompt:** natural language in the user's language; preserve every reference tag exactly.
4. **One practical note:** only when it prevents a likely failure.

Do not return internal gate names, a long tutorial, or several competing prompts to a beginner. Give one best default first. Add alternatives only when the user asks to explore.



=== FILE: higgsfield-prompt-engineer/references/seedance-25/capabilities.md ===
# Seedance 2.5 capability sheet

Source: [《【即梦】Seedance 2.5 使用手册》](https://bytedance.larkoffice.com/wiki/RXh5ww6EqighMdkVTMccm2d4n7e), read 2026-08-02, document revision 8502.

Treat these as documented 即梦 Seedance 2.5 facts, not universal promises for every API or router. Verify volatile surface claims before quoting them externally.

## Output and modes

| Item | Documented behavior |
|---|---|
| Basic generation | 4–30 seconds (`duration -1` or 4–30; 97–721 frames) |
| Resolution | 480p and 720p |
| Ultra-long mode | 30–180 seconds in one long-form generation |
| Native extension | Extend a source no longer than 30s by 4–30s; the result can reach 60s |
| Extension chaining | A newly generated result may be extended again while that result is still no longer than 30s |
| Timing control | Text instructions may target exact seconds/timestamps |
| Main 即梦 modes | 全能参考, 智能编辑, 超长视频, 首尾帧; local uploads can expose 高级编辑; generated results can use 视频编辑 |

Extension wording in the guide contains both “30 seconds以内” and an example using a 30-second source. When the UI rejects the boundary value, follow the live UI rather than arguing from the text.

## Reference input limits

| Type | 2.5 documented ceiling | Useful technical constraints |
|---|---:|---|
| Images | Up to 30 | jpeg/png/webp/bmp/tiff/gif/heic/heif; aspect ratio 0.4–2.5; width/height 300–6000px; each under 30MB |
| Videos | Up to 10, combined duration no more than 30s | mp4/mov; 480p–4K; 24–60fps; each about 2–30s; each under 200MB |
| Audio | Up to 10, combined duration no more than 30s | wav/mp3; each about 2–30s; each under 15MB |
| Audio-only reference | Supported | A picture or video is no longer mandatory for reference-to-video |

The guide also notes implementation tolerances around 1.8–30.2s for individual assets, but use the clean user-facing 2–30s rule unless an API integration requires the exact boundary.

## Practical sweet spots from the guide

- Use 1–5 video/audio subjects for better stability; 6–10 may require retries.
- Prefer 5–10s subject video/audio references; longer inputs can become less stable.
- Use 1–8 image subjects for better stability; 9–12 may require retries.
- For more than five subjects, separate different views into multiple images. Several single-view images are more stable than one collage containing many views.
- Keep a video-edit source within 20s when possible.
- Use 1–5 reference images for video-reference editing; 6–8 may work with lower stability.

These are quality recommendations, not hard input rejections.

## 2.5 improvements to design for

- Lower synthetic/“AI face” appearance, stronger physical texture, cut consistency, complex actions, and long-tail motion.
- Better response to requests that remove accidental subtitles or unrelated BGM.
- Better small-language understanding, with highlighted support for Chinese, English, Spanish, Indonesian, Malay, Thai, Arabic, Portuguese, Vietnamese, Japanese, and Korean.
- More precise multimodal editing: BGM separation/removal, creative transfer, local removal/editing, viewpoint change, improved voice reference, improved multi-person identity, green-screen compositing, white-model control, seamless transitions, and multi-panel storyboards.

## Fact discipline

- Keep “model capability,” “feature exposed on this surface,” “request syntax,” and “returned adherence” separate.
- A documented feature is not a guarantee that every generation obeys it.
- Do not quote API model IDs, prices, or third-party limits from this sheet.



=== FILE: higgsfield-prompt-engineer/references/seedance-25/editing.md ===
# Editing and 2.5 transformation workflows

## Choose the edit surface

- **智能编辑:** select the mode in video generation, upload a video, and describe the modification in text.
- **高级编辑:** for a local upload, add a box, arrow, line, text label, or point to target an area precisely.
- **视频编辑:** revise an already generated video from its result controls.

Preserve the source video and change only the requested layer.

## Edit formula

Use:

`[annotation/position] + [exact target] + [A→B change] + [active time range] + [preserve list]`

Example structure:

`在0–8秒，将红框内男生的蓝色牛仔裤替换为深黑色西装裤，全片颜色和材质保持一致；保留人物身份、动作、机位、背景、光影与原始节奏不变。`

Say whether the change exists throughout, appears gradually, or only occurs within a time range.

## BGM separation or removal

Name what to remove and what to preserve:

`移除整段视频的背景音乐，仅保留人物原声、对白、环境声和画面中的原有字幕；画面、剪辑节奏与口型不变。`

If the desired output is silent, state `去掉全部声音，保持静音` instead.

## Local removal or replacement

Identify the object, its location, active time, replacement behavior, and background reconstruction:

`从3–7秒无痕移除地标点处的咖啡杯，补全被遮挡的桌面纹理与阴影；人物手势和其余物体不变。`

## Viewpoint modification

State the new camera position and which spatial facts remain fixed. Ask the model to extrapolate unseen space consistently:

`将机位改为角色左后方45度中景，保持人物动作、时间、服装和桌面物品位置不变，合理补全原镜头未出现的房间空间。`

## Creative transfer

Assign the donor video only the dimensions wanted: choreography, pacing, emotion, camera language, visual concept, or transition idea. Explicitly exclude donor performer, costume, scene, logo, and voice unless authorized.

`@视频1只提供紧张递进的节奏、手持跟拍语言和最后的急停动作；人物身份、服装、场景与品牌不得迁移。@图片1控制新角色身份。`

## Green-screen compositing

Provide the green-screen source and target scene/reference. Lock perspective, contact, edge quality, lighting direction, color spill removal, motion blur, and shadows:

`将@视频1绿幕人物自然合成到@图片1的夜间街道，清除绿色溢色；匹配右侧霓虹主光、地面接触阴影、透视和运动模糊，人物动作与口型不变。`

## Seamless transition between two videos

Preserve both originals and generate only the bridge. Describe a shared physical carrier at the join—shape, color, occlusion, movement direction, particles, gaze, or object.

`不修改@视频1与@视频2。让@视频1尾帧的[carrier]沿[direction]遮满画面，在遮挡中转化为@视频2开头的[matching carrier]；位置、尺寸、速度和运动方向连续，禁止黑屏、跳帧、硬切、闪烁、字幕与Logo。`

## Voice and multi-person work

- State which reference owns each voice and which character speaks each line.
- Give every character distinct face, hair, clothing, position, and role.
- Repeat `不串脸、不互换声音、不互换动作` when several people share the frame.



=== FILE: higgsfield-prompt-engineer/references/seedance-25/long-video.md ===
# Long video, timestamps, and native extension

## Choose the route

| Need | Route |
|---|---|
| One multi-phase clip up to 30s | Basic 2.5 generation with a timestamp script |
| One complete story lasting 30–180s | Ultra-long mode |
| Continue the same accepted footage | Native extension |
| Start a genuinely new scene | Intentional cut or a new generation from canonical references |

## 30-second prompt

Use three modules:

1. **Reference layer:** declare what each uploaded asset controls and lock identity/space where needed.
2. **Global setting:** environment, look, camera grammar, character design, performance core, sound policy, and critical exclusions.
3. **Timestamp script:** divide the clip into readable phases. For each phase write physical action first, then the emotional or narrative reason only if it improves performance.

Template:

```text
[Title and one-line intention]
[Reference roles]

Global: [environment and physical look]. [camera grammar]. [character locks]. [sound policy].

0–Xs: [initial state, visible action, camera, sound, endpoint].
X–Ys: [trigger and response, camera transition, sound, endpoint].
Y–30s: [decisive change and final image].

Throughout: [identity/continuity locks]. No [subtitles/BGM/deformation/unwanted elements].
```

Use fewer, longer phases for subtle acting; use shorter phases for clear action or montage. Do not pack a new location, character, camera trick, and plot turn into every two seconds.

## Ultra-long 30–180s prompt

Place duration and aspect ratio first. Then use:

`global parameters + reference roles + story premise + timestamped scenes + global continuity locks`

Every scene needs:

- a narrative job;
- start state and end state;
- location/time continuity;
- a clear transition into the next scene;
- which characters, props, and sounds persist.

For 60s or longer, plan an arc: opening promise → escalation → turn → climax → release. Keep recurring identity, costume, scale, and core visual motif in the global lock. Prefer one dominant camera grammar for the whole piece and one deliberate break at the narrative turn.

## Native extension

Use only the accepted source, not an imagined ending. If the client can inspect the source, record the observed final state; otherwise ask for or use the user's description.

Start with:

`参考@视频1的已生成内容，向后延长[时长]。完整保留原视频；新增提示词只作用于延长部分。`

### Seamless one-take extension

Add:

`延长自然，动作、视线、速度、镜头运动、环境运动与声音连续；禁止生硬切镜，禁止物体凭空出现。`

Then describe the new action, consequence, and endpoint.

### Extension with a cut or transition

Use:

`transition type + source ending + transition mechanism + destination opening + framing change + continuity locks`

Useful transitions:

- natural cut for ordinary narrative;
- fade for beginnings, endings, or time passage;
- dissolve for memory or gentle time change;
- white/black flash for impact and beat-driven edits;
- wipe for graphic or location shifts;
- occlusion/mask for crossing spaces;
- match shape/color for montage;
- whip/action match for energy;
- motion relay for outfit/location changes;
- extreme push/pull for scale changes;
- ink diffusion for poetic or period material.

Name the physical bridge. “Smooth transition” alone is not a plan.

## Continuity locks

Carry forward only what must persist: identity, costume condition, prop ownership, body direction, movement vector, camera phase, lighting direction, weather, ambience, unfinished dialogue, and the exact endpoint. Do not replay completed action or introduce a later beat early.



=== FILE: higgsfield-prompt-engineer/references/seedance-25/prompt-recipes.md ===
# Paste-ready prompt recipes

Replace bracketed text and preserve real reference tags exactly.

## Simple standalone clip

`[主体]在[场景]中[主要动作]，最终[可见终点]。镜头从[起点景别]缓慢[单一运镜]至[终点景别]；[物理光源]形成[光影效果]。声音为[环境声/音效/对白/静音]。保持[人物/产品/道具]一致，无字幕、无无关BGM。`

## Image-to-video

`严格保持@图片1的人物脸、发型、服装、体型和背景构图不变；仅加入[动作]与[环境运动]。镜头[单一运镜及终点]，[物理光源变化]。动作结束于[终态]。声音为[声音设计]，无字幕、无无关元素。`

## 30-second timestamp story

`@图片1控制主角身份。[一句话故事与风格]。0–8秒：[开场状态、动作、镜头、声音、终点]。8–18秒：[触发、反应、转场、终点]。18–30秒：[高潮、结果、最后画面]。全程保持主角脸、服装、体型、道具与空间连续；[声音政策]；无字幕、无变形、无突兀跳切。`

## Ultra-long story

`全片[时长]，画幅[比例]。[参考角色/场景/声音映射]。[故事主题和最终结局]。0–[A]秒：[开场]；[A]–[B]秒：[升级]；[B]–[C]秒：[转折]；[C]–[D]秒：[高潮]；[D]–[结束]秒：[收束和最终画面]。全程保持[身份/服装/比例/核心道具/视觉母题]一致，场景切换有明确物理或叙事桥梁，[声音政策]，无字幕、无Logo、无闪烁和动作重置。`

## Seamless native extension

`参考@视频1的已生成内容，向后延长[时长]，完整保留原视频，新增提示词只作用于延长部分。从原视频结尾的[人物姿态/动作方向/镜头阶段/环境声]继续：[新动作及结果]。动作、视线、速度、镜头、光线、环境运动和声音连续；禁止生硬切镜，禁止物体凭空出现。`

## Precise edit

`在[时间范围]，将[标注工具/位置]内的[对象A]修改为[对象B及材质/行为]；[出现方式或持续方式]。保留人物身份、动作、机位、背景、光影、口型、音频和原始剪辑节奏不变。`

## Remove BGM but keep speech

`移除整段视频的背景音乐，仅保留人物原声、对白、环境声和必要音效；画面、字幕、口型、时长和剪辑节奏全部不变。`

## Green-screen replacement

`将@视频1的绿幕人物自然合成到@图片1的[目标场景]。清除绿色溢色，保留人物动作、脸、服装、口型和时间不变；匹配[方向]主光、环境反射、透视、地面接触阴影、景深和运动模糊，边缘干净稳定、无闪烁和贴片感。`

## Creative transfer

`@视频1只控制[动作节奏/情绪曲线/运镜/创意结构]，不迁移其中人物、服装、场景、声音、文字或Logo。@图片1控制新主角身份，@图片2控制新场景。[描述新故事动作与终点]。`

## Fine white-model render

`将@视频1的白模动画渲染成最终成片，严格保留运镜、角色站位、空间关系与动作时间。0–[X]秒：[材质、环境、光影]；[X]–[结束]秒：[变化与收束]。将白模角色映射为@图片1，将场景渲染为@图片2；不保留白模材质、轨迹线、坐标轴、相机锥体或视口界面。`

## Multi-panel storyboard

`@图片1是按[阅读顺序]排列的[N]格连续分镜，每格代表一个完整镜头。角色A参考@图片2，场景参考@图片3。镜头1（0–Xs）：[构图、景别、运镜、动作、终点]；镜头2（X–Ys）：[承接上个终点的动作与转场]；…… 全片保持人物、服装、比例、道具、光线方向与空间连续；无字幕、无Logo、无多余人物。`

## Seamless transition between two sources

`不修改@视频1与@视频2。让@视频1尾帧的[共享载体]沿[方向]运动并遮满/占满画面，在过渡中转化为@视频2开头的[匹配载体]；衔接点的位置、尺寸、速度、方向、光线和运动模糊连续。禁止黑屏、跳帧、硬切、闪烁、字幕和Logo。`



=== FILE: higgsfield-prompt-engineer/references/seedance-25/prompting.md ===
# Core prompting

## Default drafting flow

1. Name one intention: what should the viewer feel or understand by the end?
2. Choose the mode before writing prose.
3. Map references before describing style.
4. Write the primary subject and visible change early.
5. Add one motivated camera plan, physical light source, sound intent, and an observable endpoint.
6. Add only constraints that protect identity, continuity, anatomy, props, sound, or delivery.

## Universal 2.5 structure

`[Reference declaration] + [one-line overview] + [storyline or timestamp progression] + [global locks]`

For a simple 4–15s clip, compress it to:

`[Subject and scene]. [Visible action and endpoint]. Camera: [one move]. Light: [source]. Sound: [ambience/SFX/dialogue/silence]. Keep [critical locks]; no [critical exclusions].`

Do not force timestamps into a single simple action. Use them when the clip has multiple phases, dialogue beats, edits, or precise event timing.

## Reference declaration

Write what every asset controls and what it must not transfer:

`@图片1 controls character identity and costume. @视频1 controls movement rhythm and camera path only; do not transfer its performer, room, logo, or color palette. @音频1 controls tempo only.`

Preserve the platform's exact tag spelling, language, spacing, and number.

## Character realism formula

Build a distinctive person from observable dimensions:

`age/heritage + skin tone and real texture + 3–4 facial landmarks + gaze and underlying emotion + hair color/style/state + garment cut/material/wear + build/posture/temperament + optional framing`

Prefer concrete individuality over beauty boosters. Include real pores, fine lines, freckles, scars, fabric wear, asymmetry, or a specific bone structure when relevant. For several people, give each a separate identity paragraph and lock clothing, face, body scale, and role throughout.

## Visible performance

Translate emotion into behavior:

- Replace “sad” with gaze break, delayed inhale, tightened jaw, a restrained tear, or a hand that stops before contact.
- Replace “confident” with posture, pace, eye line, gesture economy, and how the character occupies space.
- Keep dialogue short enough to fit the assigned time segment.

## Camera and edit language

- Give each shot one primary move with a start and endpoint.
- For multi-shot work, state the cut or transition between shots.
- Keep the important action visible at the moment it happens.
- Use close-ups for one decisive detail, not as a generic “cinematic” adjective.

## Sound policy

State one of: natural ambience, specific SFX, dialogue, voice reference, music, or silence. When clean footage matters, write `全程无字幕、无背景音乐，仅保留[环境声/人声/指定音效]` and repeat it once in the global lock.

## Final quality pass

Confirm:

- Reference roles do not conflict.
- The viewer can see the main change and endpoint.
- Timestamps cover the intended duration without gaps or overlaps.
- Character and prop identity remain stable.
- Camera instructions do not hide the action.
- Sound, subtitle, and BGM intent are explicit.
- Generic boosters such as “stunning, epic, masterpiece, 8K” have been replaced by physical, visual instructions.



=== FILE: higgsfield-prompt-engineer/references/seedance-25/references.md ===
# Multimodal reference control

Load `capabilities.md` before quoting input ceilings.

## Assign one authority per dimension

Create a compact map before prompt prose:

| Dimension | Possible owner |
|---|---|
| Identity and costume | image or canonical character sheet |
| First/final visual state | first/last-frame image |
| Motion/blocking | video |
| Camera path and pacing | video or text plan |
| Environment | image, video, or text—but choose one winner |
| Voice/timbre | authorized audio |
| Music/tempo | audio |
| Story timing | timestamp script |
| Style/material treatment | image or text art direction |

No dimension may have two owners. One asset may own several compatible dimensions. Remove any asset that owns nothing.

## Reference declaration pattern

`@图片1控制角色A的脸、发型与服装；@图片2控制场景；@视频1仅控制动作节奏与运镜，不迁移其中人物、服装、场景、文字和Logo；@音频1控制角色A的授权音色；时间轴控制事件发生时机。`

Preserve every `@` tag byte-for-byte. Never translate, renumber, respell, or silently replace it.

## Choose references for stability

- Prefer 1–5 clear video/audio subjects and 1–8 image subjects even though 2.5 accepts more.
- Use clean silhouettes, uncluttered motion, and a stable camera for motion donors.
- Prefer separate images for different views instead of one dense multi-view collage when many subjects are involved.
- Keep the identity reference visually unambiguous: one character, readable face, consistent costume, no competing look-alikes.
- Mute a video donor when its audio should not own timing.

## 2.5 reference workflows

### Audio-only generation

State what the audio controls—voice, rhythm, mood, ambience, or event timing—and build the visuals in text. Do not treat possession of audio as proof of voice or music rights.

### Creative transfer

Transfer deeper production logic only when named: emotion curve, camera language, comedy timing, commercial concept, or transition pattern. Continue to exclude donor identity, environment, logo, voice, and protected material unless authorized.

### Several people

Give each character:

- a unique identity source or distinct physical description;
- a stable screen position or role;
- separate dialogue/voice ownership;
- separate action responsibility.

State which characters may touch or cross. For crowded action, split the scene or reduce simultaneous interactions before adding more adjectives.

### Multi-panel storyboard

The storyboard owns composition, shot order, framing, and action placement—not finished identity or rendering unless explicitly assigned. Use `white-model-storyboard.md` for the full workflow.

## Rights and leakage check

Use owned, licensed, public-domain, or clearly authorized assets. For an unclear donor, transfer broad motion, pacing, mood, or camera function rather than likeness, voice, logos, or a recognizable protected design.



=== FILE: higgsfield-prompt-engineer/references/seedance-25/safety.md ===
# Safety, rights, and honest observation

## Rights gate

- Use a real person's face or voice only with appropriate consent and authorization.
- Use owned, licensed, public-domain, or authorized images, video, music, voices, logos, characters, and product designs.
- When rights are unclear, transfer broad production traits—camera function, motion rhythm, palette, material, genre, or emotional arc—without copying protected identity, voice, logo, or distinctive character design.
- Do not rewrite wording to evade platform safeguards. Offer a safe production alternative that preserves the benign creative goal.

## Real-person and voice work

Confirm authorization when the request involves impersonation, a public figure, private person, cloned voice, deceptive endorsement, or misleading context. Avoid generating content meant to defraud, harass, sexualize without consent, or misrepresent real events.

## Brand and product work

Preserve exact logos, labels, packaging, and claims only when the user is authorized to use them. Keep legal copy and small on-screen text in post when exact accuracy matters.

## Honest observation

Never say an attachment or generated take was watched, heard, measured, or verified unless the current client made it inspectable. If not inspectable:

1. say so briefly;
2. rely on the user's description;
3. mark state as user-reported;
4. ask for only the missing detail that blocks the next step.

Never invent a final frame for extension work; it will corrupt every later continuity instruction.



=== FILE: higgsfield-prompt-engineer/references/seedance-25/troubleshooting.md ===
# Troubleshooting and retakes

## Diagnose before rewriting

Classify the failure as identity, reference conflict, action density, timing, camera, edit scope, transition continuity, audio, white-model mapping, compositing, or sampling variance. Change one variable per retry.

## Common failures

| Symptom | Likely cause | First repair |
|---|---|---|
| Generic AI-looking face | Vague beauty terms, no skin/landmark detail | Use the character realism formula: age, texture, 3–4 landmarks, gaze, hair, garment material, build |
| Several people look alike | Shared description or unclear identity owners | Give each person a separate reference/paragraph, fixed clothing, role, position, voice, and `不串脸` lock |
| Identity drifts in long video | Too many changes compete with identity | Reduce simultaneous events; repeat identity/costume locks globally and at major scene changes |
| Reference leakage | One donor controls too many dimensions | Assign one authority per dimension and state what must not transfer |
| Random subtitle or BGM | Sound/text intent omitted | State the desired sound and `全程无字幕、无背景音乐`; repeat once globally |
| Action is stiff or deformed | Too many actors/contacts or incomplete action chain | Reduce simultaneous contacts; write start → trigger → change → response → endpoint |
| Long story becomes incoherent | Timestamps describe isolated resets | Carry position, prop, motivation, and end state from each segment into the next |
| Extension has a seam | Source endpoint or transition carrier is missing | Start from the observed/user-reported final state; inherit motion/camera/audio phase; name the physical bridge |
| Edit changes the whole video | Prompt describes a new scene instead of a layer edit | Use annotation + exact target + A→B + time + preserve list |
| Viewpoint edit changes identity | New camera demand overrules preservation | Lock identity/action/time first; ask only for camera relocation and consistent spatial completion |
| Green edge or pasted look | Missing spill/light/contact constraints | Remove green spill; match light direction, perspective, contact shadow, motion blur, and depth |
| White model remains visible | Mapping/render instruction is ambiguous | Explicitly replace every model and ban white-model material and viewport guides |
| Storyboard order is wrong | Panel order/meaning is unstated | Declare reading order and that each panel is a complete shot; number every timestamped shot |
| Transition is still a hard cut | “Smooth” has no mechanism | Name shared object/shape/color/occlusion/motion and enforce position, size, speed, direction continuity |

## Retake economy

Use one verdict:

- **Keep:** the main purpose is delivered and remaining flaws are minor.
- **Fix in post:** text, mix, trim, color, or a few edge frames are cheaper outside generation.
- **Edit:** composition/timing are right and one layer is wrong.
- **Re-roll:** the prompt is sound and the failure appears random; try the same prompt no more than two or three times.
- **Rewrite:** the same flaw repeats; simplify or change the workflow.

Change only one of: one prompt clause, one reference, mode, duration, or seed. If the same failure survives two takes, stop adding quality adjectives and change structure.

## Output for a repair request

Return:

1. root cause in one sentence;
2. the single change being tested;
3. one conservative repaired prompt;
4. an edit-mode alternative when the source is mostly correct.



=== FILE: higgsfield-prompt-engineer/references/seedance-25/white-model-storyboard.md ===
# White-model and storyboard workflows

## Choose white-model granularity

| Type | Use it for | Prompt architecture |
|---|---|---|
| Coarse white model | Camera, movement path, blocking, position, light change, edit rhythm | reference declaration + model-to-character mapping + story/action + scene treatment + global locks |
| Fine white model | Material, lighting, style, and production rendering of an already detailed model | render command + timestamped render description + scene treatment + global locks |

## Coarse white model

Treat simple spheres, cylinders, boxes, or low-detail figures as a dynamic skeleton, not as final appearance.

Template:

```text
参考@视频1的运镜、动作路径、角色站位与镜头节奏。
将其中[shape/color model]映射为@图片1的[character]；将[other model]映射为@图片2的[prop/character]。
[Describe the ordered action, expressions, dialogue, and light change.]
场景使用@图片3的[environment]。
全程保持角色身份、比例、站位逻辑和动作连续；不保留白模材质、轨迹线、坐标线或相机锥体。
```

If a coarse model has limbs or wings, write the complete action sequence. Simple geometry without detailed limbs often transfers more reliably than a poorly articulated rig.

## Fine white model

Start with `将@视频1的白模动画渲染成最终成片`. Divide material, lighting, environment, and transitions by time. Keep object geometry, scale, camera, and spatial logic fixed unless the user requests a change.

Remove trajectory lines, coordinate axes, camera cones, viewport overlays, and other guide artifacts from the reference before upload when possible.

## Maya/Blender workflow

Use the 3D preview to establish camera route, staging, position, and movement. Export a clean viewport/reference video, upload it to 即梦, then map every model to its final character or object and describe the final materials, lighting, environment, and sound.

## Multi-panel storyboard

Recommended prompt order:

1. Declare that the uploaded grid is an ordered storyboard and explain whether each panel is a complete shot.
2. Map characters, locations, and props to separate identity references.
3. Walk through panels in order; fill the gaps with composition, shot size, camera, action, and transition.
4. Add global look, continuity locks, sound policy, and prohibited elements.

Template:

```text
@图片1是按左到右、上到下排列的[N]格连续分镜，每格代表一个完整镜头。
角色A参考@图片2，角色B参考@图片3，场景参考@图片4。
镜头1（0–Xs）：[composition, shot size, camera, action, endpoint].
镜头2（X–Ys）：[bridge from previous endpoint, camera, action, endpoint].
...
全片保持人物、服装、比例、道具、光线方向与空间连续；镜头衔接自然；无字幕、无Logo、无无关人物。
```

Simple line art or stick-figure storyboards are acceptable because the prompt and identity references supply the finished design.


