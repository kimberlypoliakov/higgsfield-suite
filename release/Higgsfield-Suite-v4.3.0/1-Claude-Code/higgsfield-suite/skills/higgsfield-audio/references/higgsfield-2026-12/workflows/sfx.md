# Higgsfield workflow: /sfx (video sound design) — digest

Deliver the same video with SFX on their frames, original audio kept, mastered to the
platform: YouTube/Instagram/Facebook −14 LUFS, TikTok −12 LUFS, true peak −1 dBTP.

## Cue map first
1. Hard cuts via ffmpeg scene detect (`select='gt(scene,0.3)'`).
2. `video_analysis_create` asking for timestamps (2 decimals) of impacts, motion
   starts/stops, camera moves, objects appearing, every text appearing, UI changes,
   clicks, transitions, environment per shot.
3. `cues.json`: at, event, sound, role (hero/detail/ambience/transition), why
   (FACT frame or CONTEXT reason), layers.

## What gets a sound
- Only where the picture asks; no whoosh on a plain hard cut; one movement = one sound.
- Every text that appears is voiced (tick/pop/type).
- Repeated actions counted one by one.
- Every story beat with consequence = **hero, 2–3 layers from different families**
  (low thump + mid crack + high debris tail). A hero is never only low (phones drop <250 Hz).
- Every burst its own hit; destruction leaves debris from ~0.2 s after the hit.
- One mouth, one voice — never double a voice the video already has.
- Each place gets its own ambience bed; let beds overlap cuts slightly; no chatter
  beds under speech; never reuse the same file for two events.

## Sources
Epidemic Sound library first (`search_sound_effects` 2–4 noun words, `download_sound_effect`
quality high; no credits; new download per delivered version). Fallback:
`generate_audio_batch` model `seed_audio`, one isolated sound per request:
`<sound>, <material and size>, <distance>, <dry or space>, isolated, no music, no voice, about N seconds`.

## Mix (`mix_sfx.py plan.json`)
Hits ON their frame, never earlier (shift by library lead-in). Level ladder: biggest
hero −2…−4 dB; other heroes 1–3 dB under; hero extra layers 4–8 dB lower; details
−12…−18; ambience −18…−24 with 0.3–0.5 s fades; effects 17–23 dB under speech; story
hit 2–4 dB above music. Check ±1 LU and ≤ −1 dBTP before delivery.
