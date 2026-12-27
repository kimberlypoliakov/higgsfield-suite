# Audio (Text to Speech, Voice Change, Translate, Music, SFX) — digest

**Entry tools.** `generate_audio` (one request) / `generate_audio_batch` (2–12 independent lines); price with `estimate_audio_cost` (free; returns `quote_ref`, then generate with `params:{"ref":"<quote_ref>"}`). Voices: `list_voices` (preset + user's own; `voice_id` + `voice_type` `preset|element`, `preview_url`). Clone: `create_voice` (widget, record/upload tab; creates the voice end-to-end) or `create_voice_from_confirmed_audio` (confirmed audio 10 s–3 min; charges the voice-clone credit cost; clone is async — use only when `status: completed` and `is_audio_eligible: true`). `voice_change` and `separate_stems` below.

**Defaults (tool description).** DEFAULT speech model is **`seed_audio`** (Seed Audio 1.0) unless the user names another engine. Named engines via `model:"text2speech_v2"` + `variant`. SFX: `mirelo_text_to_audio`. `sonilo_music` and `inworld_text_to_speech` are **game pipeline only** — never for standalone audio. `get_cost` is not accepted by `generate_audio`. `use_unlim` omitted → may return `unlim_choice` (no job). Billing rejection ends with a `Recovery:` line → call `show_plans_and_credits`. Transport timeout → don't auto-resubmit.

## Models (from `models_explore list type:audio`, 2026-12-13)
| Menu name | Model id | Key params / limits |
|---|---|---|
| Seed Audio 1.5 | `seed_audio_1_5` | `mode`: `generate` (default) / **`video_translation`** / `stem_separation`; `voice_type`+`voice_id`, `voice_style` (≤500 chars) or `voices[]`; `target_language` (zh, en, ja, ko, de, fr, pt-BR, th, id, vi, ms, fil, it, ru, nl, pl, tr, sv, es-ES, es-MX, ar, pt-PT, fi, da, no, cs, hu, el, ro, hi); `glossaries[]` {source,target}; `custom_subtitle` (target-language SRT URL, segments ≤15 s, not with glossaries); `include` (subtitle files); `dialogue_enhancement` off/low/medium/high; format wav/mp3/pcm/ogg_opus; speech/loudness rate −50..100, pitch −12..12; `batch_size` 1–4 (non-generation modes require 1). Media: `audio_references` ≤6 (selected voices count), `video_references` ≤1. Used by `/dubbing` (see `dubbing.md`). |
| Seed Audio 1.0 | `seed_audio` | TTS with optional voice; format; sample_rate 8k–48k (default 24000); speech_rate, loudness_rate, pitch_rate; media `audio_references` ≤3 (@Audio 1–3; with a voice ≤2 clips at @Audio 2/3) or `image_references` ≤1 (exclusive). `supports_unlim`. |
| Eleven v4 | `elevenlabs_v4` | `dialogue[]` {text, voice_type, voice_id}, up to **10 voices**, **10,000 characters** total; `stability`, `similarity_boost` 0–1; `batch_size` 1–4. |
| Eleven v4 Turbo | `elevenlabs_v4_turbo` | Same, **one voice** only. |
| Qwen Audio 3.0 | `qwen_audio_tts` ("Qwen Audio 3.0 TTS Flash") | required `voice_type`+`voice_id` (preset or cloned element); `instruction` ≤128 chars (emotion/dialect/speed/style); `language` (zh,en,fr,de,ja,ko,ru,pt,th,id,vi,it,ms); format default mp3; volume 0–100; speech_rate/pitch_rate 0.5–2; seed; batch 1–4. |
| MiniMax Speech 2.8 HD | NOT FOUND as a standalone id — MiniMax TTS is reachable only as `text2speech_v2` `variant:"minimax"` (version not stated). |
| Seed Speech | `text2speech_v2` `variant:"seed_speech"` | `text2speech_v2` variants: `elevenlabs`, `minimax`, `seed_speech`, `vibe_voice`, `cozy_voice`; required `voice_type`+`voice_id`. `supports_unlim`. |
| ElevenLabs Music v2 / v2.5 | `elevenlabs_music_v2`, `elevenlabs_music_v2_5` | required `duration` 3–600 s; custom `lyrics` ≤120 s; `force_instrumental`; `batch_size` 1–4. (Musical Cards: lyrics > 30 lines fail.) |
| Translate / dubbing (ElevenLabs) | `audio_dubbing` | Dub ONE source audio (media role audio/image/video, max 1) into `target_language` (BCP-47, ≤35 chars); optional `source_language`, `transcript`+`translations` (ElevenLabs Enterprise), `keyterms`. Returns WAV. |
| Property Studio voice | `realtor_studio_voice` | Only inside `/property-studio`. |
| Game-only | `sonilo_music`, `mirelo_text_to_audio` (also general SFX per `generate_audio`), `inworld_text_to_speech` | |

## Free quotes (estimate_audio_cost, 2026-12-13)
- `elevenlabs_music_v2_5`, 30 s → **4.36 credits**; `elevenlabs_music_v2`, 30 s → **1.92 credits**.
- `elevenlabs_v4`, one ~50-char line → **0.46 credits** (לא אומת 13.12.2026).
- `seed_audio_1_5` generate, one short line → **0.24 credits**.

## Voice Change — `voice_change`
Replace the spoken voice in a video keeping timing and visuals; re-merges audio. `params`: `video_id` (confirmed upload or video job), `voice_id`, `voice_type` `preset` (default) | `element`. No prompt/count; output dims from source. Price: NOT FOUND (no preflight).

## Translate
- Video translation keeping speakers: `seed_audio_1_5` `mode:"video_translation"` + `target_language` (+ glossaries / custom SRT / dialogue enhancement). Full redub workflow: `/dubbing` (`dubbing.md`).
- Audio-only dub: `audio_dubbing`.
- `/translate` slash command: NOT FOUND (generic fallback).

## Stems — `separate_stems`
Sandbox file (≤60 min audio/video) → FLAC stems; `mode` `two` (vocals / no_vocals) or `four` (vocals, drums, bass, other); background status file read via `sandbox_exec`; cancel by creating `cancel_path`.

## Sound effects
`search_sound_effects` (Epidemic Sound catalog; `preview_sound_effect`, `download_sound_effect`) or generated `mirelo_text_to_audio`. Full SFX workflow: `sfx.md`. TikTok trending music: `tiktok_music_trending` (needs a connected TikTok `connector_id`; DIRECT_POST only; no keyword search).

## Musical cards
See `musical-cards.md`.

Source: Higgsfield MCP `models_explore list/search type:audio`, tool descriptions (`generate_audio`, `list_voices`, `create_voice*`, `voice_change`, `separate_stems`, `search_sound_effects`, `tiktok_music_trending`), `estimate_audio_cost`, 2026-12-13.
