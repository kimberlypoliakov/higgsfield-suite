# Shorts Studio (`/shorts`) — digest

**What it is.** A finished reel / Short / TikTok (vertical 9:16 by default), up to about two minutes, carried by ONE consistent AI presenter talking to camera, made from a topic, source, script or brief. Pipeline: hook-first script → cast or supplied presenter → 1080p presenter takes → captions, motion design, SFX, music → reviewed render composed in HTML and rendered with the bundled engine inside `sandbox_exec`. Aliases: `shorts-studio`, `ai-reels`, `genjutsu-for-reels`.

**When to use (signals).** User explicitly types `/shorts` or `/shorts/<slug>`, or the website Shorts Studio widget posts "Make a reel with the Shorts Studio preset /shorts/<slug>." The command is **explicit-only**.
NOT for: faceless narrated shorts and what-if shorts (→ `/content-factory`), cutting/reframing/captioning a supplied video outside Own-recording mode, reels with no on-camera presenter, ads with several characters.

## Entry points
| Situation | Call |
|---|---|
| Bare `/shorts` (no topic/script/preset/media) | `get_presets {"source":"shorts_studio"}` as the ONLY tool in the turn, then stop (opens preset gallery). |
| `/shorts/<slug>` | `get_preset_instructions {"preset":"/shorts/<slug>"}` (+ MEDIA entries as `media`). Appends the published preset as the style reference. Unavailable preset = stop, never substitute. |
| Topic/script given | `get_preset_instructions {"preset":"/shorts"}` — returns a run id (`shorts_studio-…`) to put in `params.run_id` on every generation / batch / `remove_background` call and the final `register_result` (never in `preset_session_id`). |
| Own recording | `own_recording: true` param on `get_preset_instructions` (for `/shorts/<slug>`), or `own_recording=true` on a MEDIA line. |

References (load on demand): `/shorts/references/{avatar,script,takes,media,motion,composition,reference,art-direction}`.

## Inputs / defaults (official table)
- Canvas `aspect_ratio` 9:16 (1080×1920); also `16:9`, `1:1`, `4:5`, `3:4`, `4:3` only when user names it (4:5 requests 3:4 and crops). Platform names never set the ratio.
- Length ~1 minute (or style reference's length); up to ~2 min only when the story needs it; user's length wins.
- Video model: `seedance_2_5` (High) for every generated video, 1080p takes, 24 fps; `wan3_0_prime` (Basic) at 720p, 30 fps when the user asks for Wan/Basic.
- Voice: take model's native speech by default (`voice_mode: "native"`, nearest library voice via `reels.py voices`, or the user's voice); `elevenlabs_v4` audio-first flow ONLY if user asks ("voice flow"). `voice_target_lufs: -14`.
- Captions on unless declined (or as in the style reference). One music bed + SFX unless voice-only requested. CTA only when asked.
- `reel.json` fields: `language` (ISO 639-1), `voice_target_lufs`, `voice_mode`, `resolution`, `aspect_ratio`, `video_model`, `takes[]` (`id`, `dialogue`, `pronunciations`, `duration`, `job_id`, `url`, `local_path`, `matte`), `outro`, `media[]`.
- Own-recording mode: up to 10 supplied presenter videos (speaker talks ≥ ~20 s), takes are cut from them and cost nothing; never regenerated.

## Tools used inside the run
`generate_image_batch` / `generate_video_batch` / `generate_audio_batch` (max 12 requests each), `generate_*`, `jobs_wait` (≤12 ids), `media_upload` + curl PUT + `media_confirm`, `remove_background` (mattes), `sandbox_exec` (scripts at `$HF_WORKFLOWS/shorts-studio/scripts/`: `reels.py`, `engine/render.py`, `sfx/catalog.json`; commands `measure [--draft]`, `scaffold`, `music`, `cutout`, `heads`, `shots`, `check`, `compare`, `pack`, `fonts`, `voices`, `recording`, `reference`), `register_result` (`kind: "shorts"`), `show_result` (`action: "shorts_studio"`, `preset: "/shorts"`).

## Approval / cost
- `/shorts` with a topic/script/preset/media IS the request to make and pay for the reel. Before the first paid call, post a one-line cost **estimate** (from current model pricing × planned take count) and continue without waiting. Most cost is presenter takes; dozens of tool calls.
- A user-named budget caps the run (fewer/shorter takes, `wan3_0_prime` 720p) — no questions asked.
- Never ask questions mid-run (only a bare `/shorts` stops at the gallery; user-requested checkpoints are kept).
- No paid prototypes, upscales or regeneration for taste; only one replacement per Recovery rule.
- Exact price: NOT FOUND (no free quote tool for Shorts Studio; use `estimate_video_cost` for `seedance_2_5` takes).

## Pitfalls
- Never edit the bundled scripts; repair inputs. Never `pip install`; never search the filesystem.
- Sandbox foreground commands max 120 s; renders/`measure` in background with `size: "xl"`.
- `sandbox_created: true` = fresh sandbox; re-download from URLs in `reel.json`.
- Do not resubmit any take with a `job_id`; a running job means poll again.
- Creating a reel does NOT publish a preset / enter a contest / post to social (except `auto_publish_preset` when the compose message has a PUBLISH line).
- Do not use What If result registration for a presenter reel.

Source: Higgsfield MCP `get_preset_instructions {"preset":"/shorts"}` and `get_presets` tool description, read 2026-12-13.
