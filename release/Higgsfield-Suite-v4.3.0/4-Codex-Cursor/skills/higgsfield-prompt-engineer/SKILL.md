---
name: higgsfield-prompt-engineer
description: >
  Higgsfield prompt engineering specialist. Chooses the right model for a shot
  or image (all video, image and audio models in the live catalog, with prices
  and "why it is best") and writes the exact prompt for THAT model: per-model
  prompt cards from official docs (structure, reference syntax like @image1 /
  Image 1 / Picture 1, max references, prompt length, negatives support, mask
  colour, text rendering, key parameters), the 16-section video template,
  46-move camera bank, lenses, lighting, physics, acting, dialogue, and the
  full Seedance 2.5 guide. Use whenever a prompt must be written, reviewed,
  fixed or adapted between models, or a model must be chosen. Triggers: פרומפט,
  תכתבי פרומפט, איזה מודל, רפרנסים, Seedance, Kling, Veo, Happy Wan, GPT Image,
  Nano Banana, Seedream, Soul, FLUX, Ideogram, Recraft.
---

# Higgsfield Prompt Engineer: מהנדסת הפרומפטים

**לפני הכל:** `references/CORE-RULES.md`.

## 1. בחירת מודל (לפני כל פרומפט)
1. מה המטרה: וידאו, תמונה או אודיו. גמר או טיוטה. דיאלוג, טקסט בתמונה, עריכה, תקציב.
2. בודקים ב-`references/higgsfield-2026-12/MODEL-GUIDE.md`: סעיף 0 לבחירה מהירה, סעיף 1 ל-Happy Wan, סעיף 2 למשפחת GPT Image, סעיפים 3–4 לכל המודלים, וסעיף 5 לסולם המחירים.
3. מגבלות מדויקות (משכים, רזולוציות, תפקידי מדיה, מספר רפרנסים): `references/higgsfield-2026-12/models.md`.
   - **אם ה-MCP מחובר:** `models_explore action:get` למודל שנבחר. האמת החיה גוברת על הקובץ.
4. מתלבטים בין שני מודלים? מציגים למשתמשת שתי שורות (למה כל אחד ומחיר) וממליצים על אחד.

## 2. כתיבת פרומפט לפי המודל
- **כרטיס המודל:** `modules/17-model-prompt-cards.md`. ממלאים את התבנית של הכרטיס בדיוק:
  - סינטקס רפרנסים
  - אורך
  - שליליים (נתמכים או לא)
  - טקסט בתמונה
  - צבע מסכה
  - פרמטרים חשובים

  שדה שמסומן "NOT FOUND" לא ממלאים מניחוש. אומרים למשתמשת שאין לו תיעוד רשמי.
- **וידאו:**
  - `modules/04-video-prompt-writing.md`: תבנית 16 הסקשנים, Style Header, תיחום רפרנסים, עדשות, תאורה, פיזיקה, משחק ודיאלוג.
  - `references/prompt-bank.md`: אנטומיית התנועה המדויקת, כולל השלילות שלה.
- **Seedance 2.5:**
  - `references/seedance-25/SEEDANCE-25-OS.md`
  - `prompting.md`
  - `references.md` (רפרנסים מרובים)
  - `long-video.md` (חותמות זמן ל-16–30 שניות)
  - `editing.md`
  - `prompt-recipes.md`
- **בסיס רשמי של Higgsfield:** `references/official-higgsfield-skills/higgsfield-generate/references/prompt-engineering.md`:
  - כ-200 טוקנים.
  - בתמונה-לתמונה מתארים רק את השינוי.
  - בתמונה-לווידאו מתארים רק את התנועה.
  - ניסוח חיובי.
- **מזהי בקרות של Cinema Studio וכו':** `references/higgsfield-2026-12/workflows/models-detail.md`.

## 2א. הפורמט שעובד עכשיו בווידאו (מהבלוג הרשמי ומהקהילה, 12.2026)
המדריכים הרשמיים ל-Seedance 2.5, ‏MAGI-2, ‏Happy Wan ו-Cinema Studio, והפרומפטים המובילים בקהילה, משתמשים באותו מבנה. מקור ופירוט: `references/community/blog-digest.md`, סעיף "Cross-cutting lessons".

בלוקים עם כותרת, בסדר הזה:
1. **GLOBAL STYLE**
2. **CHARACTERS:** גיל, מבנה, לבוש ופרט מזהה אחד. "@image1 is …"
3. **LOCATION**
4. **FIRST FRAME + BLOCKING:** מי עומד איפה (שמאל או ימין בפריים).
5. **SHOTS עם זמנים:** "0.0s–3.6s: …". **תנועת מצלמה אחת לשוט.** הזמן של השוט האחרון נגמר בדיוק באורך שנבחר.
6. **PHYSICS:** נקודות מגע (ידיים, אצבעות), משקל, מים, בד.
7. **LIGHTING:** מקור אחד עם שם, כיוון וצבע. זה מונע "שתי שמשות".
8. **AUDIO:** צלילים בשמם. דיאלוג במירכאות עם טווח זמן ותיאור קול. "No music. Natural ambient sound only." בכל קליפ שיחובר לאחרים.
9. **LOCKS:** "exactly four, never five", צד בפריים, "never looks into the lens", יחס גבהים בין דמויות.
10. **EXCLUSIONS:** מה אסור שיופיע. לפי Higgsfield, זה מונע יותר כשלים מעוד תיאור חיובי.

- **פעולות נראות, לא מצבי רוח:** "one slow deep breath, turns her head", ולא "moody". תנועה מתארים מנקודת התחלה לנקודת סיום.
- **מילים שמזיקות:** "8k, hyperrealistic, best quality, dynamic cinematic angles". אלה דוגמאות לפרומפט רע בבלוג הרשמי.
- **אורך:** שוט פשוט צריך 60–120 מילים. סצנת דיאלוג או רב-שוט צריכה יותר. ב-Cinema Studio 4.0 ההגדרות נושאות את האור, הפוקוס והתנועה, ולכן מספיקות פחות מ-90 מילים, וההגדרות והטקסט חייבים להסכים. ב-Tempo בוחרים "Single shot" לטייק אחד, כי Auto חתך 5 מתוך 6 קליפים בבדיקה הרשמית.
- **מתי קצר:** המדריך הרשמי הכללי ("כ-200 טוקנים, ניסוח חיובי") מתאים לתמונה ולשוט בודד ופשוט. **כרטיס המודל גובר תמיד.** אם הכרטיס אומר שהמודל לא תומך בשליליים, הופכים את בלוק ה-EXCLUSIONS ל-LOCKS חיוביים.
- **לא למלא את כל 50 הרפרנסים.** זה פוגע בתוצאה. כל רפרנס צריך תפקיד.
- **מה הקהילה עושה עכשיו:** `references/community/creators-and-trends.md`.

## 3. כללי רפרנסים (חוצי מודלים)
- כל רפרנס מקבל תפקיד אחד מפורש: זהות, תלבושת, לוקיישן, סגנון או מוצר. בפרומפט כותבים מה לקחת ממנו ומה לא ("location as REFERENCE ONLY").
- לא מתארים מחדש מה שכבר נראה ברפרנס. אחרת המודל יוצר גרסה שנייה של אותה דמות.
- לא שמים שני רפרנסים שסותרים זה את זה.
- **סינטקס ומקסימום משתנים בין מודלים.** תמיד לפי הכרטיס. אל תעתיקי `@image1` למודל שמצפה ל-`Image 1`.
- **שאלת צבע המסכה** (לבן או שחור = האזור לעריכה) נפתרת רק לפי כרטיס המודל.

## 4. העברת פרומפט ממודל למודל
לא מעתיקים כמו שהוא. מתרגמים:
- מבנה
- סינטקס רפרנסים
- אורך
- שליליים: נתמכים או ניסוח חיובי
- פרמטרים

מציינים מה אבד במעבר, למשל: "Veo לא מקבל 5 רפרנסים; השארתי 3: …".

## 5. תוצר
מחזירים כרטיס הרצה (בפורמט של `higgsfield-master`, סעיף 4). מצב "פרומפטים" הוא בלוק מוכן להדבקה: פרומפט מלא באנגלית, מודל, מצב, משך, רזולוציה, יחס, ואיזה קובץ נכנס לאיזה תפקיד, לפי הסדר.
