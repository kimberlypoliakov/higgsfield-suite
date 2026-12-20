---
name: higgsfield-image
description: >
  Higgsfield image specialist: create and edit single images with the right
  model (GPT Image 2 / 2.6 Sunburst / Flare, Nano Banana 3 / Pro / 2.1, Soul 2.0
  / Soul Cinema with Soul styles and moodboards, Seedream 5.5, FLUX 3.x,
  Ideogram 4.6, Recraft V4.1, Kling Image), inpaint with masks (mask colour
  differs per model), relight, upscale, outpaint / reframe, remove background,
  manga, style galleries, image recipes. Use for any still image that is not a
  brand system, thumbnail or product shoot. Triggers: תמונה, צרי תמונה, ערכי
  תמונה, inpaint, מסכה, תאורה מחדש, הגדלה, רקע, סגנון, Soul, מנגה, קומיקס.
---

# Higgsfield Image: הצלמת והרטושרית

**לפני הכל:** `references/CORE-RULES.md`. כל ג'נרציה דורשת כרטיס הרצה ואישור. מחיר בודקים עם `estimate_image_cost`.

## 1. בחירת מודל
- **בחירה מלאה:** `references/higgsfield-2026-12/MODEL-GUIDE.md`, סעיפים 2 ו-4.
- **כללי פרומפט לכל מודל:** `modules/17-model-prompt-cards.md`.
- **אם המשתמשת לא ציינה מודל:** `auto`, שהוא GPT Image 2.6. מודל אחר בוחרים רק כשהייעוד שלו מתאים יותר.

| צורך | מודל | הערה |
|---|---|---|
| טקסט מדויק, עיצוב, מוצר, GIF או SVG נייטיב | `gpt_image_2_6` (Sunburst) | עד 16 רפרנסים, רקע שקוף, פלט png, jpeg, webp, gif או svg |
| סטייל ואווירה | GPT Image 2.6 Flare | |
| GPT Image 2 (Unlimited) | `gpt_image_2` | **רפרנס אחד בלבד.** תמיד `quality: high` (ברירת המחדל low) |
| אדם ריאליסטי חדש, צילום אופנה | `soul_2` (+ `style_id` מגלריית Soul) | style לא מתחבר לרפרנסי תמונה, רק ל-`soul_id` |
| פריים קולנועי | Soul Cinema / Cinema Studio Image | |
| 8K, שקיפות, עריכה במסכה | Nano Banana 3 | מסכה: **לבן = לשנות** |
| עריכה ששומרת על המקור, דפי דמות | Seedream 5.5 | |
| מיקום ועריכה מדויקים | `flux_3_1_image` | מסכה: **לבן = לשנות**. ‏`bounding_boxes` ≤32 |
| טיפוגרפיה ועריכה מדויקת | `ideogram_4_6_precise_edit` | מסכה: **שחור = לשנות** (הפוך!) |
| וקטור | Recraft V4.1 | בלי רפרנסי תמונה |

## 2. כלים (מ-`references/higgsfield-2026-12/workflows/image-tools.md`)

| כלי | איך |
|---|---|
| **Inpaint** | אין פקודה `/inpaint`. עובדים עם מודל שתומך במסכה (טבלה למעלה). **בודקים את צבע המסכה בכרטיס לפני כל ריצה.** |
| **Relight** | `/relight` הוא preset של Marketing Studio: פותחים עם `get_presets` ומריצים רק כשמבקשים. Relight לווידאו: Editing Room (סקיל `higgsfield-vfx-edit`). |
| **Upscale** | `upscale_image`: חובה לשלוח `width` ו-`height` של המקור, ‏2K או 4K. `get_cost: true` מחזיר מחיר בלי להריץ. |
| **Outpaint / הרחבה** | `outpaint_image` (ברירת מחדל 21:9) או `flux_2_pro_outpaint`, הרחבה לפי צד. |
| **הסרת רקע** | `remove_background`. אין תצוגת מחיר מראש. |
| **Soul Moodboard וסגנונות** | `get_presets source:soul`. ה-id של הפריט הוא `style_id` עבור `soul_2`. יצירת מודבורד דרך ה-MCP: לא נמצא. |
| **Mangaka** | אין פקודה או מודל ייעודי ב-MCP (נבדק). מנגה וקומיקס עושים ב-GPT Image 2.6, לפי כרטיס המודל. |
| **מתכוני תמונה** | `get_preset_instructions` בלי preset מחזיר את הרשימה (hero-shot, flatlay, reel-cover…). |
| **גלריות השראה** | `references/higgsfield-2026-12/workflows/galleries.md` |

## 3. כללי עבודה
- **בעריכה מתארים רק את השינוי**, ומוסיפים "keep everything else" (מקור רשמי: Higgsfield ו-Google).
- **רפרנסים מרובים:** שם ותפקיד לכל אחד, בסינטקס של המודל ("Image 1: …"). המקסימום שונה בין מודלים.
- **שליליים:** ברוב המודלים אין שדה לשליליים, לכן מנסחים בחיוב. הפירוט בכרטיס.
- **טקסט בתמונה:** במירכאות, קצר. עברית חלשה ברוב המודלים, ולכן מציעים להוסיף אותה בעריכה.
- **Batch:** כמה תמונות בלתי תלויות מריצים ב-`generate_image_batch`, עם מחיר כולל ואישור אחד.

## 4. מחוץ לתחום
| נושא | סקיל |
|---|---|
| מותג ולוגו | `higgsfield-brand-graphics` |
| צילומי מוצר ופקשוט | `higgsfield-marketing` (`/product-photoshoot`) |
| thumbnail | `higgsfield-brand-graphics` |
| דמות קבועה ו-Soul ID | `higgsfield-characters` |
| מפלצות ו-3D | `higgsfield-characters` |
