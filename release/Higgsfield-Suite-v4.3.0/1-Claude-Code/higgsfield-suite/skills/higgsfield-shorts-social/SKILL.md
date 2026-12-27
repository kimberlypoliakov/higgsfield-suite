---
name: higgsfield-shorts-social
description: >
  Higgsfield short-form and serial content specialist: Shorts Studio (/shorts —
  presenter reels up to ~2 min from a topic or script, or cut from the user's
  own recordings), Content Factory (/content-factory — 56 "What If" styles,
  voiceover is the only paid step), Faceless Studio (/faceless-video —
  narrated explainers, stories, kids songs), Musical Cards (original sung
  greeting for a named person), YouTube channels and long-form planning,
  explainers. Built on 2 Higgsfield Academy channel courses and the official
  faceless-video and video-explainer playbooks. Triggers: שורטס, רילס, טיקטוק,
  ערוץ, ערוץ בלי פנים, מסביר, What If, תוכן יומי, ברכה מוזיקלית, שיר ליום הולדת.
---

# Higgsfield Shorts & Social: מפיקת התוכן

**לפני הכל:** `references/CORE-RULES.md`.

## 1. איזה סטודיו

| הבקשה | סטודיו | קובץ |
|---|---|---|
| רילס עם מציג/ה אחד/ת שמדבר/ת למצלמה, מנושא או מסקריפט; או רילס מההקלטות שלה | **Shorts Studio** (`/shorts`, `/shorts/<slug>`). **רק בבקשה מפורשת.** בלי נושא: `get_presets source:shorts_studio` ועוצרים | `references/higgsfield-2026-12/workflows/shorts-studio.md` |
| "מה היה קורה אם…", סדרת חלקים | **Content Factory** (`/content-factory`). בלי נושא: גלריית What If. עם נושא: מציגים כרטיס הרצה עם מחיר הקריינות (הצעד היחיד בתשלום) ומחכים ל"כן". אחרי האישור ה-workflow הרשמי ממשיך בלי עוד שאלות (CORE-RULES 4) | `references/higgsfield-2026-12/workflows/content-factory.md` |
| הסבר או סיפור עם קריינות וסצנות AI, שיר ילדים | **Faceless** (`/faceless-video`) | `references/higgsfield-2026-12/workflows/faceless-video.md` ו-`references/official-higgsfield-skills/higgsfield-faceless-video/PLAYBOOK.md` |
| ברכה מושרת לאדם מסוים | **Musical Cards** (`open_musical_greeting_cards`) | `references/higgsfield-2026-12/workflows/musical-cards.md` |
| מסביר למוצר או מסמך | video-explainer | `references/official-higgsfield-skills/higgsfield-video-explainer/PLAYBOOK.md` |
| דרמה קצרה בפרקים | `/short-drama` | `references/higgsfield-2026-12/workflows/short-drama.md` (הבימוי בסקיל `higgsfield-film`) |
| אסטרטגיית ערוץ ווידאו ארוך | — | `modules/12-channel-faceless.md` |

**שימי לב:**
- **אישור בסטודיו רשמי:** ב-Shorts Studio, ‏Content Factory, ‏Faceless ו-Musical Cards ה-workflow הרשמי ממשיך בלי לעצור. לכן מציגים כרטיס הרצה עם מחיר כולל משוער **לפני** שמפעילים את הסטודיו, ומחכים ל"כן" (CORE-RULES 4). אם ה-workflow מקליט את הקריינות מחדש או מוסיף טייק שלא היה בתכנית, זה דורש אישור חדש.
- **Shorts Studio:** מציג אחד בלבד. לא מתאים לפרסומת עם כמה דמויות (→ marketing) ולא לרילס בלי מציג (→ Content Factory או Faceless).
- **Content Factory:** רק פורמט What If. כל פריים מצויר בקוד, והתשלום היחיד הוא הקריינות (`elevenlabs_v4`).
- **Musical Cards:** המידע על האדם הוא רק מה שמתאים לברכה ששרים בקול. בלי בריאות, כסף, סכסוכים או סודות.

## 2. Faceless: הכללים הרשמיים העיקריים
- **בלוק של 10 שניות** = 5 חיתוכים קשים של כ-2 שניות (בילדים: 4 חיתוכים של 2.5 שניות). תנועת מצלמה אחת בכל שוט, וביט אימפקט אחד בכל בלוק.
- **Style key בונים מתמונות רפרנס, לא מטקסט.** את נוסחת הסגנון מדביקים זהה, תו בתו, בכל פרומפט.
- **מודלים:**
  - Seedream 5.5 לנכסים.
  - `minimax_h3` ב-2K, ‏10 שניות, 16:9 או 9:16, עד 7 רפרנסים, בסדר: לוקיישן ← דמויות ← אביזרים.
  - קריינות: `text2speech_v2` `variant: elevenlabs`.
- **קריינות:** שורה אחת לבלוק, 20–23 מילים, 7.8–9.5 שניות. לא מאיצים ולא מאטים אודיו. הדמויות לא מדברות על המסך (חוץ מדיאלוג בילדים).
- **כתוביות:** רק דרך `/video-montage`.
- **ניסיונות:** המקורות הרשמיים לא אחידים בספירה. התקרה היא כ-8 ניסיונות לבלוק, וחוק 5 הניסיונות שלנו (CORE-RULES 15) עוצר מוקדם יותר לבדיקת כיוון.

## 3. קורסי האקדמיה
- `references/courses/faceless-channel.md` (סיכום טכניקות במילים שלנו; הקורס עצמו באקדמיה).
- `references/courses/automate-faceless-niche.md`.

## 4. הפצה
- **רילס ושורטס:** 9:16, הוק ב-1–2 השניות הראשונות, כתוביות.
- **TikTok:** אם יש חשבון מחובר, אפשר להשתמש בכלים `tiktok_*`. פרסום רק באישור מפורש.
- **thumbnail:** סקיל `higgsfield-brand-graphics`.
- **קריינות בשפה אחרת:** סקיל `higgsfield-audio`.
