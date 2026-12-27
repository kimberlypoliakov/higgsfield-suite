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
