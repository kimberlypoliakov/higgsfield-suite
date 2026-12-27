# Dubbing / Redub (`/dubbing`, alias `video-redub`) — digest

Source: `/dubbing` v2.0 + references `seed`, `new-voices` (read 2026-12-13).

## What it is
Redub a **finished video's** dialogue with **Seed Audio 1.5** (`seed_audio_1_5`) with the picture attached. Nothing else is generated (no picture/music/scenes). No video -> say the redub needs the video and stop. Supports: plain redub / better acting, supplied voice samples, keep or remove original music/effects, stems, translation into another language (keeps the same characters' voices unless new voices requested).

## Route choice
- **Studio dub** (default): plain redub, improved acting, user voice samples, keep/edit original music/SFX, stems, translation keeping cast. New voices **plus** original soundtrack -> studio dub with designed voices.
- **New voices route** (`/dubbing/references/new-voices`): explicit new cast without mixing/sample needs (incl. translate into new voices). One take covers the full clip (61 s clip came back in one take with all 11 lines). Prompt includes voice direction and every spoken line quoted in order, plus named wordless sounds (laugh, hum, gasp). Media: only full video as `video_references`; no audio refs, no preset voices. Do **not** say "no music" — Seed's own soundtrack is delivered (original music/SFX replaced; say so). Mux with original picture at -14 LUFS / -1 dBTP (loudnorm two-pass, `ebur128=peak=true` measure, -14 ±0.5 LUFS), AAC, trim overrun.

## How it runs (studio dub)
- **Unattended**: ask nothing, no checkpoints; state the plan in the first status (speakers, language, number of parts and Seed jobs, quote) and run to delivery; every autonomous choice goes into the report.
- Audio split via `separate_stems` (Demucs): voice + "bed" (everything else). Seed's own sound design is never used — only Seed's voice stem.
- **Remove music / remove SFX** only on request, one per redub: four-stem split (`mode:"four"`: vocals, drums, bass, other). Remove music keeps `drums`; remove SFX keeps `bass`+`other`. Approximate (rain/door slams can land in vocals); report it.
- **Casting order**: user-supplied matched voice sample first -> for a recast character, design a voice -> for a kept voice, cut a sample from the original dialogue. <1 s usable speech and no sample -> design and flag.
- **Credits**: ~0.5 credit per second of clip per take (10 s = 5.2, 61 s = 29); two takes per part. Request covers first takes, retries of failed takes, one new round per failing part; after that best take stands, flagged.
- **Failed takes**: only plain `failed` resubmitted on identical params (~1 in 9 fails silently; ~1 in 5 on non-English; max 3 submissions per take). `nsfw`, `ip_detected`, `canceled` are never resubmitted. Real (non-generated) footage often rejected by moderation (3 of 5). Failed/moderated jobs refunded. ~12 concurrent jobs max, beyond -> 429 `rate_limit_reached` (nothing charged; wait minutes).
- Queues: ~5 min before render typical; 45–50+ min observed for a 12-job burst.

## Redub rules (Dias's rules)
- Seed Audio 1.5 with picture attached.
- **Lines as spoken in the video**, not the script: transcribe every original line and diff vs the script; quote the video's words incl. odd grammar; a moving mouth on screen is a line; stage directions a TTS read over a closed mouth stay out (flagged).
- Under the new voices plays the video's own sound; only voices change; levels reset on new voices.
- **Fix in takes, not the mix**: new round for a failing part or splice a missing word from the other take with pitch matched. No looped room fills.
- Re-run masking floor and gate B on every redub.
- **Dialogue dips**: bed dips only as far as needed to sit ≥8 dB under the line, max 6 dB; none if already 8 dB under. Cosine curves ≤10 dB/s: down from ~0.8 s before first word, back up over ~1.5 s from 0.3 s after last word. Lines <2 s apart = one dip; curve moves only in gaps, never under a word or starting/ending on a hit. Any other level change ≤20 dB/s, ≥0.8 s.
- **Delivery master**: -14 LUFS / -1 dBTP measured on the encoded file; two-stage 4x-oversampled limiting. Final = picture + new voices + bed; stems at 48 kHz from t=0.
- From builds: every prompt says "no music"; one voice per character across parts; voice samples as `audio_references` (`@AudioN`, ≥5 s; 0.3–3 s samples made every take fail) — designed-in-prompt voices drift (likeness held 0.06–0.33 across chunks). Parts cut on dialogue gaps; videos >34 s go in parts ≤20 s cut in pauses, 1 s overlaps. Two takes per part, picked on measurements (every word present, lip sync). Bus notches (-3 dB @ 500 Hz & 3 kHz) only where gate B fails.

## Seed Audio 1.5 call (tested)
```json
{ "index": <part*10 + 1|2>,
  "params": { "model": "seed_audio_1_5", "prompt": "<part prompt>",
    "medias": [ {"role":"video_references","value":"<clip id>"},
                {"role":"audio_references","value":"<@Audio1 sample>"},
                {"role":"audio_references","value":"<@Audio2 sample>"} ],
    "format": "wav", "sample_rate": 48000, "batch_size": 1 } }
```
- Up to 6 requests per `generate_audio_batch` (2 takes × 3 parts). Samples must be in the request's own `medias` in handle order (elsewhere -> refused). `batch_size: 2` returned one file but billed ~2× — never use it.
- Limits: ≤6 `audio_references`, 1 `video_references` per request. Voice details box 650 chars, script 2000, margin 100. Prompt up to 2.5k chars passed. Top-level `voice_style` refused for designed voices — designs go at top of prompt.
- `mode` also has `video_translation` (forbids prompt -> unusable) and `stem_separation` (failed once).
- Effects-only prompts failed 3/3 — give one quoted word outside the used range.
- Upload filter can reject clips (e.g. hands on a bodice) — blurring lower frame passed.
- Voice description with a sample: "exactly the voice of @AudioN: the same timbre, pitch, accent and the same manner of speaking: this character's own rhythm, intonation and mannerisms as in @AudioN." Short form for ≥3 samples: "exactly the voice of @AudioN: same timbre, pitch and manner of speaking."
- Requirements line: "Microphone recording: close, dry, clean dialogue. Speak only quoted dialogue, word for word; never read labels, times or notes. Same voices throughout. No music." Each line's `how` = that moment's emotion only (not the character's manner — that comes from the sample).

### What Seed does on its own
- Older takes appended "This audio was generated with AI." (~2.6 s past the clip); Dec 2026 dev takes didn't. Always trim to clip.
- Lip-syncs any moving mouth; unscripted mouth movement -> mumbles. On-screen lines land within ±0.25 s.
- Designs a score when picture attached despite "no music" (narrated montage 8/8 got score) — why only the voice stem is used.
- Corrects grammar ("men" for "man").
- Each take redesigns voices (pitch 0.93–0.97× between takes) -> splices need pitch matching.
- Whispers ~10 dB under; Seed parts 5–8 dB hotter than original, warmer -> normalize per part to original loudness.
- Wordless sounds (hums, laughs, gasps) vanish unless added as `vocal` events (`vocals.py detect`); with them all 4 takes voiced them.
- Languages: de, ja, ru, es, fr, ko tested (23 of 24 redubs/translations completed). Translated lines kept close to original length (mouth sets timing).

## Pipeline (sandbox, scripts in `$HF_WORKFLOWS/dubbing/scripts`)
P1 `prep.py audio` -> `separate_stems` (two/four) -> `prep.py stems --lang` -> `prep.py picture` (contact sheets, cuts). No speech -> deliver as-is.
P2 `speakers.py` (from prompt quotes, else pitch — pitch guess was wrong in 8/8 runs) + `video_analysis_create` asking who says each line (named all 12 lines correctly in tests); fix `speakers.json` by hand before cutting samples.
P3 `vocals.py detect` wordless sounds.
A1 `voice_ref.py` samples, `plan_parts.py`, write `spec.json`, `seed_parts_designed.py`.
A2 `cut_parts.py`, upload clips, two takes per part via `generate_audio_batch`.
A3 `takes.py trim/join`, `separate_stems`, `takes.py unjoin`.
A4 `evaluate_takes.py` -> `picks.json` (RESCUE/MUTE/SPLICE).
A5 `seed_voices.py`, `vocals.py restore`.
A6 `redub_mix.py`, `mix.py ... gate_a dip master gate_b` (gate FAIL blocks delivery).
Deliver: `Redub/<name>.mp4` (H.264+AAC) + zip of stems (voices, dipped bed). Report: speakers & source, voices, language, parts, bed, checks, wordless sounds, parts kept original, credits, what to listen to.
