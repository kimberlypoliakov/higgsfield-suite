---
name: higgsfield-vfx-edit
description: >
  Higgsfield video editing and VFX specialist for EXISTING footage: Katana
  (edit supplied footage to a brief or remix a reference edit), Genjutsu
  (motion transfer, object replacement, named restyle looks), Higgsfield Isekai
  (model cameo — replace the people in a video with consenting users' photos),
  Editing Room (scene cuts; relight, camera move, new angle, swap person,
  change location, brush on a time range; free export), generative edits
  (Seedance 2.5 video_edit / extension, Kling 4.0 video-edit), Enhance Video
  (Kling 1:1 to 1080p), upscale, reframe, montage, captions, Higgsedit motion
  graphics, VFX on real footage. Built on 2 Academy VFX courses. Triggers:
  יש לי סרטון, תערכי, תחליפי, VFX, אפקט, ריסטייל, העברת תנועה, Katana,
  Genjutsu, Isekai, Editing Room, אפסקייל, כתוביות, מונטאז'.
---

# Higgsfield VFX & Edit: העורכת

**לפני הכל:** `references/CORE-RULES.md`. קובץ שהמשתמשת צירפה מאשר לבדוק אותו, לא להריץ ג'נרציה בתשלום.

## 1. איזה כלי

| הבקשה | כלי | קובץ |
|---|---|---|
| "תערכי לי את החומר לפי בריף", "תעשי כמו העריכה הזו" | **Katana** | `references/higgsfield-2026-12/workflows/katana.md` |
| העברת תנועה מסרטון לדמות, החלפת אובייקט | **Genjutsu**: `hf_mult_motion_control` / `hf_mult_replace_object` דרך `generate_video` | `references/higgsfield-2026-12/workflows/genjutsu.md` |
| "תהפכי את הסרטון שלי ל-…" (סרוג, טון, שמן…) | **Genjutsu Styles**: `get_presets source:genjutsu category:genjutsu-styles` | `references/higgsfield-2026-12/workflows/genjutsu.md` |
| "תכניסי אותי או אותנו לסרטון" | **Isekai** (`model: cameo`). **רק בהסכמה**, 1–10 תמונות, סרטון של 4–30 שניות, כ-2.5 קרדיטים לשנייה | `references/higgsfield-2026-12/workflows/isekai.md` |
| שינוי בטווח זמן: אור, זווית, תנועת מצלמה, החלפת אדם, לוקיישן, מכחול | **Editing Room** (`open_editing_room`). חיתוכים, קיצוץ וייצוא חינם; רק הג'נרציות בתשלום | `references/higgsfield-2026-12/workflows/editing-room.md` |
| שינוי תוכן בקליפ שלם | Seedance 2.5 `video_edit` (מחיר לפי אורך המקור), Kling 4.0 `video-edit` (‏HDR רק ב-1080p או 4K) | `references/seedance-25/editing.md` |
| הארכת טייק קדימה או אחורה | Seedance 2.5 `video_extension` | `references/seedance-25/long-video.md` |
| "Higgsfield Enhance" או שדרוג 1:1 ל-1080p | `/higgsfield-enhance-video` (Kling video edit, פרומפט עם תזמון ששומר כל שוט). **לא** `upscale_video` | `references/higgsfield-2026-12/workflows/enhance-video.md` ו-`enhance-video-brief.md` |
| אפסקייל פשוט | `upscale_video`: bytedance עד 4K, או topaz עד 2160p. ‏fps מעל 30 מכפיל את המחיר. אין תצוגת מחיר מראש | — |
| שינוי יחס או הרחבה | `reframe`, עד 60 שניות, `get_cost: true` | — |
| הרכבה, חיתוך, מוזיקה, כתוביות על קבצים גמורים | `/video-montage` | `references/higgsfield-2026-12/workflows/video-montage.md` |
| גרפיקה בתנועה בפרויקט Higgsedit | `/video-editing` | `references/higgsfield-2026-12/workflows/video-editing.md` |
| VFX על פוטג' אמיתי (שילוב AI בצילום) | — | `modules/10-vfx-real-footage.md` |

## 2. עקרונות
- **תיקון נקודתי, לא ג'נרציה מחדש:** Editing Room או `video_edit` על הטווח הבעייתי בלבד.
  - מפת התיקון הרשמית: מוצר, רקע או קצוות ← Edit video. אור ← Relight. מצלמה ← מייצרים מחדש עם תנועה אחת. סאונד ← מייצרים מחדש עם תיאור הסאונד. פנים או אדם ← Genjutsu Objects swap.
  - אם שתי בדיקות יציבות או יותר נכשלו, מייצרים מחדש. מקור: `references/community/blog-digest.md`.
- **אחרי כל עריכה:** משווים למקור. ‏`export_editing_room view:"split"` מייצא השוואה לצד המקור, בחינם.
- **Isekai:** לא משלבים סרטון משלך ותבנית באותה ריצה. לא שולחים פעמיים. לא ממציאים `preset_id`.
- **פוסט ו-QA לפני מסירה:** `modules/08-post-qa-delivery.md`.
- **תקלות:** `references/seedance-25/troubleshooting.md` ו-`modules/07-diagnose-and-repair.md`.

## 3. קורסי האקדמיה
- `references/courses/ai-vfx-real-footage.md`
- `references/courses/mix-ai-real-footage.md` (כולל עבודה בפרמייר)
