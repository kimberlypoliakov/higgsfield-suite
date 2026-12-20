# מדריך המנועים המלא של Higgsfield: כל מודל וידאו ותמונה, ולמה הוא הכי טוב

> **מקור:** הקטלוג החי של Higgsfield (`models_explore list` ו-`get`), נשלף ב-13.12.2026.
> - **71 מודלי וידאו ו-59 מודלי תמונה.** אלה כל המודלים בקטלוג, אף מודל לא דולג.
> - **מחירים:** הצעות מחיר חינמיות (`estimate_*_cost`) באותו יום. המחירים משתנים, לכן לפני כל הרצה בתשלום מבקשים הצעת מחיר מחדש.
> - **שימוש:** בתחילת כל פרויקט עוברים על הטבלה. אם `models_explore list` מחזיר מודל שלא מופיע כאן, קוראים לו `get` ומוסיפים אותו לטבלה.

---

## 0. בחירה מהירה (TL;DR)

| מה רוצים | הבחירה הראשונה | למה |
|---|---|---|
| סצנה קולנועית ריאליסטית, גמר באיכות הכי גבוהה | **Seedance 2.5** (`seedance_2_5`) | רזולוציה עד 4K. אורך 4–30 שניות. עד 30 תמונות רפרנס, 10 סרטונים ו-10 קטעי אודיו. אפשר להתחיל בטיוטה ולהעביר אותה לגמר. |
| "במאי" אוטומטי עם שליטה במצלמה, תאורה, ז'אנר ותקופה | **Cinema Studio 4.0** | כותב את הבימוי בעצמו. רזולוציה עד 1080p, והוא בין היקרים ביותר (16 לשנייה, כמו Seedance 2.5 ב-1080p). |
| דרמה עם דיאלוג, טייק ארוך (עד 45 שניות) והרבה דמויות | **Happy Wan Prime** | הטייק הארוך בקטלוג. עד 50 תמונות רפרנס וסאונד מובנה. זה המנוע של `/short-drama` הרשמי. |
| אנימה (סרטון קצר או סדרה עם קאסט קבוע) | **Anime Studio** (`animation_studio_video`) | כלי ייעודי: 31 סגנונות, 3–45 שניות, עד 1080p, קאסט עקבי בין פרקים. 25 קרדיט ל-10 שניות ב-1080p (הצעת מחיר 2026-12-20). |
| טייק ארוך מאוד (עד 45 שניות) עם מולטי-שוט, או טיוטה זולה | **Kling 4.5 Preview** (`kling_4_5_preview`) | 3–45 שניות, טיוטה ב-480p (10 קרדיט ל-10 שניות) ואז גמר ב-1080p. חזק באנימה ובפעולה, חלש יותר בריאליזם. בלי 4K ובלי עריכת וידאו. נבחר רק כשמבקשים או לאנימה מטקסט. |
| איטרציה זולה ומהירה | **Seedance 2.5 Flash** או **Kling 4.0 Flash** | 480p–720p. Kling 4.0 Flash עולה 1.5 קרדיט לשנייה. |
| וידאו עם אודיו בתקציב נמוך | **MAGI-2** | 1080p קבוע, 2.5 קרדיט לשנייה, איטי. |
| המשך של טייק קיים | **Seedance 2.5** `video_extension`, **Happy Wan** `video_extend` או **Gemini Omni Flash 1.2** `extend` | |
| תיקון אלמנט אחד בטייק טוב | **Seedance 2.5** `video_edit` (באתר 480p–720p), **Kling 4.0** `video-edit` או **Editing Room Edit** | |
| דמות שמדברת למצלמה | **Higgsfield Intone** | |
| להעביר תנועה מסרטון לדמות שלך | **Genjutsu** (`hf_mult_motion_control`) | |
| להחליף אנשים בסרטון | **Higgsfield Isekai** (`cameo`) | רק בהסכמת המצולמים. |
| תמונה כללית: מוצר, עריכה, טקסט מדויק או עיצוב | **GPT Image 2.6** (`gpt_image_2_6`, ברירת המחדל) | |
| בן אדם פוטוריאליסטי חדש מטקסט | **Soul 2.0** (`soul_2`) | 0.12 קרדיט לתמונה (2k, 3:4; `credits` בהצעת המחיר מעוגל ל-1). |
| דף דמות (character sheet), או עריכה שמשאירה את כל השאר זהה | **Seedream 5.5** | |
| לוגו, אייקון או וקטור | **Recraft V4.1** או **Ideogram Vector** | |
| רזולוציה 8K, שקיפות או מסכה | **Nano Banana 3** | |

---

## 1. Happy Wan ו-Happy Wan Prime (ניתוח מעמיק)

**ספק:** Falcon. **מזהים:** `happy_wan`, `happy_wan_prime`.

### מה יש בשניהם (הפרמטרים זהים לגמרי)

**מצבים (`mode`):**
- `generate`: יצירה מטקסט, מפריימים או מרפרנסים.
- `video_edit`: עריכה של סרטון אחד.
- `video_extend`: המשך של סרטון.

**אורך:** 2 עד **45 שניות**, במספרים שלמים. זה הטייק היחיד בקטלוג שעובר את 30 השניות. בעריכה האורך נקבע לפי אורך סרטון המקור.

**רזולוציה:** 480p, 720p או 1080p (ברירת המחדל 720p). אין 4K ואין מצב טיוטה.

**אודיו:** `generate_audio` מופעל כברירת מחדל, כך שדיבור, אפקטים ואווירה נוצרים יחד עם הווידאו.

**יחסי מסך:** auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16.

**מדיה:**

| תפקיד | מגבלה |
|---|---|
| `image_references` | עד **50** תמונות. זה המספר הגבוה ביותר מכל מודלי הווידאו. |
| `video_references` | עד 10 סרטונים, עד 45 שניות במצטבר. עריכה דורשת סרטון אחד בדיוק. בהמשך טייק הסרטון הראשון הוא זה שממשיכים, והשאר משמשים רפרנס. |
| `audio_references` | עד 10 קטעים, כל אחד באורך 2 עד 45 שניות. |
| `start_image` | **אי אפשר לשלב עם רפרנסים.** |
| `end_image` | אפשר לבד או יחד עם `start_image`, אבל לא עם רפרנסים. |

### Happy Wan לעומת Prime

| | Happy Wan | Happy Wan Prime |
|---|---|---|
| מחיר ל-10 שניות ב-1080p | **40 קרדיט** (4 קרדיט לשנייה) | **65 קרדיט** (6.5 קרדיט לשנייה) |
| מחיר לשנייה ב-480p / 720p | (לא נבדק) | 1.5 / 3 |
| הדרגה | הרגילה | Prime, הדרגה העליונה של אותו מנוע |
| שימוש רשמי | | המנוע הנעול של workflow `/short-drama` |

### למה Happy Wan הכי טוב, ומתי
1. **טייק אחד ארוך שבתוכו כמה שוטים** (עד 45 שניות). סצנת דיאלוג שלמה במקום אחד נשארת בתוך טייק אחד, בלי חיבורים ובלי סטייה בין טייקים.
2. **הרבה דמויות, תלבושות ולוקיישנים** בזכות 50 תמונות רפרנס. מתאים לפרק של דרמה עם עד 8 דמויות, 4 לוקיישנים ו-4 אביזרים.
3. **דיבור מובנה בסנכרון שפתיים** בלי קובצי קול. הקול נשמר עקבי רק בזכות "כרטיס קול" מילולי, שחוזר מילה במילה בכל קליפ.
4. **יצירה, עריכה והמשך במנוע אחד.** ממשיכים סצנה בלי להחליף מנוע ובלי לאבד את הלוק.
5. **מחיר:** ב-1080p, Prime זול בכ-59% מ-Seedance 2.5 (6.5 לעומת 16 קרדיט לשנייה). הגרסה הרגילה זולה ב-75%.

### מתי לבחור בגרסה הרגילה ומתי ב-Prime
- **Prime:** גמר, דרמה, דמויות שחייבות להישאר עקביות וכל קליפ שהולך לפרסום. ברירת המחדל של ה-workflow הרשמי.
- **הגרסה הרגילה:** בדיקת בלוקינג ותזמון של סצנה ארוכה, וריאציות זולות ותוכן שהתקציב בו קודם לאיכות.

### מתי Happy Wan לא מתאים
- כשצריך **4K** או מעבר מטיוטה לגמר: עוברים ל-Seedance 2.5.
- כשצריך **פריים פתיחה מדויק יחד עם רפרנסים**: זה לא אפשרי. יש שתי דרכים לעקוף את זה:
  - לוותר על `start_image` ולתאר את הפריים במילים יחד עם הרפרנסים.
  - לעבור ל-Seedance 2.5.
- כשצריך **שליטת מצלמה "במאית"**: Cinema Studio 4.0.

### כללי פרומפט ל-Happy Wan (מתוך `/short-drama`)
- **שפה ואורך:** הפרומפט כתוב באנגלית. עד 20,000 תווים, ובפועל מכוונים לכ-13,300.
- **הפניה לתמונות:** "image reference N". לא משתמשים בתגיות `@`.
- **סדר החלקים** (12 חלקים):
  1. שורת סאונד: `STRICT RULE: Absolutely no music, only diegetic sounds.`
  2. שורת סטייל ומשפט תאורה. המשפט זהה בכל הקליפים של אותה סצנה.
  3. שורת עדשה: rule of thirds, אנמורפי עדין, גרעין 35 מ"מ.
  4. שורות רפרנס: `Image reference N (kind Name): ... 100% as in the reference.` ואחריהן `Continuity:`. לא מתארים שוב את מה שכבר נראה בתמונה.
  5. `In frame only: …`, ומיקומים לפי צד המסך ועומק. מסיימים ב-`Eyelines never at the camera.`
  6. מצב פתיחה: עמידה ומרחקים.
  7. תקציב דיבור לכל דמות: כמה פעמים היא מדברת ובאיזה חלון זמן.
  8. משפטי כוונה, עד 30 מילים.
  9. שורת קצב.
  10. שורות שוט: `S1 0.0-2.5s · size, camera, height, movement · action`.
  11. בלוק Audio: רק מילים בתוך מירכאות נאמרות בקול. כל שורת דיבור כוללת טווח זמן, מי מדבר ואל מי, ואת הקול.
  12. הגבלות: בלי מוזיקה, בלי אפקטים מלאכותיים (whoosh, boom וכדומה) ורק סאונד דייגטי.
- **קצב דיבור:** בערך 3 מילים לשנייה, ובסצנה סוערת עד 3.5. משאירים 2 שניות שקטות בסוף הקליפ. אם נשארות שניות פנויות, המודל ממלא אותן במילים שהוא ממציא.
- **מצלמה:** אף פעם לא זום. בפורמט 9:16 לא עושים פאן, טראק הצידה או קשת.
- **המשך סצנה:** מצב `generate`, כשהקליפ הקודם הוא הסרטון הראשון ב-`video_references`. השרשרת מוגבלת לשני קליפים. לא משתמשים ב-start frame או end frame.
- **רשימת המצב המלאה:** `workflows/short-drama.md`, בסעיף "Clip directing rules".

---

## 2. משפחת GPT Image (ניתוח מעמיק, עם דגש על GPT Image 2)

### טבלת השוואה

| | **GPT Image 2** (`gpt_image_2`) | **GPT Image 2.5** (`gpt_image_2_5`) | **GPT Image 2.6 Sunburst** (`gpt_image_2_6` = `auto`) | **GPT Image 2.6 Flare** (`gpt_image_2_6_flare`) |
|---|---|---|---|---|
| רזולוציה | 1k / 2k / 4k | 1k / 2k / 4k | 1k / 2k / 4k | 1k / 2k / 4k |
| איכות (`quality`) | low / medium / high (ברירת מחדל: low) | low עד max | auto, low עד **max** (ברירת מחדל: medium) | auto, low עד max (ברירת מחדל: low) |
| תמונות רפרנס | **1** (תפקיד `image`) | 16 | **16** (`image_references`) | 16 |
| רקע שקוף / GIF / SVG | לא | חלקי | **כן**: GIF עד 64 פריימים, SVG, שקיפות | כן |
| כמה תמונות בבקשה אחת (`batch_size`) | 1 | | 1–4 | 1–4 |
| יחסי מסך | 8 | 12 | 15, כולל 27:16, 9:8, 4:5 | 15 |
| זכאי ל-Unlimited | **כן** | כן | כן | לא |
| מחיר (2k, high) | **7 קרדיט** | | **2 קרדיט** (4k max: 12) | 2.25 קרדיט |

### למה GPT Image 2 חשוב, ומתי לבחור בו
- **רינדור טקסט וטיפוגרפיה מדויקים,** יחד עם פוטוריאליזם. אלה התגיות שלו בקטלוג (text-rendering, typography, photorealistic, 4k). מתאים לפוסטרים, כותרות, שלטים בתוך פריים ואריזות עם טקסט קריא.
- **זכאי ל-Unlimited** (`supports_unlim`). אם יש לך בתוכנית יצירות ללא הגבלה שחלות עליו, תמונה בו לא עולה קרדיטים, ואז הוא הבחירה המשתלמת. **לפי הבלוג הרשמי (12.2026), Unlimited חל רק בעבודה באתר higgsfield.ai, לא דרך MCP או CLI.** לכן בהפקה ישירה דרך ה-MCP בודקים את הצעת המחיר בפועל לפני שמניחים שזה חינם. אם אין, הוא יקר פי 3.5 מ-2.6 באותן הגדרות.
- **רפרנס אחד בלבד.** הוא טוב ליצירה מטקסט ולעריכה של תמונה אחת, ופחות טוב להרכבה של כמה רפרנסים יחד, כמו פנים, תלבושת ולוקיישן. לזה מתאים יותר 2.6.
- **ברירת המחדל שלו היא `quality: low`.** תמיד מגדירים במפורש `quality: high`, אחרת התוצאה יוצאת חלשה.
- **המלצה:**
  - מתחילים ב-GPT Image 2 כשיש Unlimited שחל עליו.
  - בוחרים בו גם כשהפרויקט כבר נבנה עליו וצריך להמשיך באותו לוק.
  - מכל סיבה אחרת עוברים ל-GPT Image 2.6 Sunburst: זול יותר, מקבל 16 רפרנסים, תומך בשקיפות, GIF ו-SVG, ומגיע לאיכות max.

### Sunburst או Flare
- **Sunburst** (`gpt_image_2_6`) נאמן לזהות. מתאים לפוטוריאליזם, מוצרים, דפי דמות ריאליסטיים (16:9, 2K), לוחות סטוריבורד ופריימים לשוטים.
- **Flare** (`gpt_image_2_6_flare`) נאמן לסטייל. בבדיקה של Katana מ-13.10.2026, Flare נתן את ההיצמדות הטובה ביותר לסטייל ואת החזרתיות הגבוהה ביותר (3 מתוך 3), וגם כיבד נעילת טקסט. מתאים ללוק מסוגנן: אנימה, קומיקס או ציור.
- **GPT Image 2.5** כולל את שתי הגרסאות (Flare ו-Sunburst), אבל הוא דור קודם. בוחרים בו רק להמשכיות עם פרויקט ישן.

---

## 3. כל מודלי הווידאו (71)

> **Seedance 2.0 ו-2.0 Mini לא בשימוש.** הם עדיין בקטלוג, אבל הסקיל עובד רק עם Seedance 2.5 (ו-2.5 Flash לבדיקות זולות).

מחירים: קרדיט לשנייה, לפי הצעת מחיר מ-13.12.2026 על קליפ של 10 שניות (ב-Veo: 8 שניות).

### 3.1 מנועי יצירה מובילים

| מודל (מזהה) | למה הוא הכי טוב | מפרט עיקרי | מחיר |
|---|---|---|---|
| **Seedance 2.5** (`seedance_2_5` = `auto`) | המנוע הכללי הטוב ביותר לגמר. הוא היחיד שמשלב 4K, מעבר מטיוטה לגמר, עריכה והמשך טייק, כולם במנוע אחד. | 4–30 שניות; 480p–4K; עד 30 תמונות רפרנס, 10 סרטונים ו-10 קטעי אודיו; `bitrate_mode: high`; 24fps | 28 ב-4K, 16 ב-1080p, 7 ב-720p, 3 ב-480p (10 שניות, 16:9) |
| **Seedance 2.5 Draft** (במצב `draft: true`) | טיוטה ב-480p שאפשר להעביר לגמר תוך 7 ימים בלי ליצור מחדש (`draft_job_id`) | | הטיוטה והגמר יחד עולים בערך פי 1.19 מהרצה ישירה (3 + 16 לעומת 16 קרדיט לשנייה), ולכן זה משתלם רק כשמשווים כמה טיוטות |
| **Seedance 2.5 Edit** (`mode: video_edit`) | תיקון אלמנט אחד בטייק בלי ליצור אותו מחדש | **באתר 480p–720p**, ומקור עד 20 שניות עדיף | |
| **Seedance 2.6** (`seedance_2_6`) | הדור הבא של Seedance, **רק כשמבקשים אותו במפורש** (ברירת המחדל נשארת 2.5). אותם מצבים ומגבלות כמו 2.5 (4–30 שניות, עד 4K, עד 50 רפרנסים). לפי ByteDance: עקיבה טובה יותר אחרי פרומפט עם כמה פעולות ותנועות מצלמה, ותנועה יציבה יותר. לא נבדק על ידנו | 4–30 שניות; 720p–4K | 7 ב-720p, 16 ב-1080p, 28 ב-4K (הצעת מחיר 2026-12-20) |
| **Seedance 2.6 Flash** (`seedance_2_6_flash`) | גרסה מהירה וזולה של 2.6, כולל edit ו-extension | 720p–1080p; עד 20 רפרנסים | 3 ב-1080p |
| **Kling 4.5 Preview** (`kling_4_5_preview`) | טייק עד 45 שניות עם מולטי-שוט וסאונד מובנה, וטיוטת 480p. רפרנסים כתמונות בלבד (עד 6 לפי ה-changelog, עד 10 לפי הבלוג, והסכמה החיה קובעת), בלי וידאו ובלי עריכה | 3–45 שניות; 480p או 1080p | 2.5 ב-1080p, 1 בטיוטה |
| **Muse Video 2** (`muse_video_2_0`, Meta) | משחק ודיאלוג טבעיים, 720p, סאונד תמיד. חלש בפעולה ובאובייקטים. מצבי generate / edit / extend | 4–30 שניות; 720p | 1 בלבד בזמן המבצע (עד 2026-12-22) |
| **Anime Studio** (`animation_studio_video`) | כלי אנימה עם קאסט, מקומות ואביזרים קבועים (`animation_studio_image/location/prop`) | 3–45 שניות; 480p–1080p; 8–24 fps | 2.5 ב-1080p |
| **Seedance 2.5 Flash** (`seedance_2_5_flash`) | Seedance זול ומהיר: אותם מצבים, כולל edit ו-extension | 480p–720p; 4–30 שניות; עד 10 תמונות, 5 סרטונים ו-5 קטעי אודיו | 5 ב-720p |
| **Seedance 2.5 Flash Edit** | העריכה הזולה ביותר במשפחת Seedance | 480p–720p | |
| **Cinema Studio 4.0** (`cinematic_studio_video_4_0`) | "במאי" אוטומטי: שליטה במצלמה, תאורה, קצב, ז'אנר, תקופה וצבע. **מזהי המצלמה (`camera_model_id`) והז'אנר (`genre_id`) לא מפורסמים, אסור להמציא אותם.** | 4–30 שניות; עד 1080p; edit ו-extension | **16 ב-1080p** (יחד עם Seedance 2.5 ב-1080p, היקרים ביותר) |
| **Cinema Studio 3.5** (`cinematic_studio_video_3_5`) | `camera_style` עם 9 סגנונות (one_take, epic_scale, documentary_snap ועוד), ז'אנר ומולטי-שוט | עד 1080p. חובה לשלוח `prompt_language: "en"` | |
| **Cinema Studio 3.0** (`cinematic_studio_3_0`) | הגרסה הקולנועית הקודמת: 4K וז'אנר | 480p–4K | |
| **Cinema Studio Video v2 / v1** (`cinematic_studio_video_v2`, `cinematic_studio_video`) | v2: מצלמה וצבע מעודנים, 7 ז'אנרים (כולל western ו-suspense), מולטי-שוט, מצבי pro ו-std. v1: קומפוזיציות דרמטיות וסלואו-מושן, 5 או 10 שניות. דור קודם, רק להמשכיות. | | |
| **Kling 4.0** (`kling4_0`) | קיפריימים מסודרים, עריכת וידאו, 4K ו-HDR. מקבל גם תוכן כמו אש וקרבות ש-FLUX חוסם. | 3–30 שניות; 720p–4K; 10 תמונות ו-5 סרטונים | 3.75 ב-1080p |
| **Kling 4.0 Flash** (`kling_4_0_flash`) | **מנוע הבלוקינג הזול ביותר** שעדיין איכותי | 720p; 3–20 שניות | **1.5** |
| **Gemini Omni Flash 1.2** (`gemini_omni_flash_1_2`) | אודיו מובנה של Google, 4K, ו**המשך קליפ (`extend`)** עם עריכה לפי תמונות רפרנס | 3–15 שניות; 360p–4K; 16:9 או 9:16 בלבד; 7 תמונות ו-3 סרטונים | 3.25 ב-1080p |
| **Gemini Omni Flash 1.2 Edit** (`mode: edit`) | עריכה ב-4K עם תמונות רפרנס | | |
| **Gemini Omni Flash 1.1** | הגרסה הקודמת, בלי extend | 3–10 שניות | |
| **Google Veo 3.1** (`veo3_1`) | ריאליזם קיצוני עם אודיו. מתאים לשוט "גיבור" קצר. | **רק 4, 6 או 8 שניות**; 16:9 או 9:16 | 4 |
| **Veo 3.1 Lite** (`veo3_1_lite`) | Veo זול לקליפים בכמות | 4, 6 או 8 שניות | |
| **Happy Wan Prime / Happy Wan** | ראו סעיף 1 | 2–45 שניות | 6.5 / 4 ב-1080p |
| **Wan 3.0 Prime** (`wan3_0_prime`) | כולל מצב "thinking": מתכנן לפני שהוא יוצר. ייחוס זהות, פריים ראשון ואחרון ואודיו מובנה. | עד 30 שניות; עד 1080p; 10 תמונות ו-5 סרטונים | 5.5 |
| **Wan 3.0** (`wan3_0`) | אותם יכולות, זול יותר | | 3 |
| **Wan 2.7 / Wan 2.6** (`wan2_7`, `wan2_6`) | 2.7: אודיו מסונכרן ודמות עקבית (2–15 שניות). 2.6: ניסיוני ומסוגנן. | | |
| **MAGI-2** (`magi_2`) | הזול ביותר עם אודיו מובנה ו-1080p | 4–30 שניות; 1080p קבוע; איטי | **2.5** |
| **MiniMax H3** (`minimax_h3`) | **2K** במחיר נמוך, קיפריימים ורפרנסים של תמונה, וידאו ואודיו | 4–15 שניות | **2** |
| **MiniMax H3 Max** | גרסה מהירה עם עד 12 רפרנסים מכל סוג | 480p או 768p | |
| **Minimax Hailuo** | פיזיקה טבעית ורגש בפנים | 6 או 10 שניות | |
| **FLUX 3 Video** (`flux_3_video`) | סטוריבורד בכמה פריימים, המשך וידאו ו-4K עם אודיו | 5–20 שניות; 720p–4K | 8 ב-1080p |
| **Grok Video 1.5** (`grok_video_v15`) | פיזיקה ותנועת מצלמה, רפרנס אודיו | 2–15 שניות; עד 1080p | 8 ב-1080p |
| **Grok Video 1.5 Lite / Grok Video** (`grok_video_v15_lite`, `grok_video`) | גרסה מהירה וזולה מפריים פתיחה | 1–15 שניות | |
| **Kling 3.0 Omni** (`kling_o3_image_reference`) | **מולטי-שוט** עם 7 תמונות רפרנס ו-4K | 3–15 שניות | |
| **Kling 3.0 Omni Frames** (`kling_o3_flf`) | מולטי-שוט מפריים ראשון ואחרון | 3–15 שניות | |
| **Kling 3.0 Turbo / Kling 3.0 / Kling 2.6** (`kling3_0_turbo`, `kling3_0`, `kling2_6`) | גרסאות קודמות מהירות: אנימציה מפריים פתיחה | | |
| **Happy Horse Video** | אנימציה פשוטה מפריים פתיחה | 3–15 שניות | |

### 3.2 מודלים ייעודיים של Higgsfield

| מודל | למה הוא הכי טוב |
|---|---|
| **Higgsfield Intone** (`intone`) | דמות שמדברת: 1–2 דמויות, 1–6 הקלטות קול, לבד מול המצלמה או בדיאלוג, בחדר מתוך תמונת לוקיישן. עד 1080p. |
| **Genjutsu** (`hf_mult_motion_control`) | העברת תנועה: סרטון אחד מניע עד 49 דמויות מתמונות. |
| **Genjutsu Lite** (`_flash`) | אותו דבר, עד 15 שניות ו-10 תמונות. זול יותר. |
| **Genjutsu Objects Swap** (`hf_mult_replace_object`) | החלפת אובייקטים בסרטון של 4–30 שניות לפי עד 30 תמונות. גרסת Lite מגיעה עד 4K. |
| **Higgsfield Isekai** (`cameo`) | החלפת האנשים בסרטון באנשים מתמונות, תוך שמירה על התנועה, הפריים והסאונד. **רק בהסכמת המצולמים.** |
| **Ad Multiplier** / **Ad Multiplier Recreate** (`ad_multiplier_v2`) | שכפול מודעה לקהל, שפה, מוצר או שחקן אחרים, או החלפה של ה-hook או ה-CTA בלבד. |
| **Marketing Studio Video (V2)** / **Reference Video** (`marketing_studio_v2_video`, `marketing_studio_v2_reference2video`, `marketing_studio_video`) | מודעות מוצר ו-UGC בלחיצה, וגם שחזור סרטון רפרנס עם הדמות והמוצר שלך. |
| **Draw To Video** | ציור או סקיצה שהופכים לווידאו. |
| **Property Studio video** (`realtor_studio_*`) | נדל"ן בלבד, ורק בתוך ה-flow של Property Studio. |
| **Higgsfield Preset** | תבניות ויראליות ישנות. חדשות מפעילים דרך `get_presets` ואז `execute_preset`. |

### 3.3 עריכה ופוסט

| כלי | למה הוא הכי טוב |
|---|---|
| **Editing Room Edit** (`videoshop_edit`) | שינוי לפי פרומפט בקליפ של 0.5–30 שניות |
| **Editing Room Relight** | תאורה מחדש לפי מיקום אורות, מילים או תמונה |
| **Editing Room Camera Move** | צילום מחדש של קליפ עם תנועת מצלמה או זווית חדשה |
| **Editing Room Genjutsu** | החלפת אובייקט בקליפ |
| **Kling 3.0 Omni Edit** (`kling_video_edit`) | עריכה עם עד 4 תמונות רפרנס, ב-4K |
| **FLUX 3 Video Edit** | עריכה בטקסט על 15 השניות הראשונות, 1 קרדיט לשנייה (הצעת מחיר ל-10 שניות: 10) |
| **Kling 3.0 Motion Control** | העברת תנועה בדור של Kling 3 |
| **Reframe** | שינוי יחס מסך, למשל מ-16:9 ל-9:16 |
| **Topaz Hyperion 2.5** | המרה מ-SDR ל-HDR |
| **Topaz / Bytedance Video Upscale / Video Upscale** | הגדלת רזולוציה עד 4K. Bytedance גם מעלה את קצב הפריימים ל-24–60fps. |
| **FPS Boost** | מעלה את קצב הפריימים ל-16–120fps |
| **Video Deflicker** | מנקה הבהובים |
| **Sync Lipsync 3** (`sync_so`) | סנכרון שפתיים לאודיו חדש |
| **dubbing** | דיבוב, עם ElevenLabs או `seed_audio_1_5` |
| **voice_change** | החלפת קול |
| **Video Background Remover / Remove Background** (`sam_3_video`) | הסרת רקע מסרטון |
| **Depth Anything Video** | מפת עומק לקומפוזיטינג |

---

## 4. כל מודלי התמונה (59)

מחירים: קרדיט לתמונה, לפי הצעת מחיר מ-13.12.2026.

### 4.1 מודלים מובילים

| מודל (מזהה) | למה הוא הכי טוב | מפרט | מחיר |
|---|---|---|---|
| **GPT Image 2.6 Sunburst** (`auto` / `gpt_image_2_6`) | ברירת המחדל לכל תמונה: מוצר, עריכה, טקסט מדויק, עיצוב, GIF ו-SVG | עד 4K; איכות עד max; 16 רפרנסים | 2 (2k high), 12 (4k max) |
| **GPT Image 2.6 Flare** | נאמנות לסטייל: אנימה, קומיקס, ציור | | 2.25 |
| **GPT Image 2** | טיפוגרפיה ופוטוריאליזם. זכאי ל-Unlimited. (סעיף 2) | רפרנס 1 | 7 |
| **GPT Image 2.5** | דור קודם (Flare ו-Sunburst) | 16 רפרנסים | |
| **Higgsfield Soul 2.0** (`soul_2` / `soul_v2`) | **בן אדם פוטוריאליסטי חדש מטקסט**: משפיענים, אופנה, אדיטוריאל. לא לחפצים ולא לשמירת פנים מתמונת רפרנס. | 1.5k או 2k; 3:4 | **0.12** (2k; `credits` בהצעת המחיר מעוגל ל-1) |
| **Seedream 5.5** | **דף דמות**, ו**עריכה שמשאירה את כל השאר זהה**, כולל פנים בתמונה אמיתית. רקע שקוף. | 1k–4k; 10 רפרנסים | 1.5 (2k) |
| **Nano Banana 3** | **8K**, SVG, PNG או WebP שקוף, מסכה, רפרנסים של תמונה ושל וידאו | 14 תמונות ו-10 סרטונים | 2 (4k); 0.75 (2k) |
| **Nano Banana 2.1** | **דמות מצוירת או מאוירת חדשה**. לא לצילום ולא לטקסט מדויק. | עד 4K; מסכה; רפרנס וידאו | 2 (2k) |
| **Nano Banana Pro** | איכות גבוהה, טקסט ודיאגרמות | עד 4K | 2 (2k) |
| **Nano Banana 2 / 2 Lite / Nano Banana** (`nano_banana_2`, `nano_banana_2_lite`, `nano_banana`) | מהיר וזול | | |
| **Soul Cinema** (`soul_cinematic`) | **סטילס קולנועיים ופלייטים של לוקיישן** בלוק צילום אמיתי. (הערת שטח: הוא מכניס אנשים לפלייטים, ב-6 מתוך 8 ניסיונות.) | 1.5k או 2k | 0.12 (2k; `credits` בהצעת המחיר מעוגל ל-1) |
| **Cinema Studio Image 2.5 / Cinematic Studio Image** | סטילס קולנועיים עד 4K, עם בחירת מצלמה | | |
| **Soul Cast** | זהות דמות קולנועית עקבית | | |
| **Soul Location** | סביבות ולוקיישנים | | |
| **Seedream 5.0 Pro / Lite / Flash** (`seedream_v5_pro`, `seedream_v5_lite`, `seedream_5_0_flash`) | עריכה לפי הוראה עם "הבנה" חזותית, עד 2K. Flash הוא המהיר. | | |
| **Seedream 4.5** | עריכה מדויקת והמרות, 4K | | |
| **3D Jutsu Angles** | **זוויות חדשות של אותו לוקיישן או אותה סצנה** (מבוסס Seedream 5.0 Pro) | עד 2K | |
| **FLUX 3.1 Image** | **מיקום מדויק עם bounding boxes**, מסכה לעריכה מקומית ו-10 רפרנסים | עד 4K; מצבי fast או quality | 2 (2k, quality) |
| **FLUX 3 Image / FLUX.2 / Flux Kontext** | היצמדות לפרומפט, העברת סטייל (Kontext) | | |
| **FLUX.2 Pro Outpaint / Outpaint** | הרחבת התמונה מעבר לגבולות שלה | | |
| **Kling Image 4.0** | **עד 8K** עם elements ו-10 רפרנסים | 2k–8k | 2 (2k) |
| **Kling O1 Image** | פוטוריאליסטי עם יחסי מסך רחבים | | |
| **MiniMax H3 Image** | **16 רפרנסים** להרכבה, 4K | | |
| **Ideogram 4.6** | **טיפוגרפיה**, מסכה, 2K או 4K | | 3.25 (2k, high) |
| **Ideogram 4.6 Precise Edit** | עריכה ששומרת על הקנבס המקורי | | |
| **Ideogram 4.5** | הגרסה הקודמת. (הערת שטח: לא כיבד הוראת "no-text".) | | |
| **Ideogram Vector** | יצירת SVG, או המרת תמונה לווקטור | | |
| **Recraft V4.1** | **לוגו, אייקונים, וקטור ונכסי מותג**. לא לאנשים. | `model_type` מסוג vector או utility | |
| **Recraft V4 Styles** | יצירה בסטייל Recraft ששמרת | | |
| **Grok Image 2.0 / Grok Image** | אקספרסיבי עם ניגודיות גבוהה | | |
| **Z Image** | מהיר מאוד וזול, מסוגנן | | |
| **Image Auto** (`image_auto`) | בוחר מודל לבד לפי הכוונה בפרומפט | | |

### 4.2 שיווק, כלים ו-flows

| מודל | למה הוא הכי טוב |
|---|---|
| **Marketing Studio Product Shot** (`marketing_studio_2_image`) | צילומי מוצר, פוסטרים ומודעות למרקטפלייס |
| **DTC Ads** (`ms_image`) | מודעות DTC מבוססות ערכת מותג, עד 20 בבקשה אחת |
| **Marketing Studio Image** | מודעת מוצר בלחיצה |
| **Image Command** | פקודת Higgsfield מוכנה (למשל polish) על תמונה אחת |
| **Topaz / Topaz Generative / Bytedance Image Upscale** | הגדלה, עד 4K |
| **Image Background Remover** | הסרת רקע |
| **Image Decompose** | פירוק תמונה לשכבות |
| **Cinematic Studio Soul Cast / Soul Location / soul_cinema_studio / nano_banana_2_shots** (`cinematic_studio_soul_cast`, `cinematic_studio_soul_location`) | מודלים פנימיים של ה-studios |
| **Property Studio still / room picture** (`realtor_studio_still`, `realtor_studio_still_5_5`, `realtor_studio_render_still`) | נדל"ן בלבד, ורק בתוך ה-flow |

---

## 5. השוואת מחירים לשנייה (וידאו, 1080p, אלא אם צוין אחרת)

מחירים אומתו מול הצעות מחיר חיות ב-13.12.2026; מחירים משתנים — לפני כל ריצה מריצים estimate

| זול → יקר | קרדיט לשנייה |
|---|---|
| Kling 4.0 Flash (720p) | 1.5 |
| MiniMax H3 (2K) | 2 |
| MAGI-2 | 2.5 |
| Wan 3.0 | 3 |
| Gemini Omni Flash 1.2 | 3.25 |
| Kling 4.0 | 3.75 |
| Happy Wan · Veo 3.1 (8 שניות) | 4 |
| Kling 4.5 Preview (טיוטה 480p) | 1 |
| Kling 4.5 Preview (1080p) · Anime Studio (1080p) | 2.5 |
| Seedance 2.6 Flash (1080p) | 3 |
| Seedance 2.5 Flash (720p) | 5 |
| Wan 3.0 Prime | 5.5 |
| Happy Wan Prime | 6.5 |
| FLUX 3 Video · Grok Video 1.5 | 8 |
| Seedance 2.6 (1080p) · Seedance 2.5 · Cinema Studio 4.0 | 16 |
| Seedance 2.6 (4K) | 28 |
| Muse Video 2 | 1 (מבצע עד 2026-12-22, אחר כך יעלה, המחיר החדש לא אומת) |

**חשוב:** המחיר משקף את עלות ההרצה, לא את האיכות. בשביל הגמר בוחרים לפי סעיף 0, ובשביל איטרציות בוחרים את הזול שעומד במגבלות.

---

## נספח: אינדקס מזהים מלא (מהקטלוג החי, 13.12.2026)

את המזהה מעבירים ל-`model` ב-`generate_video` או ב-`generate_image`. ההסבר לכל מודל נמצא בסעיפים 3 ו-4, לפי השם.

### וידאו (71)
`auto` Seedance 2.5 · `seedance_2_5` Seedance 2.5 · `magi_2` MAGI-2 · `hf_mult_motion_control` Genjutsu · `hf_mult_motion_control_flash` Genjutsu Lite · `cinematic_studio_3_0` Cinema Studio Video 3.0 · `cinematic_studio_video` Cinema Studio Video · `cinematic_studio_video_v2` Cinema Studio Video · `marketing_studio_video` Marketing Studio · `higgsfield_preset` Higgsfield Preset · `flux_3_video` FLUX 3 Video · `flux_3_video_edit` FLUX 3 Video Edit · `grok_video_v15` Grok Video 1.5 · `grok_video_v15_lite` Grok Imagine Video 1.5 Lite · `video_background_remover` Video Background Remover · `voice_change` voice_change · `dubbing` dubbing · `sync_so` Sync Lipsync 3 · `minimax_hailuo` Minimax Hailuo · `minimax_h3` MiniMax H3 · `minimax_h3_max` MiniMax H3 Max · `wan2_6` Wan 2.6 Video · `seedance_2_0` Seedance 2.0 (לא בשימוש) · `seedance_2_0_mini` Seedance 2.0 Mini (לא בשימוש) · `seedance_2_5_flash` Seedance 2.5 Flash · `seedance_2_6` Seedance 2.6 · `seedance_2_6_flash` Seedance 2.6 Flash · `kling_4_5_preview` Kling 4.5 Preview · `muse_video_2_0` Muse Video 2 · `animation_studio_video` Anime Studio · `ad_multiplier` Ad Multiplier · `ad_multiplier_v2` Ad Multiplier Recreate · `cinematic_studio_video_4_0` Cinema Studio 4.0 · `draw_to_video` Draw To Video · `reframe` Reframe · `topaz_hyperion_2_5` Topaz Hyperion 2.5 · `topaz_video` Topaz · `bytedance_video_upscale` Bytedance Video Upscale · `video_upscale` Video Upscale · `video_deflicker` Video Deflicker · `kling2_6` Kling 2.6 Video · `kling3_0` Kling v3.0 · `kling3_0_turbo` Kling 3.0 Turbo · `kling4_0` Kling 4.0 · `kling_4_0_flash` Kling 4.0 Flash · `kling_o3_image_reference` Kling 3.0 Omni · `kling_o3_flf` Kling 3.0 Omni (Frames) · `kling_video_edit` Kling 3.0 Omni Edit · `happy_horse_video` Happy Horse Video · `hf_mult_replace_object` Genjutsu · `hf_mult_replace_object_flash` Genjutsu Lite · `intone` Higgsfield Intone · `kling3_0_motion_control` Kling 3.0 Motion Control · `grok_video` Grok Video · `gemini_omni_flash_1_1` Gemini Omni Flash 1.1 · `gemini_omni_flash_1_2` Gemini Omni Flash 1.2 · `cameo` Higgsfield Isekai · `wan2_7` Wan 2.7 · `wan3_0` Wan 3.0 · `wan3_0_prime` Wan 3.0 Prime · `happy_wan` Happy Wan · `happy_wan_prime` Happy Wan Prime · `veo3_1` Google Veo 3.1 · `veo3_1_lite` Google Veo 3.1 Lite · `depth_anything_video` Depth Anything Video · `sam_3_video` Remove Background · `fps_boost` FPS Boost · `cinematic_studio_video_3_5` Cinematic Studio Video 3.5 · `marketing_studio_v2_video` Marketing Studio Video · `marketing_studio_v2_reference2video` Marketing Studio Reference Video · `realtor_studio_video` Property Studio video · `realtor_studio_video_lite` Property Studio video · `videoshop_edit` Editing Room Edit · `videoshop_relight` Editing Room Relight · `videoshop_camera_move` Editing Room Camera Move · `videoshop_genjutsu` Editing Room Genjutsu · 

### תמונה (59)
`auto` GPT Image 2.6 · `gpt_image_2_6` GPT Image 2.6 · `gpt_image_2_6_flare` GPT Image 2.6 Flare · `nano_banana_2_1` Nano Banana 2.1 · `nano_banana_3` Nano Banana 3 · `soul_2` Higgsfield Soul 2.0 · `seedream_5_5` Seedream 5.5 · `recraft_v4_1` Recraft V4.1 · `soul_cinematic` Soul Cinema · `gpt_image_2` GPT Image 2 · `cinematic_studio_2_5` Cinema Studio Image 2.5 · `marketing_studio_image` Marketing Studio Image · `ms_image` DTC Ads · `image_auto` Auto · `soul_cast` Soul Cast · `soul_location` Soul Location · `soul_v2` Higgsfield Soul 2.0 · `z_image` Z Image · `nano_banana` Nano Banana · `nano_banana_pro` Nano Banana Pro · `nano_banana_2_shots` Nano Banana Pro · `nano_banana_2` Nano Banana 2 · `nano_banana_2_lite` Nano Banana 2 Lite · `seedream_v4_5` Seedream 4.5 · `flux_2` FLUX.2 · `flux_2_pro_outpaint` FLUX.2 Pro Outpaint · `flux_3_image` FLUX 3 Image · `flux_3_1_image` FLUX 3.1 Image · `flux_kontext` Flux Kontext · `kling_omni_image` Kling O1 Image · `kling_image_4_0` Kling Image 4.0 · `gpt_image_2_5` GPT Image 2.5 · `soul_cinema_studio` soul_cinema_studio · `seedream_v5_lite` Seedream 5.0 Lite · `seedream_5_0_flash` Seedream 5.0 Flash · `seedream_v5_pro` Seedream 5.0 Pro · `3d_jutsu_angles` 3D Jutsu Angles · `grok_image` Grok Image · `grok_image_2_0` Grok Image 2.0 · `ideogram_4_5` Ideogram 4.5 · `ideogram_4_6` Ideogram 4.6 · `ideogram_4_6_precise_edit` Ideogram 4.6 Precise Edit · `ideogram_vector` Ideogram Vector · `recraft_v4_styles` Recraft V4 Styles · `image_background_remover` Image Background Remover · `outpaint` Outpaint · `minimax_h3_image` MiniMax H3 Image · `topaz_image` Topaz · `topaz_image_generative` Topaz · `image_decompose` Image Decompose · `image_command` Image Command · `bytedance_image_upscale` Bytedance Image Upscale · `cinematic_studio_image` Cinematic Studio Image · `marketing_studio_2_image` Marketing Studio Product Shot · `cinematic_studio_soul_cast` Cinematic Studio Soul Cast · `cinematic_studio_soul_location` Cinematic Studio Soul Location · `realtor_studio_still` Property Studio still · `realtor_studio_still_5_5` Property Studio still · `realtor_studio_render_still` Property Studio room picture · 
