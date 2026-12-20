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
