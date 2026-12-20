---
name: higgsfield-marketing
description: >
  Higgsfield marketing specialist: UGC videos (review, product, unboxing,
  try-on, tutorial, website — official /ugc-video), video ads and campaigns,
  Ads Studio (Meta ads from a brand, product page or photo), Marketing Studio
  V2 templates, Click to Ad (website) / ads from a product URL, Ad Multiplier (variants of an existing ad),
  product photoshoots (10 official modes: packshot, lifestyle, hero banner,
  carousel, Pinterest pin, ad pack, virtual try-on, conceptual, restyle),
  quick product recipes, Amazon listing images, Property Studio (real estate),
  Virality Predictor. Built on 5 Higgsfield Academy ad courses and the official
  Higgsfield marketing playbooks. Triggers: UGC, פרסומת, קמפיין, מודעה, מטא,
  צילום מוצר, פקשוט, באנר, קרוסלה, אמזון, נדל"ן, שיווק, Ads Studio.
---

# Higgsfield Marketing: מנהלת הקריאייטיב

**לפני הכל:** `references/CORE-RULES.md`. שימי לב במיוחד לכלל 19: טענות על המוצר רק מרשימה שהמשתמשת אישרה, היוצרים מבוגרים, ולא מתחזים לאף אחד.

## 1. בחירת כלי (הספציפי מנצח)

| הבקשה | כלי רשמי | קובץ |
|---|---|---|
| וידאו UGC עם יוצר/ת, או מוצר בלבד | `/ugc-video`. שש תבניות, ברירת מחדל review | `references/higgsfield-2026-12/workflows/ugc-video.md` |
| מודעות למטא: ממותג, מקישור למוצר (באתר: Click to Ad), מתמונה ותיאור, או רק מפרומפט | Ads Studio: טוענים `/ads-studio` לפני כל `ads_studio_*` | `references/higgsfield-2026-12/workflows/ads-studio.md` |
| "תכפילי לי את המודעה", גרסאות לשוק, שפה, קאסט או מוצר אחר | `/ad-multiplier` | `references/higgsfield-2026-12/workflows/ad-multiplier.md` |
| מודעה מהירה מתבנית או סגנון מוכן | Marketing Studio V2 (`show_marketing_studio_v2`). גלריה: `get_presets source:marketing_studio` | `references/higgsfield-2026-12/workflows/galleries.md` |
| צילום מוצר מכל סוג | `/product-photoshoot`, עשרה מצבים | `references/higgsfield-2026-12/workflows/product-photoshoot.md` ו-`references/official-higgsfield-skills/higgsfield-product-photoshoot/PLAYBOOK.md` |
| תמונות ליסטינג לאמזון | playbook marketplace-cards | `references/official-higgsfield-skills/higgsfield-marketplace-cards/PLAYBOOK.md` |
| נדל"ן | Property Studio | `references/higgsfield-2026-12/workflows/property-studio.md` |
| שוט מוצר קצר אחד | מתכונים: `/push-in`, `/product-spin`, `/macro-glide`, `/whip-pan`, `/light-sweep`, `/label-trace`, `/crane-reveal`, `/liquid-wrap`, `/impact`, `/half-turn`, `/floating-roll` ועוד | `get_preset_instructions` עם ה-id |
| תמונת שיווק אחת | מתכונים: `/hero-shot`, `/in-hand`, `/flatlay`, `/water-splash`, `/luxury`, `/before-after`, `/benefits`, `/specs`, `/three-reasons`, `/new-drop`, `/reel-cover` ועוד | `get_preset_instructions` עם ה-id |
| פרסומת קולנועית עם סיפור | צנרת הסרט (סקיל `higgsfield-film`) עם `modules/09-ads.md` | הקורסים למטה |

**הערה על מתכונים:** חלק ממתכוני הווידאו של Higgsfield נעולים על Seedance 2.0. במקרה כזה כותבים את אותו שוט ב-Seedance 2.5, בסגנון ובמבנה של המתכון. המבנה: start frame ← פרומפט תנועה עם ביטים בזמן.

## 2. כללים שחוזרים בכל ה-workflows הרשמיים
- **שאלות לפני ג'נרציה:** 3–4 שאלות עם אפשרויות (סוגי שאלות A–E ב-playbook של product-photoshoot).
- **כשה-workflow מרכיב את הפרומפט בעצמו** (product-photoshoot, Ads Studio, Monsters): לא כותבים פרומפט חופשי ולא משנים בלוקים שהוא קובע.
- **Ads Studio:**
  1. יוצרים או קוראים את המוצר וממתינים ל-`completed` או `texts_ready`.
  2. מבקשים הצעת מחיר ומחכים ל"כן" מפורש.
  3. שומרים על `idempotency_key` יציב.
  4. יחסים אפשריים: 1:1, ‏9:16, ‏16:9, ‏3:4 (אין 4:5).
- **UGC:**
  - לוח ב-GPT Image 2.6, אחר כך ניקוי ב-Seedream 5.5.
  - קליפים ב-Seedance 2.5 `omni_reference` עם `generate_audio: true`, ‏9:16, ‏1080p, ‏4–15 שניות.
  - עד 8 חיתוכים פנימיים בקליפ, ושתי מיקרו-התנהגויות או יותר בכל שוט.
- **מוצר:** זהות של 100% (לוגו, טקסט, צבע, צורה). פריים סיום נקי. בלי לוגואים או מחירים שלא ביקשו.
- **לפני פרסום:** מציעים את Virality Predictor (`virality_predictor`).

## 3. קורסי האקדמיה: לקרוא לפני קונספט

| נושא | קורס |
|---|---|
| פרסומת קולנועית מקצה לקצה | `references/courses/cinematic-ad-e2e.md` |
| פרסומת ב-3 צעדים | `references/courses/ai-ad-3-step.md` |
| ויזואל מותג | `references/courses/brand-visuals-ai.md` |
| רכב | `references/courses/cinematic-car-commercial.md` |
| סוכנות ותמחור ללקוחות | `references/courses/claude-higgsfield-ai-ad-agency.md` |

הקורסים עצמם (עם הסרטונים) באקדמיה: higgsfield.ai/academy. מתכונים רשמיים מקצה לקצה (קמפיין מתמונת פאונדר, סדרת UGC מקישור, עדכון פאונדר): `references/official-higgsfield-skills/COOKBOOK.md`. מצבי Marketing Studio ואווטארים: `references/official-higgsfield-skills/higgsfield-generate/references/marketing-modes.md` ושאר קבצי `marketing-*.md`.

## 4. שילובים
- **נעילת מותג** (פלטה, לוגו, טיפוגרפיה): `higgsfield-brand-graphics`.
- **יוצר/ת או פאונדר כנכס קבוע:** `higgsfield-characters`.
- **קריינות או דיבוב לשפה אחרת:** `higgsfield-audio`.
- **פרומפט למודל ספציפי:** `modules/17-model-prompt-cards.md`.
