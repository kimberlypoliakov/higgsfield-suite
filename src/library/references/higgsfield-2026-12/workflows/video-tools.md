# Video feature tools (Edit Video, Upscale, Reframe, Genjutsu Styles, Seedance 2.5 Draft) — digest

## Edit Video (generative edit of an existing clip)
No dedicated `/edit-video` command was probed; the catalog exposes edit modes on models (`models_explore search "edit video"`):
- **`seedance_2_5`** `mode: "video_edit"` — edit one reference video; billed by that video's duration; `duration`/`aspect_ratio` ignored. Also `video_extension` (`extension_mode`: `backward`|`forward`), `t2v`, `omni_reference`. Resolutions 480p/720p/1080p/4k; duration 4–30 s; `generate_audio` default true; `bitrate_mode` `standard|high`. Media: `video_references` ≤10, `image_references` ≤30 (incl. start/end), `audio_references` ≤10.
- **`seedance_2_5_flash`** — same modes, 480p/720p only; refs ≤10 images, ≤5 videos, ≤5 audio.
- **`kling4_0`** `mode: "video-edit"` (base video first in `video_references`, ≤5), 720p/1080p/4k, SDR/HDR (HDR needs 1080p/4K), 3–30 s, `kling_element_ids` ≤7. **`kling_4_0_flash`** 720p, 3–20 s.
- **`kling_video_edit`** "Kling 3.0 Omni Edit": exactly one source video + ≤4 image refs; `mode` `std|pro|4k` (default `pro`). Higgsfield Enhance Video workflow routes through Kling video edit (see `enhance-video.md`).
- **`cinematic_studio_video_4_0`** (Cinema Studio 4.0) also supports `video_edit`/`video_extension` (480p/720p/1080p) with era/camera/lens/aperture/pacing/genre/light/color controls.
- Region/range edits on a timeline (relight, camera move, angle, swap person, change location, brush) → Editing Room (`editing-room.md`).

## Upscale video — `upscale_video`
- `provider: "bytedance"`: requires source `width`/`height`; `resolution` `1080p|2k|4k` (default `2k`); `fps` 24/30/60 (default 24; **fps above 30 doubles the cost**); `preset` `common|aigc|short_series|ugc|old_film`.
- `provider: "topaz"` (Topaz Video): `resolution` `1080p|2160p`; `aspect_ratio` `auto|21:9|16:9|4:3|1:1|3:4|9:16`; no dimensions needed.
- No prompt/count; **no cost preflight**. A request naming "Higgsfield Enhance Video" never goes to `upscale_video` (server rule).

## Reframe / outpaint video — `reframe`
Expand/reframe a video to `16:9|9:16|4:3|3:4|1:1|21:9`. `medias`: exactly one `video`, optional one `start_image`, optional 1–2 `image` refs (only the video when source > 15 s). `resolution` `480p|720p|1080p` with `duration_seconds` (max **60 s**; required > 15 s). `get_cost: true` estimates without a job (requires `duration_seconds` + `resolution`).

## Genjutsu Styles (restyle own video)
`get_presets {"source":"genjutsu","category":"genjutsu-styles"}` (user's own styles first, then catalog); open `preset_id: "genjutsu-style:<id>"` with `initial_inputs {video:[uuid], references?, resolution}` for readiness + price; run with `execute_preset` (source `genjutsu`) only when asked. Motion, camera and framing stay as filmed. Catalog snapshot (2026-12-13): Mission, Classic Cel, Knitted, Bold Toon, Vinyl Toy, Felt Puppet, Street Doll, Soft 3D, Graphic Cel, Gouache, Sculpted, Low-Poly, CG Anime, Painted 3D, Flat Cel, Oil Paint, Neon Graphic, Rough Gouache, Comic 3D, Retro Game (more pages). Full Genjutsu digest: `genjutsu.md`. Editing Room price row `videoshop_genjutsu`: 2 / 7 / 12 credits/s at 480p / 720p / 1080p (לא אומת 13.12.2026).

## Seedance 2.5 Draft
- `seedance_2_5` with `resolution: "480p"` (draft auto-enabled) or `draft: true` → 480p draft finalizable within **7 days** via `draft_job_id` (finalizes at 4K if selected, else 1080p; bills the draft's full duration; `duration` ignored).
- `use_free_upscale: true` (only on explicit ask): finished draft → native 1080p at 0 credits, or new draft auto-finalizes.
- Free quotes 2026-12-13: 5 s 480p draft = **15 credits** (3/s); 5 s 1080p direct = **80 credits** (16/s). (Older field notes said 12/s at 1080p — the live quote is 16/s.)

## Higgsfield Isekai
See `isekai.md` (model `cameo`).

Source: Higgsfield MCP tool descriptions (`upscale_video`, `reframe`, `get_presets`), `models_explore search "edit video"`, `get_presets genjutsu-styles`, `estimate_video_cost` (seedance_2_5), 2026-12-13.
