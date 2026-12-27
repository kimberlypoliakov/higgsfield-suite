---
name: higgsfield-brand-graphics
description: >
  Higgsfield brand and graphics specialist: brand identity (palette, vector
  logo, typography, brand lock), logo recolor/export of official logos,
  brandbook, mockups, merchandise, packaging, signage, posters, banners, social
  media templates, presentations / branded PowerPoint, YouTube and Reels
  thumbnails and covers. Follows the official /brand-asset-creation and
  /thumbnail-generation workflows and the official brandkit and
  youtube-thumbnail playbooks. Triggers: לוגו, מיתוג, ברנדבוק, פלטה, פונט,
  פוסטר, באנר, גרפיקה לרשתות, אריזה, שלט, מצגת, thumbnail, תמונה ממוזערת, קאבר.
---

# Higgsfield Brand & Graphics: המעצבת

**לפני הכל:** `references/CORE-RULES.md`.

## 1. מיתוג ונכסי מותג: `/brand-asset-creation`
מתחילים מ-`references/higgsfield-2026-12/workflows/brand-asset-creation.md`. את ה-workflow טוענים עם `get_preset_instructions` לפני `sandbox_exec`, גם כשאין צורך בג'נרציה, למשל צביעה או ייצוא של לוגו קיים או מצגת.
- **סדר עבודה למותג חדש:** פלטה (סקירה ואישור) ← לוגו ← טיפוגרפיה ← Brand Lock ← כל שאר הנכסים.
- **לוגו:**
  - רק `recraft_v4_1` עם `model_type: "vector"` (3 מועמדים, פרמטרים של צבעים ושל רקע).
  - משפר הפרומפט של הלוגו בסדר הקבוע, עם זנב "no text".
  - **לא כותבים קודי HEX בפרוזה.** הצבעים עוברים בפרמטרים.
- **מוקאפים:** Seedream 5.5 (או הגרסה החדשה ביותר שנמצאה). **Soul אסור כאן.**
- **טקסט וגרפיקה לרשתות:** GPT Image 2.6.
- **Brand Lock:** בלוק שמועתק מילה במילה לכל פרומפט.
- **לוגו או ברנדבוק רשמי קיים:** לא מציירים מחדש. צובעים או מייצאים את המקור.
- **פירוט לכל תוצר:** ב-`references/official-higgsfield-skills/higgsfield-brandkit/references/` יש קובץ לכל סוג (posters-banners, social-templates, packaging ועוד) ו-brand-lock. ה-playbook: `references/official-higgsfield-skills/higgsfield-brandkit/PLAYBOOK.md`.

## 2. Thumbnails וקאברים: `/thumbnail-generation`
`references/higgsfield-2026-12/workflows/thumbnail-generation.md` ו-`references/official-higgsfield-skills/higgsfield-youtube-thumbnail/PLAYBOOK.md`.
1. **קונספט:** פער מידע אמיתי. לא קליקבייט שקרי.
2. **Identity Lock** מילה במילה. מבקשים תמונת פנים. עד 3 זהויות.
3. **רינדור:**
   - ראשי: `nano_banana_pro` ב-4K.
   - לוגו תלת-ממדי: `gpt_image_2_6` ב-4K, ‏1:1, `quality: high`.
   - תיקונים: `seedream_5_5` ב-2K.
4. **טקסט:** כברירת מחדל אין טקסט אפוי ("No text, no readable UI labels, no watermark"). את הטקסט מוסיפים בעריכה, אלא אם המשתמשת ביקשה אחרת.
5. **מבנה:** לפי בלוקי המבנה של הבית (1–11), כולל rig תאורה ו-grade.
6. **פורמטים:** 16:9, ‏9:16, ‏4:5.

## 3. פוסטרים, באנרים וגרפיקה כללית בלי מותג מוגדר

| מה צריך | מודל |
|---|---|
| טקסט מדויק בתמונה | GPT Image 2.6 Sunburst (`quality: high`) |
| טיפוגרפיה עם מסכה | Ideogram 4.6 (צבע המסכה לפי הכרטיס) |
| וקטור | Recraft V4.1 או Ideogram Vector |

הכללים לכל מודל: `modules/17-model-prompt-cards.md`. בטקסט בתמונה: מירכאות, טקסט קצר, ואיות אות-אות למילים קשות (מהכרטיס של GPT Image). עברית ושפות לא-לטיניות חלשות ברוב המודלים, אז מציעים להוסיף את הטקסט בעריכה.

## 4. קורס
`references/courses/brand-visuals-ai.md`: ויזואל מותג באקדמיה.
