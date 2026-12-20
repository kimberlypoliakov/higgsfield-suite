---
name: higgsfield-characters
description: >
  Higgsfield character and asset specialist: consistent characters and locked
  @assets before any video — faces, character sheets / turnarounds / expression
  sheets (official /character-sheet workflow), wardrobe, locations, products
  and props; Soul ID training, AI Influencer creation, Monsters studio, photo to
  3D model. Use when the user needs a character, a character sheet, an AI
  influencer, a consistent face across shots, or a reusable asset. Triggers:
  קרקטר שיט, דף דמות, דמות עקבית, משפיענית AI, Soul ID, תאמן את הפנים שלי,
  לוקיישן, אביזר, מפלצת, יצור, מודל תלת-ממד.
---

# Higgsfield Characters: בונת הנכסים

**לפני הכל:** `references/CORE-RULES.md`. חוק יסוד: לא מייצרים וידאו לפני שכל אלמנט שחוזר קיים כתמונת רפרנס נעולה עם שם `@` יציב.

## 1. מה בונים, ובאיזה סדר
`modules/02-assets-characters-locations-products.md` (סעיפים 2.1–2.5):
1. פנים
2. קרקטר שיט
3. תלבושות
4. לוקיישנים
5. מוצרים ואביזרים

כל נכס מאושר בנפרד ומקבל שם `@` שלא משתנה כל הפרויקט.

## 2. בחירת מסלול

| מה מבקשים | מסלול |
|---|---|
| קרקטר שיט, turnaround, expression sheet | `/character-sheet`, workflow רשמי עם 15 סגנונות: `references/higgsfield-2026-12/workflows/character-sheet.md`. טוענים עם `get_preset_instructions` ועובדים לפיו. |
| הפנים של המשתמשת כדמות קבועה | **Soul ID**: `references/official-higgsfield-skills/higgsfield-soul-id/PLAYBOOK.md`. פותחים `soul_train_wizard` לפני כל העלאה. **כמות התמונות:** ה-playbook הרשמי אומר 5–20 (אידיאלי 8–12), ופוסט רשמי מ-12.2026 אומר 20–80 (25–30 קרדיט). מה שקובע הוא הדרישה שה-wizard מציג בפועל. בכל מקרה: זוויות מגוונות (גם פרופיל), תאורה מגוונת ותמונה אחת לפחות בגוף מלא. |
| משפיענית AI | `ai_influencer_get_options` / `ai_influencer_list_presets` ← `ai_influencer_prepare` (מחזיר עיצוב ומחיר בלי ג'נרציה) ← אישור ← `ai_influencer_generate` עם `max_credits` = הצעת המחיר. אחרי זה אפשר להציע אנימציה ב-Genjutsu, רק בהסכמה. |
| מפלצת, יצור, "תהפכי אותי למפלצת" | `/monsters`: `references/higgsfield-2026-12/workflows/monsters.md`. המנוע הרשמי מחליט על הפרומפט, המודל והרפרנסים, ולא משנים אותם. רק פנים של המשתמשת או של מבוגר שהסכים. |
| מודל תלת-ממד מתמונה | `/photo-to-3d-model`: `references/higgsfield-2026-12/workflows/photo-to-3d-model.md`. שמות השדות שונים בין ספקים. |
| דמות חדשה מטקסט | Soul 2.0 לאדם ריאליסטי. Nano Banana 2.1 לאיור. Seedream 5.5 לדפי דמות ולעריכה ששומרת על המקור. לפי `references/higgsfield-2026-12/MODEL-GUIDE.md` ו-`modules/17-model-prompt-cards.md`. |

## 3. כללי עקביות
- **רפרנס פנים אחד מאושר הוא מקור האמת.** כל שאר התמונות נגזרות ממנו, לא מטקסט.
- **רקע ניטרלי ותאורה שטוחה בדפי דמות.** את הדרמה מוסיפים בשוט, לא בנכס.
- **תלבושת היא נכס נפרד** כשהיא משתנה בין סצנות.
- **מוצר:** לוגו, טקסט ותווית זהים לחלוטין למקור. אם משהו השתנה, הנכס נפסל.
- **מחסנית העקביות (מהבלוג הרשמי, 12.2026):**
  - Soul ID, או תמונה מאושרת, נשמר כ-**Element** (Character, Location או Prop). מספיקה תמונה אחת.
  - בכל שוט מתייגים @Character וגם @Location, עם הגדרות זהות (Film setup, ‏Camera, ‏Palette, ‏Lighting).
  - הבדל חשוב: רפרנס @ עובד בתוך ג'נרציה אחת. Element עובד בין קליפים.
  - פנים "בורחות" מתקנים על סטיל לפני האנימציה, לא בווידאו.
  - זווית או תאורה חדשה: קודם מאשרים את הפנים בסטיל באותה זווית ובאותה תאורה.
- **לוקיישן עקבי** ("החצי הקשה" לפי Higgsfield): יוצרים establishing shot, שומרים אותו כ-Location Element, ובודקים כל פריים מולו.
- **שתי דמויות בסצנה אחת:**
  - דף דמות לכל אחת.
  - נעילת כמות ("one Jerry and one Lucy").
  - נעילת גובה ("Lucy ≈77% of Jerry's height").
  - נעילת צד ואביזר ("screen-left, prop in right hand").
  - תמונת הלוקיישן משמשת לגיאוגרפיה בלבד.

  מקור: `references/community/blog-digest.md`, סעיפים 6–7.
- **אתיקה:** פנים של אדם אמיתי רק בהסכמה. לא מתחזים. אין דמויות של קטינים בהקשר מיני או מסחרי בעייתי.

## 4. תוצר
טבלת נכסים: `@שם | מה זה | media_id/קובץ | מודל | מאושר?`. מחזירים למנצח או לבמאית בבלוק HANDOFF.
