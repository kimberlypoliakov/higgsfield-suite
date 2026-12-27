# Video Editing / Higgsedit (`/video-editing`, v1.0) — digest

Source: `/video-editing` + references `motion-language`, `title-animation`, `assembly` (read 2026-12-13). Other refs: compose, clip-geometry, animation-contract, caption-titling, caption-systems, workflows, editor-measured, provenance, shot-blueprints, failure-modes.

## Scope
Edit supplied footage or author **file-backed motion graphics** with **Higgsedit** (native Node CLI): cuts, trims, soundtrack changes, native layouts, animated text, shaders, overlays, title cards. NOT for: analysis/summaries/critique of a video, footage generation, generative restyling, transcription, subtitle translation/review, ordinary speech-caption burning (-> `/video-montage`).

## Runtime
- Targets native CLI **v0.14.0** only (pinned release `f39e3bc5882b` in `/opt/fable/VERSION.json`). Authority: `higgsedit --help` and `types/fable.d.ts`. Mismatch -> report; don't install/substitute.
- Project = `project.json` + `media/` + `renders/`. Project size/fps fixed at creation.
- `sandbox_exec` is ephemeral: reserve output with `media_upload`, then download inputs + build + render + verify + `curl -f -X PUT` in ONE sandbox call; `media_confirm` only after HTTP 200. Deliver the confirmed URL — **no MCP tool publishes an editable project or hosted editor link**; no browser visual-editor sync.

## Capabilities
| Area | Features |
|---|---|
| Media | import images/video/audio; trims, cuts, fitting, audio mixing |
| Layout | persistent frames: column, row, equal-column grid, absolute; fill/hug sizing |
| Graphics | text, shaped fonts, rectangles, gradients, paths, Lucide icons, masks, mattes |
| Motion | raw keyframes, frame choreography, shared counters, token text, transitions, 2.5D camera |
| Effects | standard filters, shadows, motion blur, custom GLSL, image textures, animated uniforms |
| Output | PNGs, contact sheets, MP4/MOV/MKV, H.264, H.265/HEVC Main10, AV1, target bitrate, editable projects |

## Script API (JSX/TSX, no React/DOM/HTML)
- `await project({dir, size, fps, background})`; `await p.add(file)` -> handle; `p.cut(handle, {from, dur, at, fit})` (from = source s, at = timeline s; omitted `at` appends); `p.compose(nodes, {at, dur, name, camera})`; `p.duration()`, `await p.read()`; `await p.frame(time, out)`; `await p.render(out, {draft, depth, codec, bitrate, accel, shards, concurrency, lossless})`.
- Commands: `higgsedit build edit.jsx` (replaces the timeline), `inspect PROJECT --id ID --at 1.2`, `frame PROJECT 1.2 --out`, `sheet PROJECT --times 0.1,1,1.8`, `render PROJECT --depth 10 --codec hevc --bitrate 8M --out`, `do PROJECT VERB --help`, `probe`, `check`, `doctor`, `fonts list|add`, `icons QUERY`, `--range START:END`.
- Existing/shared/human-edited projects: inspect fresh and use bounded `do`/`ops`, never a whole-script rebuild.

## Assembly rules
- Composed `media` nodes are **picture-only** (`muted`/`volume` add no audio) — keep audio on the spine via `p.cut`, or mux/mix after render. Audio can't share a track with visual clips; extra beds via `duck` verb or ffmpeg.
- Export: default depth 8 = H.264; depth 10 = HEVC Main10 or AV1; lossless -> FFV1 in MKV/MOV. `bitrate` integer bps (CLI `8M`/`8000k`); a target, not CBR; incompatible with lossless. Render reports flag 8-bit compositor fallbacks; GLSL pixels are RGBA8.
- Unsupported: HTML scenes, runtime animation callbacks, native LUTs, shader adjustment nodes. Browser shader previews ≠ native output.

## Motion mappings (native features, not presets)
Entrance/hold/exit = frame `motion.enter`, `settle`, end-anchored `exit`; pop/overshoot/spring = choreography easing or raw scale keys; staggered cards = `motion.timeline.stagger` (`each`); word/char/line arrival = text `motion.by`; wipe/highlight = frame `clip` + `reveal` or animated mask; counter & bar = timeline leaf with `targets` + `counter`; state replacement = timed siblings / opacity / sequence transitions; repeated movement = finite `animate` chain with `repeat`; connector morph = mask wipe or `d`/`morphTo` + `morphProgress`; camera move/parallax = parent frame transforms or compose camera with top-level `z`; particles/glitch = finite generated shapes + deterministic keyframe tables. Mask wipe ≠ stroke draw; shaped glyphs support `textDrawProgress`.

## Title animation primitives
Move/scale/rotate/fade (`animate` or frame `motion`); blur & color (raw `animate`); token entrance (`text.motion` by char/word/line); wipe (`reveal` or mask `maskWidth/maskHeight`); outline/draw-on (`strokeColor`/`strokeWidth`, `textDrawProgress`, path stroke); reflowing resize (animate frame width/height); 2.5D camera (`z` + `compose(..., {camera})`); effects with `property:"effectParam"`, `effectIndex`; motion blur `motionBlur: true` or `{samples, shutter}`.
Timing: animation times local to node; keyframe times strictly increasing, within node lifetime; children fit parent's half-open lifetime; components compile at local time zero. Easing: named curves or cubic-bezier; choreography also steps, overshoot, bounded spring. Text uses flat `strokeColor`/`strokeWidth`; `path()` accepts M/L/H/V/C/Q/Z.
