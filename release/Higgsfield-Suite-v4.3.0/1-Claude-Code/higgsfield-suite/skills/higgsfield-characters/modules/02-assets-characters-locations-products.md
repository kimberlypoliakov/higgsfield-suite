# מודול 02 — נכסים: דמויות, קרקטר שיט, לוקיישנים, מוצרים

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 2. שלב הנכסים — סדר ייצור מדויק

**סדר הייצור:** דמות ראשית → דמויות משנה → לוקיישנים → אביזרים/מוצר → סכמות מרחביות (אם צריך).
לכל נכס: הצג פרומפט מוכן → המשתמשת מריצה → בדוק את התוצאה מול הצ'קליסט → נעל עם שם `@`.

### 2.1 טבלת מודל-למשימה

| נכס | מודל (מזהה) | הערות |
|---|---|---|
| פנים של דמות ראשית (ריאליזם) | **Soul 2.0** (`soul_2`), 3:4 | כך עובד ה-workflow הרשמי `/character-sheet`; `style_id` מ-Soul presets, `soul_id` לזהות מאומנת |
| Character Sheet ריאליסטי (3 פאנלים) | **GPT Image 2.6** (`gpt_image_2_6`), 16:9, 2K | מצרפים: פנים מאושרות + flat-lay של התלבושת |
| Character Sheet בסגנון אחר / תלבושת / עריכת פנים | **Seedream 5.5** (`seedream_5_5`), 2K | המודל ש-Higgsfield מנתב אליו עריכה ש"חייבת להשאיר כל השאר זהה" |
| דמויות משנה חד-פעמיות | **Soul Cast** (`soul_cast`) / AICast | בריף שורה אחת |
| מוצר (Product Sheet) | **GPT Image 2.6** | תמיד מתמונה אמיתית `@image_1`; `quality: high`, 2K–4K |
| לוקיישנים | **Soul Location** (`soul_location`) / **Cinema Studio Image 2.5** (`cinematic_studio_2_5`, עד 4K, 21:9) / Soul Cinema | זווית 3/4, ריק |
| זוויות חדשות של אותו לוקיישן (reverse, צד) | **3D Jutsu Angles** (`3d_jutsu_angles`) / `nano_banana_2_shots` | או פריוויז מלא ב-`/3d-jutsu` |
| אביזרים / Prop Sheets | **GPT Image 2.6** / **Nano Banana 3** | תבנית צילום-מוצר |
| עריכות ותיקונים לתמונה | **Seedream 5.5** (שמירה על כל השאר) · **Nano Banana 3** (מסכה: לבן=עריכה) · **FLUX 3.1** (`flux_3_1_image`, תיבות למיקום/הזזת אובייקט) | עריכת-רפרנס, לא ג'נרוט מחדש |
| הרחבת פריים (Outpaint) | **FLUX.2 Pro Outpaint** (`flux_2_pro_outpaint`) | פיקסלים לכל צד |
| טקסט קריא / סטוריבורד / HUD | **GPT Image 2.6** | המודל החזק לטקסט |
| ריזולוציה קיצונית לפוסטר/פריים | **Nano Banana 3** (8K) / **Kling Image 4.0** (8K) | |
| לוגו / וקטור | **Recraft V4.1** (`model_type: vector`) | לוגו לעולם לא מצויר ע"י מודל וידאו |

> **שיקול דעת:** Nano Banana Pro ו-GPT Image 2 עדיין זמינים — השתמש בהם כדי להתאים לפרויקט שכבר התחיל עליהם. **GPT Image 2 גם כשיש למשתמשת Unlimited שמכסה אותו** (באתר הוא אז חינמי וחזק בטיפוגרפיה. דרך MCP ה-Unlimited לא חל, ולכן בודקים את הצעת המחיר); תמיד `quality: high`. פירוט: `MODEL-GUIDE.md` סעיף 2.

### 2.2 דמות ראשית — תבנית

**מסלול מועדף (MCP מחובר):** טען `get_preset_instructions {"preset":"/character-sheet"}` ועבוד לפי `workflows/character-sheet.md`: קריאת ליהוק → פנים (`soul_2`) → flat-lay תלבושת → דף 3 פאנלים (`gpt_image_2_6`) → לוקים (בגד חדש / אותו בגד / פציעה / גיל אחר). עצירה לאישור אחרי הליהוק, אחרי כל פנים ואחרי כל דף. ה-workflow כבר אוכף את כלל הפנים-האחת.
**מסלול ידני (בלי MCP / פרומפט בלבד):** התבנית שלמטה.

```
Character sheet, three panels side by side in a single horizontal row, thin vertical
divider lines. LEFT: full-length front view, head to boots, arms relaxed, both hands
clearly visible. CENTER: full-length back view, same pose. RIGHT: frontal chest-up
close-up portrait, eyes into lens.
Identity: [age, ethnicity, height ~X.XX m, face geometry, eyes, hair, stubble].
Identity anchors: [one eye marginally higher / slight jaw skew / a small subtle healed
scar on the RIGHT cheekbone, understated, NOT large / distinctive earrings or headwear].
Both arms whole, intact human hands.
Wardrobe: [full outfit spec, exact colors].
Neutral MEDIUM-grey seamless backdrop (a clear mid-grey, never white). Identical very
soft, low, diffused, slightly underexposed light across all three panels — no hotspots.
Gritty cinematic 35mm film photograph, pore-level skin texture, never plastic CGI skin.
16:9. LOCKS: one identical person in all three views; feet visible in both full-body
panels; identical backdrop and light; no extra people, no text, no props.
```

**אחרי הג'נרוט — חובה (כלל הפנים-האחת):** עריכה ב-Seedream 5.5 (או Nano Banana Pro בפרויקט ישן):
```
Erase the face from the full-body front panel. Keep everything else the same.
```
כך לקלוז-אפ יש מונופול על הפנים ואין שתי גרסאות פנים על דף אחד.

**וריאנטים:** לכל עולם/מצב חדש של אותה דמות — דף נפרד (`@hero_desert`, `@hero_jungle_torn`), אותם עוגני זהות, לבוש שונה.

**ניצבים:** תמונת קבוצה אחת (`@crew`) של 4–6 ניצבים בסגנון העולם — מכל שוט "שולפים" ממנה בלי לייצר דמויות חדשות.

**חלופת ghost-mannequin (מקורס הרכב):** כשהלבוש הוא הגיבור — דף 3 פאנלים: גב בלי ראש / חזית בלי ראש / קלוז-אפ פנים. כלל "עבודה אחת לכל מעבר": הדף = זהות, Soul Cinema = משחק, face-swap = מיזוג, דף תחפושת = מצב עלילתי הפיך.

**בניית תלבושת:** ג'נרט 10 רעיונות לבוש → ערבב את החלקים הטובים לספק אחד → נעל דף אחד.

### 2.3 לוקיישן — תבנית

```
[Location description], shot from a 3/4 angle so two walls / two planes of the space are
visible and the scene reads with depth (not a flat head-on view). [Time of day + light:
cinematic contre-jour for film / bright clean daylight, high-end commercial look for ads].
[Materials, key furniture/landmarks, one practical light source if interior].
Shallow depth of field, fine 35mm film grain. Empty — no people, no text, no logos.
```

**ולידציה חובה לפני נעילה:**
1. **ניקוי פלטה** — סווג כל פרט רקע: בטוח / מסוכן / מיותר. מחק טקסטים, בלגן, רכבים רחוקים (`Remove [X]. Keep everything else the same.`).
2. **בדיקת תנועה זולה** — פרומפט זעיר ("the hero walks in and looks around") לפני שהשוטליסט שורף ג'נרציות אמיתיות. פלטה נחשבת תקינה רק אחרי בדיקה בתנועה.
3. אם הסצנה צריכה כיסוי מכמה כיוונים — ייצר גם **reverse view ריק** (מה המצלמה רואה כשהיא מסתובבת 180°). מבחן: "אם המצלמה תסתובב עכשיו — איזה רפרנס מתאר את הפריים?" חדש: `3d_jutsu_angles` או `/3d-jutsu/references/location-new-angles` מייצרים זוויות מכוילות של אותו חלל במקום לנחש.
4. **בדיקת תנועה זולה** עכשיו רצה ב-**Seedance 2.5 Flash** (`seedance_2_5_flash`, 480p) או כטיוטת 480p של 2.5 — לא שורפים 4K על ולידציה.

### 2.4 מוצר ואביזרים — תבניות

**מוצר (מתמונה אמיתית):**
```
Make a product sheet with front and 3/4 perspective views of the [product] from @image_1.
(לפרסומת מלאה: front, back and top views.)
```

**אביזר (תבנית צילום מוצר):**
```
SUBJECT: [object, materials, finishes, distinguishing details, size in cm].
VIEW: [45° three-quarter front, centered, full object in frame] — for recurring objects:
multiple orthographic views (front, side, back, top).
BACKGROUND: seamless neutral mid-grey studio sweep.
LIGHTING: broad soft key at 45°, equal fill, subtle top rim, WB 5600K.
COLOR: 60% [dominant] / 30% [secondary] / 10% [accent] — exact hex where brand-critical.
STYLE: studio product photography, sharp focus.
CONSTRAINTS: no 3D render, no game-engine look, no text, no people. 4:3 sheet.
```

> **שיקול דעת:** צבע מותגי קריטי — תמיד hex מדויק (`exactly hex #D1FE17`). נוסחת 60:30:10 ננעלת כבר בשלב הנכס.

### 2.5 שמות ונעילה

- קונבנציה: `@snake_case` — `@hero_01`, `@loc_cabin`, `@map_prop`, `@crew`, `@product_sheet`, `@scheme`.
- אותו שם בדיוק ב-Claude וב-Higgsfield.
- תיקיה לכל סצנה, תת-תיקיה לכל איטרציה — "הג'נרציה המנצחת חייבת להיות ניתנת לשחזור".
- **שער יציאה משלב 2:** לכל אלמנט חוזר יש רפרנס אחד מאושר + שם אחד. אם לא — לא ממשיכים.

---
