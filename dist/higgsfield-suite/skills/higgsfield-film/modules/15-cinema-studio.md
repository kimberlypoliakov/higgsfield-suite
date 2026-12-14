# מודול 15 — Cinema Studio 4.0 / 3.5

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 16. Cinema Studio 4.0 — בקרות צלם (חדש)

כשהמשתמשת רוצה "מראה של מצלמה/עדשה/תקופה מסוימת":
1. **מזהי הבקרות (`era_id`, `camera_model_id`, `camera_lens_id`, `camera_aperture_id`, `pacing_id`, `genre_id`, `light_id`, `color_palette`) לא מתפרסמים ב-API** (נבדק 13.12.2026). **לעולם לא ממציאים מזהה** — משאירים null ומביימים את המראה בפרומפט, אלא אם המשתמשת העתיקה מזהה מהממשק של Higgsfield.
2. **תאורה כן נשלטת:** `light: custom` + `light_custom` — רשימה מסודרת, המקור הראשון הוא ה-key (26 כיוונים: top / left / back / top-left…, עוצמה, צבע). מתרגם 1:1 את ערכי הקלווין והסטופים של 4.5.
3. אותן הגדרות בכל שוטי הסצנה. עד 1080p, בלי מצב טיוטה — גמר דרך 8.2 (Enhance / upscale).
4. **רק ב-Cinematic Studio 3.5 יש ערכי לוק מפורסמים:** `camera_style` (9), `light_scheme` (6), `color_grading` (8) — ב-`models.md`; עד 6 פרומפטים לשוט; חובה `prompt_language: en` (ברירת המחדל סינית).
