# מודול 14 — דמות מדברת ודיאלוג

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 15. מודול TALK — דמות מדברת ודיאלוג (חדש)

| מצב | כלי | הגדרות |
|---|---|---|
| 1–2 דמויות מדברות מהקלטות קול | **Intone** (`intone`) | `character_images` (1–2, הדמות הראשונה משמאל), `location_image` אופציונלי, `audio_references` 1–6 קבצים (2–30s סה"כ). פרומפט שמבקש אקשן/מצלמה = עד 5 שוטים. 21:9–9:16, עד 1080p |
| ליפסינק לטייק קיים | **Intone** עם `video` + אודיו אחד · או **Sync Lipsync 3** (`sync_so`: `segments`, `active_speaker_detection`) | |
| דיאלוג בתוך סצנה קולנועית | Seedance 2.5 עם `audio_references` (קול לכל דמות) + השורה מילה-במילה ב-ACTION וב-AUDIO | "lips move only for the scripted line"; לכל דמות בעלים קולי אחד, "never swap voices" |
| קול | `create_voice` (שיבוט) / `list_voices` | |
