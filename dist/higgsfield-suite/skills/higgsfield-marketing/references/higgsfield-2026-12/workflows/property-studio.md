# Property Studio (`/property-studio`) — digest

**What it is.** Turns a floor plan or building model (DWG, DXF, RVT, IFC, MAX, SKP, FBX/OBJ, PDF, SVG, PNG, JPG), with or without property photos, style refs, a script or a voice-over, into a **photoreal walkthrough film of 45 s – 4 min** in 16:9, 9:16, 4:3 or 3:4. The home is built at exact metric size in **Blender on a rented GPU machine** (`gpu_rent` `kind: blender_studio`), approved room by room, voiced, and re-rendered photoreal with **Seedance 2.5**. Explicit-only (`/property-studio`). Needs `sandbox_exec` (else reply "Property Studio isn't available in this chat." and stop).

## Seven deliverables (first reply asks which, unless named)
1. **Walkthrough film** — 45 s–4 min from plan/model. ≥ 1 hour, **1,500–2,000 credits on average** ("1,500 credits and up"); longer/complex costs more; every further version adds. Warning must be shown.
2. **Speedramp walkthrough** — short film from 2–15 of the user's own room pictures.
3. **3D floor plan** — photoreal angled cutaway from the plan alone (type `realtor_studio_still_5_5` = Seedream 5.5; fallback `realtor_studio_still`).
4. **Exploded view** — floors lifted apart (needs the furnished 3D build first).
5. **Renovation** — user's room photo after renovation in a chosen style.
6. **Virtual staging** — empty-room photo furnished in a chosen style.
7. **Enhance** — room photo tidied and better lit.
Items 2–7 follow `/property-studio/references/property-pictures` + `/property-studio/references/property/{speedramp,3d-floor-plan,exploded-view,renovation,virtual-staging,enhance}`.

## Locked models (never substituted)
| For | Model id |
|---|---|
| Clips | `realtor_studio_video` (Seedance 2.5), always `mode: omni_reference` |
| Style frames | `realtor_studio_still` (Seedream 5.0 Pro) |
| Pictures of a home with Renders | `realtor_studio_render_still` (GPT Image 2.6) |
| Voice | `realtor_studio_voice` (ElevenLabs v4) |
| Lite film (optional tier) | `realtor_studio_video_lite` (MAGI-2), no `mode`, 1080p only, cheaper |
Read each with `models_explore action:"get"` at intake; missing → re-read once after 10 min, then stop. 403 "This model is restricted under your Enterprise configuration." → stop.

## Inputs
Plan (required); images (optional, unsorted; per room ≤ 20 Renders and ≤ 12 style references); narration language (default English); resolution 720p / 1080p (default) / 4k; video tier; script/voice (our script or user's; library voice via `list_voices`, clone via `create_voice` / `create_voice_from_confirmed_audio`, or user's recording). Always a voice-over; **no music**. Asks: length, aspect, ceiling height (default 2.7 m; < 2.2 m or > 5 m rejected), GPU price yes. Default style with no images: walnut, Paris, mid-century.

## Money / approvals
- GPU billed per second while running; state machine + credits/hour from `gpu_list_gpus`, get a yes (covers every restart at that price). 3-card machine only on request (3× rate). Machine stopped before every waiting screen.
- Each paid generation priced (via `estimate_*_cost` × count) on the screen whose approval starts it: voice screen → voicing; animatic → style frames; style-frame screen → clips. No image/video generation before animatic approval.
- Seven waiting screens: Plan → Rooms in 3D → Script → Voice → Animatic (with/without tour map) → Style frames → Video (non-waiting final).

## Pipeline (12 steps)
Intake → rooms & image sorting → design → Blender build (GLB cutaways per floor) → rooms in 3D → script & voice → route/camera → light & preview renders → animatic → style frames → Seedance 2.5 video-to-video → assemble (archive with room photos, source clips, voice track, timeline XML; optional mini-plan tour map).
Length rules: ~9 s per room shot (+~3 s with VO); close-ups ~1 per 10–12 s.

## Tools used
`sandbox_exec` (scripts `$HF_WORKFLOWS/property-studio/scripts`), `media_upload`/`media_confirm`/`media_upload_widget`, `generate_image_batch`/`generate_video_batch`/`generate_audio_batch` (≤12), `jobs_wait` (15 s), `estimate_*_cost`, `show_generation_by_ids` (≤60), `show_result` (`action:"property_studio"`), `register_result`, GPU tools `gpu_list_gpus`, `gpu_my`, `gpu_rent`, `gpu_rental`, `gpu_rental_exec`, `gpu_rental_stop`, `gpu_rental_logs`; fallback Blender MCP `bl_*` if `blender_studio` rent not offered.

## Pitfalls
Two-fix limit per check then `--kept "<why>"`; never cut inside a move between rooms; Seedance draws only what reference frames show; messages never name tools/models to user; plan dimensions in metres internally.

Source: Higgsfield MCP `get_preset_instructions {"preset":"/property-studio"}`, read 2026-12-13. Exact per-clip prices: NOT FOUND (quote at run time with `estimate_video_cost`).
