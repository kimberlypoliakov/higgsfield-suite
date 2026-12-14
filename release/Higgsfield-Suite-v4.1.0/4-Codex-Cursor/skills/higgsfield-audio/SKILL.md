---
name: higgsfield-audio
description: >
  Higgsfield audio specialist: text to speech (Seed Audio 1.0 default, Seed
  Audio 1.5, Eleven v4 multi-voice dialogue / v4 Turbo, Qwen Audio 3.0, TTS V2
  engines incl. MiniMax and Seed Speech), voice cloning, voice change on a
  video, video translation and dubbing (/dubbing, Seed Audio 1.5
  video_translation, ElevenLabs audio_dubbing), stems, sound design (/sfx,
  Epidemic Sound library), music (ElevenLabs Music v2 / v2.5), talking
  characters and lip-sync (Intone, Sync Lipsync, Seedance 2.5 audio
  references). Triggers: קריינות, קול, הקראה, דיבוב, תרגום, החלפת קול, שיבוט
  קול, אפקטים, סאונד, מוזיקה, שיר, דמות מדברת, ליפסינק, דיאלוג.
---

# Higgsfield Audio: מעצבת הסאונד

**לפני הכל:** `references/CORE-RULES.md`. מחיר בודקים עם `estimate_audio_cost`: הוא מחזיר `quote_ref`, ומייצרים עם `params:{"ref":"<quote_ref>"}`. אם שולחים קובץ לא תקין, הג'נרציה לא נשלחת אוטומטית מחדש.

## 1. דיבור (TTS)
פירוט מלא: `references/higgsfield-2026-12/workflows/audio-studio.md`.

| צורך | מודל |
|---|---|
| ברירת מחדל (אם לא ביקשו מנוע) | `seed_audio` (Seed Audio 1.0) |
| דיאלוג עד 10 קולות, 10,000 תווים | `elevenlabs_v4` (`dialogue[]`) |
| קול אחד, מהיר | `elevenlabs_v4_turbo` |
| קול עם הוראות רגש, דיאלקט וקצב (עד 128 תווים) | `qwen_audio_tts` |
| ElevenLabs, MiniMax, Seed Speech, Vibe Voice, Cozy Voice | `text2speech_v2` + `variant` |
| Seed Audio 1.5: סגנון קול, ריבוי קולות, ‏30 שפות | `seed_audio_1_5` |

- **קולות:** `list_voices`.
- **שיבוט קול:** `create_voice` (widget), או `create_voice_from_confirmed_audio` (אודיו של 10 שניות עד 3 דקות). השיבוט נגבה בקרדיטים. משתמשים בקול רק כשהסטטוס הוא `completed`.
- **מילים לשנייה:** בערך 3 מילים לשנייה. כשהתזמון קריטי (למשל Faceless: ‏20–23 מילים לבלוק של 10 שניות), כותבים לאורך המדויק.

## 2. וידאו קיים
| צורך | כלי | קובץ |
|---|---|---|
| להחליף את הקול בסרטון | `voice_change` (אין תצוגת מחיר מראש) | — |
| לתרגם או לדבב סרטון גמור | `/dubbing` (Seed Audio 1.5) | `references/higgsfield-2026-12/workflows/dubbing.md` |
| תרגום ישיר | `seed_audio_1_5 mode:video_translation`, עם `glossaries` או SRT | — |
| דיבוב אודיו בלבד | `audio_dubbing` | — |
| הפרדת ערוצים | `separate_stems`: שני ערוצים או ארבעה | — |
| עיצוב סאונד לווידאו (פולי, וושים, אימפקטים) | `/sfx`: ספריית Epidemic Sound (`search_sound_effects`) או ג'נרציה ב-`mirelo_text_to_audio`, מיקס ומאסטרינג לפלטפורמה | `references/higgsfield-2026-12/workflows/sfx.md` |

## 3. מוזיקה
- `elevenlabs_music_v2_5`, או `v2` הזול יותר. אורך 3–600 שניות. מילים מותאמות עד 120 שניות. `force_instrumental` לגרסה בלי שירה.
- הצעות מחיר מ-13.12.2026, ל-30 שניות: v2.5 = ‏4.36 קרדיטים, v2 = ‏1.92.
- `sonilo_music` ו-`inworld_text_to_speech` מיועדים לצנרת משחקים בלבד.
- ברכה מושרת לאדם: Musical Cards (`references/higgsfield-2026-12/workflows/musical-cards.md`).

## 4. דמות מדברת וליפסינק
`modules/14-talk-dialogue.md`:

| צורך | כלי |
|---|---|
| 1–2 דמויות מהקלטה | Intone |
| ליפסינק לטייק קיים | Sync Lipsync |
| דיאלוג בתוך סצנה | Seedance 2.5 עם `audio_references` |

**כללי דיאלוג:**
- השורה מילה במילה במירכאות, עם הנחיית קול.
- "lips move only for the scripted line".
- מי מדבר מתי, לפי חותמות זמן.

הפנים של הדמות (Soul ID או קרקטר שיט) מגיעים מסקיל `higgsfield-characters`.
