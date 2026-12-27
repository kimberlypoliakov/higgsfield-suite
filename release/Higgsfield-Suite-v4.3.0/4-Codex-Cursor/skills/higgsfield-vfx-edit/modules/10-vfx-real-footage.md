# מודול 10 — VFX על פוטג' אמיתי

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 10. מודול VFX — פוטג' אמיתי (Video-to-Video)

מהלך אחד: קליפ אמיתי כ-`@source` → שינוי אחד בשמו → כל השאר נעול.

**שלד הפרומפט:**
```
@source: [factual description of the clip — subject look, action, setting, light,
camera rig/move, performance beats with timestamps].
Preserve his identity, face, wardrobe, performance and the exact framing, lens and
camera motion, unchanged throughout, frame-for-frame. Change only [X].
Do not re-frame, re-time, re-light or re-cut.
[optional] @ref — appearance, scale-texture and color reference only; ignore its
background and lighting.
Photoreal. 16:9. [N]s. [grade summary]. NON-IP. SFX only.
Continuous with the source: [the change — trigger at an exact second, spread
direction, pace, completion state; the new world in concrete physical nouns].
Integration: same key direction and softness as the source; the new element throws
light back onto the subject, casts soft contact shadows, sits behind edges; matches
grain, DoF and color temperature — never crisper than the plate.
Face and identity unchanged; camera identical frame-for-frame; only [X] is new.
No on-screen text or watermark.
SFX only: [diegetic list synced to beats]. No music.
```

**בחירת כלי (2026-12):**

| משימה | כלי |
|---|---|
| שינוי אחד בפוטג' (עולם, אש, יצור) — הנוסחה שלמעלה | Seedance 2.5 `video_edit` · Kling 4.0 `video-edit` (מקבל גם אש/קרבות ש-FLUX חוסם) · Kling 3.0 Omni Edit (עד 4 רפרנסים) |
| עריכת סרט שלם לפי בריף / רימיקס עריכה מרפרנס | **Katana** (`/katana`, `workflows/katana.md`) |
| החלפת אובייקט מתמונות | Genjutsu `hf_mult_replace_object` |
| העתקת תנועה מהפוטג' לדמות | Genjutsu `hf_mult_motion_control` |
| סגנון חדש על הפוטג' עם שמירת התנועה | Genjutsu Styles (`get_presets` category `genjutsu-styles`) |
| הסרת רקע / מסכה / עומק | `sam_3_video` · `video_background_remover` · `depth_anything_video` |
| תאורה / זווית חדשה לטייק | Editing Room Relight / Camera Move |
| גרין-סקרין לתוך רקע | Seedance 2.5 `omni_reference` — `seedance-25/editing.md` |

**חמשת הכללים:** עוגן אמיתי אחד בפריים · שים לב לקצוות · כבד את הפרלקסה · שנה דבר אחד בכל פעם · צלם ל-4K.
+ טריגר בשנייה מדויקת ("on his snap at ~2.2s") · אלמנט חדש מקבל רצון משלו (לא מחקה את הגוף) · יצור ספציפי מעוצב קודם ב-GPT Image 2.6 (או `/monsters` ליצור פוטוריאליסטי) · אפשר לבקש פתיח-מצלמה שלא צולם אם הוא "snaps back to a 100% match of the source framing".

**עריכת פוטג' בפרמייר — Quixel Plugin** (Window → Extensions → Quixel Plugin, דורש התחברות):
- **Edit Video** — פרומפט על כל הקליפ: "remove the car", החלפת רקע בשם הנוף + שעת היום.
- **Draw to Video** — מציירים מסכה על האזור (למשל בגד) ומחליפים רק אותו.
- **Video Generation** — פריים פתיחה + פריים סיום → ה-AI ממציא את המעבר ביניהם.
- **Reframe** — מרנדר כמה יחסים בבת אחת (9:16 / 4:3 / 21:9) להשוואה זה-לצד-זה; **Upscale** — בלי פרומפט בכלל.
- הוספת אדם לפריים = רפרנס דף-דמות + פרומפט של 3 מילים ("add an old man") — הספציפיות ברפרנס, לא בפרוזה.
- מולטי-קאם מטייק אחד: "create a multi shot with two different camera angles" (צד שמאל + לואו-אנגל), תמיד עם דרך חזרה לזווית האמיתית.

---
