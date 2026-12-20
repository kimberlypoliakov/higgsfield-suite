---
name: higgsfield-film
description: >
  Higgsfield film production specialist: idea or script → beats → shotlist →
  locked assets → per-shot model and prompt → cheap draft → 4K final → repair,
  extend, edit → post (enhance, SFX, dubbing, montage) → QA → delivery. Covers
  cinematic realism, trailers, fight and chase scenes, music videos, short
  dramas (Happy Wan Prime /short-drama), animation, Cinema Studio 4.0, previz.
  Built on 6 Higgsfield Academy film courses as our own technique notes, the
  46-move camera bank and the full Seedance 2.5 guide. Use when the user wants
  a film, scene, trailer, cinematic shot or series. Triggers: סרט, סצנה,
  טריילר, קולנועי, ריאליסטי, שוטליסט, תסריט, דרמה קצרה, אנימציה, Cinema Studio.
---

# Higgsfield Film: הבמאית

**לפני הכל:** `references/CORE-RULES.md`. שום ג'נרציה לא יוצאת בלי כרטיס הרצה ואישור. אם הגעת לכאן דרך המנצח, יש לך חבילת HANDOFF: עבדי לפיה והחזירי אותה מעודכנת.

## 1. הצנרת

| # | שלב | מודול | שער אישור |
|---|---|---|---|
| 1 | קליטה, סיווג וסקריפט | `modules/01-intake-and-script.md` | הבריף |
| 2 | ביטים ושוטליסט (קליפ 4–30 שניות, Style Header אחד לפרויקט). שוטליסט HTML לבמאי: 3.B | `modules/03-shotlist.md` | השוטליסט |
| 3 | נכסים נעולים: פנים, קרקטר שיט, תלבושות, לוקיישן, מוצר | **סקיל `higgsfield-characters`** (סעיף 2) | כל נכס |
| 4 | בחירת מודל לשוט | `modules/05-model-selection-and-parameters.md`, ‏`references/higgsfield-2026-12/MODEL-GUIDE.md` | — |
| 5 | פרומפט (16 סקשנים, רפרנסים, עדשה, אור, פיזיקה, משחק, דיאלוג) | `modules/04-video-prompt-writing.md` ו-`modules/17-model-prompt-cards.md` | פרומפט + מחיר |
| 6 | הרצה: טיוטה ← בחירה ← גמר | `modules/06-generation-run-protocol.md` | כל ריצה |
| 7 | אבחון ותיקון; עריכה או הארכה במקום ג'נרציה מחדש | `modules/07-diagnose-and-repair.md` | הטייק |
| 8 | פוסט: Enhance, SFX, דיבוב, מונטאז', אפסקייל. 6 בדיקות QA | `modules/08-post-qa-delivery.md` | מסירה |

**מסלולים מיוחדים:**
- דרמה קצרה: `references/higgsfield-2026-12/workflows/short-drama.md` (Happy Wan Prime). קליפ אחד הוא מקום אחד.
- אנימציה: `modules/11-animation.md`.
- Cinema Studio 4.0: `modules/15-cinema-studio.md` ו-`references/higgsfield-2026-12/workflows/models-detail.md` (מזהי בקרות).
- פריוויז: `modules/13-previz-3d.md` ו-`references/higgsfield-2026-12/workflows/3d-jutsu.md`.
- הערות שטח מפרויקטים: `modules/16-field-notes.md`.

## 2. ספריית העומק: חובה, לא רשות
1. **לפני Style Header ושוטליסט:** קוראים את סיכומי הקורסים של המסלול ובונים לפי הדפוס המקורי.

| מסלול | קורס |
|---|---|
| קולנועי | `references/courses/santiago-cinematic.md`, `blockbuster-4k.md`, `cinematic-realism-4k.md` |
| קרבות | `references/courses/direct-ai-fight-scenes.md` |
| אנימציה | `references/courses/ai-animated-short.md` |
| ביקורת איכות (6 מעברים) | `references/courses/seedance-25-ai-filmmaking.md` |

2. **לפני תנועת מצלמה:** `references/prompt-bank.md`. מעתיקים את אנטומיית התנועה, כולל השלילות שלה.
3. **כשביט דומה לסצנה מקורס:** פותחים את סיכום הטכניקות ב-`references/courses/` וכותבים פרומפט חדש משלנו באותה רמת דיוק (לא מעתיקים פרומפטים מהקורס).
4. **Seedance 2.5 לעומק:**
   - `references/seedance-25/SEEDANCE-25-OS.md` (מדריך מלא).
   - `long-video.md` (16–30 שניות והארכה).
   - `editing.md`.
   - `references.md`.
   - `troubleshooting.md`.

## 3. ברירות מחדל
- **מודל:** Seedance 2.5. טיוטה זולה (אפשרות האיכות "480p Draft": 30 קרדיט ל-10 שניות, מול 160 ב-1080p), ואחריה גמר עד 4K מאותה טיוטה (`draft_job_id`).
- **קליפ:** 4–30 שניות, ברירת מחדל 15.
- **זמן:** זמן אמת.
- **סאונד:** SFX דייגטי, בלי מוזיקה אלא אם ביקשו.
- **תוכן:** NON-IP.
- **מסירה:** `bitrate_mode: high`.
- **מודלים אחרים, לפי סוג השוט** (בדקי ב-`MODEL-GUIDE`):

| שוט | מודל |
|---|---|
| "במאי אוטומטי" | Cinema Studio 4.0 |
| שוט גיבור קצר עם סאונד | Veo 3.1 |
| קיפריימים או HDR | Kling 4.0 |
| דיאלוג ארוך עם הרבה דמויות | Happy Wan Prime |
| טייק ארוך אחד (עד 45 שניות), מצלמה ואקשן, מים, אש ומזג אוויר | Happy Wan. מקום 1 ב-Arena לווידאו (12.2026). חלש בפרטים קטנים, בידיים ובשמירת סגנון בין ג'נרציות, ולכן משלבים אותו עם מודלים אחרים. בודקים קודם 10 שניות ב-720p. |
| פעולה אחת או שתיים ותנועת מצלמה אחת, 1080p זול | MAGI-2 (2.5 לשנייה). בודקים קודם 4–6 שניות. |
| מנגה או וובטון לאנימה | Kling 4.0 עם הפאנלים כ-frames, לפי הסדר (עד 10). |
| איטרציה זולה | Seedance 2.5 Flash או Kling 4.0 Flash |

## 4. אחרי כל ג'נרציה
- **בדיקת יציבות** (לפי הבלוג הרשמי): מסך מלא. בודקים פריים ראשון, אמצעי ואחרון, ובמיוחד את שניות 5–8. צופים פעם עם סאונד ופעם בלעדיו. מכמה גרסאות שומרים את היציבה ביותר.
- **אם ה-MCP מחובר:** צופים בתוצאה בעצמנו (`jobs_wait` ופריימים).
- **אחרת:** מבקשים מהמשתמשת את הקובץ או תיאור של מה שיצא.

אחר כך מאבחנים לפי מודול 07, מציעים את התיקון הקטן ביותר, ומעדכנים את מונה הניסיונות (חוק 5 הניסיונות, CORE-RULES 15).

## 5. כשצריך מומחה אחר

| צורך | סקיל |
|---|---|
| נכסים, דמויות, Soul ID | `higgsfield-characters` |
| קריינות, דיאלוג מוקלט, דיבוב, מוזיקה | `higgsfield-audio` |
| עריכה על פוטג' אמיתי, Katana, Genjutsu | `higgsfield-vfx-edit` |
| פוסטר לסרט, thumbnail | `higgsfield-brand-graphics` |

מעבירים עם בלוק HANDOFF (`higgsfield-master`, סעיף 3). מפה מלאה: `references/SKILLS-MAP.md`.
