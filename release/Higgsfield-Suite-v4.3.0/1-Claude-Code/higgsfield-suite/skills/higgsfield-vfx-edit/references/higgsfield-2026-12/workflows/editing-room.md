# Editing Room (`open_editing_room` + `editing_room_*`) — digest

**What it is.** Higgsfield's web video editor ("Videoshop" job types) over ONE of the user's videos: automatic scene cuts at shot changes, then per-range generative edits on the timeline — **relight**, **camera move**, **angle** (new camera position), **swap person**, **change location**, **brush** (masked prompt edit) — plus cuts, trims, visibility, export. Free operations: create project, cuts, trims, save trim, render/export MP4. Paid: the generations.

**When to use (signals).** "Open my video in the editor", relight / change camera angle / camera move / swap the person / change the location / brush-edit a part of an existing video, re-cut scenes, compare edit vs original. For finished-file assembly/soundtrack/captions use `/video-montage` (see `video-montage.md`); for Higgsedit motion graphics use `/video-editing` (see `video-editing.md`).

## Entry tools
| Tool | Purpose / key params |
|---|---|
| `open_editing_room` | Open ONCE to browse projects or open a confirmed video (`video_input_id`) / saved project (`project_id`). Optional `name`, `autocut` (default true), `relight` draft `{prompt,start_ms,end_ms}`, or one `action`. Removals need confirmation in the editor. |
| `prepare_editing_room` | `operation:"send"` → Generate a saved edit in the OPEN editor (`project_id`, `editor_session_id`, `request_id` uuid, `action:{kind:"generate",edit_id,batch_size 1–4,max_credits?}`). Only when the user asks to generate. Queued ≠ submitted. `operation:"poll"` is for the editor. |
| `inspect_editing_room` | No args: list 24 projects (`cursor`). `project_id`: saved cuts, edit ids, ranges, version statuses. `catalog:"camera_moves"`. `project_id`+`export_job_id`: export status + MP4 URL. Unsaved editor changes invisible. |
| `export_editing_room` | Export saved timeline to MP4 **at no credit cost**; `view: "final"` or `"split"` (compare with original). Each call = new render. |
| `editing_room_create_project` | Project over `video_input_id`; scene detection unless `autocut:false`; poll `editing_room_get_project` while `scenes_status` pending (or `take_status` `conforming`). |
| `editing_room_set_cuts` | Replace scene cuts with `cuts_ms` (≤500); refused while video is still being cut. |
| `editing_room_save_trim` | Save a window (`in_ms`/`out_ms`) of a video or generation as a new video. No credits. |
| `editing_room_get_timeline` / `editing_room_save_timeline` | Read / replace timeline (schemaVersion 3: edits, versions, nextEditNumber, optional trim) with `base_revision` + `save_id`; conflict returns stored state. |
| `editing_room_render_timeline` | Render clips (≤200) into one MP4 at no cost; with `layout` (`side_by_side`/`stacked`) + `input_clips` = split view; poll `editing_room_get_results`. |
| `editing_room_get_results`, `editing_room_get_project`, `editing_room_list_projects` | Read helpers. |
| `editing_room_get_prices` | Price table (free read). |
| `editing_room_list_presets` | `catalog`: `angles`, `camera_moves`, `relight` (free read). |

## Action kinds (open_editing_room `action`)
- `relight`: `prompt`, `reference_image_ids` (exactly 1), `resolution`, `start_ms`/`end_ms` (≤600000 ms), `edit_id` to update.
- `camera_move`: `move_id` (from camera_moves catalog), `resolution`, range.
- `angle`: `azimuth` 0–359, `elevation` −30..90, `shot` `auto|ws|ms|cu`, or `text` (user's own camera words).
- `swap_person` / `change_location`: `prompt`, `reference_image_ids` (1–10).
- `brush`: `prompt` + `strokes` (≤32; points normalized 0–1, ≤512; `size` 0–1).
- `cut` / `remove_cut` (`at_ms`), `trim` (`start_ms`,`end_ms`), `set_edit_visibility`, `remove_edit`, `select_edit`.
- `resolution` enum: `480p`, `720p`, `1080p` (4k appears in price table only).

## Prices (from `editing_room_get_prices`, credits per second of edited range; version 918b70ad…) (לא אומת 13.12.2026)
| job_set_type | 480p | 720p | 1080p | 4k |
|---|---|---|---|---|
| `videoshop_genjutsu` | 2 (orig 3) | 7 | 12 (orig 20) | — |
| `videoshop_relight` | 3 | 7 | 16 | 34 with video / 28 without; +1.5 image credits |
| `videoshop_camera_move` | 3 | 7 | 16 | 34 with video / 28 without |
| `videoshop_edit` | 3.5 | 7.5 | 20 | 34 |
"with_video"/"without_video" = whether the original video is kept as input (as labelled in the table).

## Preset catalogs (free reads)
- **Camera moves** (18): `dollyin`, `dollyout`, `pushin`, `crashin`, `slowzoom`, `vertigo`, `craneup`, `cranedown`, `orbitleft`, `orbitright`, `orbit360p`, `orbitwalk`, `overhead`, `dutchpush`, `barrelroll`, `handheld`, `fpv`, `roboarm` (method `prompt` or `preset`; preset ones have `guide_seconds` 7–15).
- **Angles** (16): `front`(0/0), `q3l`(315/0), `q3r`(45/0), `profl`(270/0), `profr`(90/0), `back`(180/0), `ots`(150/10), `ots_left`(210/10), `low`(0/−25), `high`(0/45), `top`(0/90), `high_q3l`, `high_q3r`(±45/30), `low_q3l`, `low_q3r`(±45/−20), `rear_q3r`(135/0).
- **Relight** (16): Bold `bold-01`…`bold-10` (e.g. Golden hard Rembrandt, Red cyan hard cross, Luminous white beauty), Basic `golden`, `studio`, `moon`, `neon`, `rim`, `fire`. Each = lights with color/az/el/brightness/diffuse.

## Pitfalls
- Open the editor once; follow-ups reuse `project_id`. Generate only on explicit user request (`prepare_editing_room send`).
- Export/render use only saved, visible, placed, ready versions.
- Max range 600 s (600000 ms).

Source: Higgsfield MCP tool descriptions (`open_editing_room`, `prepare_editing_room`, `inspect_editing_room`, `export_editing_room`, `editing_room_*`) + free reads `editing_room_get_prices`, `editing_room_list_presets` (angles/camera_moves/relight), 2026-12-13.
