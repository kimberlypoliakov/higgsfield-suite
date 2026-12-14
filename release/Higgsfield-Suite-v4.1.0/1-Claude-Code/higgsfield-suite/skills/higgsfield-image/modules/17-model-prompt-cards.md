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
