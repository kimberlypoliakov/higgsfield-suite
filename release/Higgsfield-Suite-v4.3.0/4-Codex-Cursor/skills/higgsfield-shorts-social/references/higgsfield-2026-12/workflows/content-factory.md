# Content Factory / What If (`/content-factory`) — digest

**What it is.** One-click faceless short-form formats whose every frame is drawn by code with **Higgsedit** in `sandbox_exec`. Currently ONE format: **what-if shorts** — a 9:16 "what if…" TikTok/Reels/Shorts video of about 60 s with one directed **ElevenLabs v4** voiceover. Aliases: `what-if`, `what_if`. **The only paid call is the voiceover.** Never generates images or video for this format.

**When to use (signals).** User explicitly selects `/content-factory`; "make a what-if TikTok about…", "what would happen if…", scenario shorts, Part 1 / Part 2 series, revisions of one made here.
NOT for: narrated explainers with AI-generated scenes (→ faceless-video), footage edits, presenter reels (→ `/shorts`), remixes of the user's own footage.

## Entry points
| Situation | Call |
|---|---|
| Bare `/content-factory` | `get_presets {"source":"what_if"}` as the only tool in the turn, then stop (What If style gallery; never call it when a topic is given). |
| Style but no topic | Ask for the topic in one line and stop. |
| Topic given | `get_preset_instructions {"preset":"/content-factory"}` (pass MEDIA entries as `media`) and make the video now without asking more. |

References: `/content-factory/references/what-if-reference` (study reference video, style notes), `.../what-if-voiceover`, `.../higgsedit` (build/preview/render/loudness/upload/delivery), `.../glsl-3d` (only when reference is 3D: clay, toy, vinyl, low-poly, voxel, brick, knit, metal).

## Composed-message inputs (from gallery / site form)
- `MEDIA:` lines `<field>: <image|video> media_id=<uuid>` — user's characters/props/clips.
- `INPUTS:` `slot_values.prompt` (topic), `slot_values.duration_seconds` (per-episode length), `slot_values.episode_count`, `slot_values.reference_url`.
- `STYLE:` `slug`, `title`, `preview_video_url` (reference video).
- Reference priority: attached/pasted video or link → chosen style's reference video → none (design the style). An attached image is a hint, not a reference video.

## What If styles (catalog, 56 slugs; keep `preset_id` for delivery)
haze-countdown, pixel-night, heatwave-park, night-scan, toy-planet, lowpoly-skyline, shard-pixel, ink-gold, astro-hud, mannequin-commute, cutaway-lab, grain-poster, frost-lowpoly, wash-atlas, offline-grid, grain-primary, night-ledger, phosphor-vector, crowd-sim, speed-run, toon-mission, oval-office-toon, iso-diorama, gas-giant, ops-console, rubber-hose, canyon-crowd, knit-sky, brick-toy, park-skyline, bold-flat, sepia-silhouette, poly-captcha, retro-poly-jungle, botanical-plate, peach-scale, violet-flat, blueprint-line, gold-studio, pop-desk, woodblock-wave, ranger-lowpoly, signal-room, slow-drip, dusk-anime, voxel-city, noir-panels, cube-planet, quiet-lowpoly, swiss-grid, night-flat, candy-diner, paper-atlas, sitcom-mini, retro-poly-cosmos, pastel-clay.
(Example: `haze-countdown` "Haze Countdown" preset_id `e1eac455-5e32-4719-bf9d-01dc7fd9e489`. Full ids/reference URLs come back from `get_preset_instructions {"preset":"/content-factory"}`.)

## Voiceover (locked)
- Exactly one `generate_audio` call: `{"params":{"model":"elevenlabs_v4","prompt":"<whole take>","stability":<n>,"batch_size":1,"dialogue":[{"text":"<whole take>","voice_id":"<id>","voice_type":"preset"}]}}`.
- Voices (pick yourself; `similarity_boost` unset): Kevin, Kiki, Desmond, Alexey (Russian always; stability 0.40), Grady, Barrett, Andre, Miles, Jasper, Ainsley, Holden, Alistair, Caspian, Gideon (0.40), Zoe (0.40); others 0.45.
- Take text: opens with one bracketed direction (e.g. `[dry, punchy storyteller, brisk pace]`), extra tags only where delivery turns, `...` for beats, `[pause]` before punchline, CAPS ≤ 1 word/sentence, numbers spelled out. ~160 words / 60 s English (~2.7 w/s; ~2.5 w/s others). Max 10,000 characters. Never ask for "slow".
- Language = user's own typed words; non-English/Russian gets an accent note.
- Check: length within ~25% of target; transcribe with faster-whisper (`small`, `int8`); re-voice whole take once if mismatched.
- Revisions: 1–2 changed lines → per-line `generate_audio` + splice; 3+ lines / other voice → re-voice whole take.
- A result with `unlim_choice` submitted nothing — ask the user, then call again.

## Multi-episode
Plan the arc first; same look, voice and `stability` across the series; make episodes one at a time under `/home/user/what-if/<slug>/ep<N>/`, deliver each when its check passes; never re-voice/re-render a passed episode.

## Sandbox
`higgsedit` (types `/opt/fable/types/fable.d.ts`), ffmpeg, python3 + faster-whisper, yt-dlp, system fonts. No `bc`. Never `pip install`, never draw frames/text with Pillow. Foreground ≤120 s; longer = `background: true`. `command -v higgsedit` first; if missing, stop before the voiceover.

## Delivery
`show_result` with `meta: {"sources":[{"id","type"}]}` listing only pieces in the final cut (`video_job`/`image_job`/`audio_job`/`video_input`/`media_input`), max 50.

## Cost
Only the ElevenLabs v4 voiceover is paid. Exact credit price: NOT FOUND here (use `estimate_audio_cost` with `elevenlabs_v4`).

Source: Higgsfield MCP `get_preset_instructions` `/content-factory` and `/content-factory/references/what-if-voiceover`; `get_presets` description (source `what_if`). Read 2026-12-13.
