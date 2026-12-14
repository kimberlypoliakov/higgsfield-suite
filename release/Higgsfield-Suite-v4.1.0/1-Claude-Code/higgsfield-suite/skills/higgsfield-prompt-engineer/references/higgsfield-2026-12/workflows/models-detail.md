# Higgsfield video models — parameter detail (models_explore "get", type video, read 2026-12-13)

Important availability notes for this account at read time:
- `unlim` was `{available:false}` for every model, and the response carried **no "Unlim configs" text**, because the caller has no unlimited allowance right now. Only Seedance 2.5 (`auto` / `seedance_2_5`) has `supports_unlim:true`.
- **Cinema Studio 4.0 creative-control id lists are NOT returned by models_explore.** `get` gives only the parameter names (`era_id`, `camera_model_id`, `camera_lens_id`, `camera_aperture_id`, `pacing_id`, `genre_id`, `light_id`, `color_palette`), with no enumerations. A search for them also returned nothing, and none of the preset workflows read earlier list them either. The ids must come from another source, such as the Cinema Studio UI or a preset workflow. Do not invent ids; leave them null and direct through the prompt instead.

---

## 1. cinematic_studio_video_4_0 — Cinema Studio 4.0 (Higgsfield)
"Cinema-grade video generation with automatic prompt direction and camera, lighting, pacing, genre, era, and color controls."

| Param | Values / range | Default |
|---|---|---|
| mode | t2v, omni_reference, video_edit, video_extension | t2v |
| duration | 4–30 s, whole number | 5 |
| resolution | 480p, 720p, 1080p | 720p |
| generate_audio | bool | **true** |
| bitrate_mode | standard, high | standard |
| extension_mode | backward, forward (required for video_extension only, otherwise forbidden) | null |
| era_id | creative-control id (film era) | null |
| camera_model_id | creative-control id (camera body) | null |
| camera_lens_id | creative-control id (lens) | null |
| camera_aperture_id | creative-control id (aperture) | null |
| pacing_id | creative-control id (montage pacing) | null |
| genre_id | creative-control id (film genre) | null |
| light | preset (Cinema Studio scheme), user (saved lighting preset), custom (placed rig) | null |
| light_id | control id with light=preset; saved preset id with light=user; "custom" for a rig | null |
| light_custom | ordered array, first = key light: `{direction (required), color, brightness:int, diffuse:int}` | null |
| color_palette | `{type: preset or user, id}` | null |

- **light_custom directions (26):** top, bottom, left, right, front, back, top-left, top-right, bottom-left, bottom-right, front-top, front-bottom, front-left, front-right, back-top, back-bottom, back-left, back-right, front-top-left, front-top-right, front-bottom-left, front-bottom-right, back-top-left, back-top-right, back-bottom-left, back-bottom-right.
- **Media:** start_image and end_image (omni_reference only); image_references (max 30 including start and end images); video_references (max 10); audio_references (max 10).
- **Modes:** video_edit is billed by the reference video's duration and ignores duration and aspect ratio. video_extension ignores aspect ratio.
- **Aspect ratios:** auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16.
- **Tags:** cinematic, director, reference, audio/video reference, video-edit, video-extension.
- **Unlim:** not supported.
- **Differences from Seedance 2.5:** essentially the same mode, media and duration contract, plus the Cinema Studio look controls and automatic prompt direction. No 4K and no draft mode.

## 2. seedance_2_5 / `auto` — Seedance 2.5 (Bytedance), the default video model
`get auto type=video` resolves to Seedance 2.5. In `list`, `seedance_2_5` carries the purpose "Only when the user asks for Seedance 2.5"; otherwise pass `auto`.

| Param | Values / range | Default |
|---|---|---|
| mode | t2v, omni_reference, video_edit, video_extension | t2v |
| duration | 4–30 s, whole number | 5 |
| resolution | 480p, 720p, 1080p, **4k** | 720p |
| generate_audio | bool | **true** (set false for silent plates) |
| bitrate_mode | standard, high | standard |
| extension_mode | backward, forward (video_extension only) | null |
| draft | bool: a 480p draft that can be finalized within 7 days; automatically on at 480p unless draft_job_id is set | false |
| draft_job_id | finalizes a completed draft at 4K if 4K is selected, otherwise 1080p (also when resolution is 480p). Renders and bills the draft's full duration; duration is ignored | null |

- **Media:** the same roles as CS 4.0 (start_image and end_image in omni_reference only; image_references max 30 in total; video_references max 10; audio_references max 10).
- **Image roles:** put every image in `image_references` by default (role "image" maps there). Use start_image or end_image only when the shot must open or close on that exact picture, for example an approved keyframe or a continuation.
- **Aspect ratios:** auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16.
- **Unlim:** `supports_unlim:true`, but not available to this account now.
- **Field notes** from the Katana and UGC digests: 16/7/3 cr/s at 1080p/720p/480p (live quote 2026-12-13, 10 s 16:9; 4k 28); output is 24 fps; draft plus finalize costs about 1.19× a direct render; never send audio refs for plates; use `bitrate_mode:"high"`.

## 3. kling4_0 — Kling 4.0 (Kling)
"Generate video from text, ordered keyframes, references, or edit an input video."

| Param | Values / range | Default |
|---|---|---|
| mode | text-to-video, image-to-video, reference-to-video, video-edit | text-to-video |
| resolution | 720p, 1080p, 4k | 1080p |
| dynamic_range | sdr, **hdr** (HDR needs 1080p or 4K) | sdr |
| duration | 3–30 s, whole number | 10 |
| kling_element_ids | up to 7 ready Kling element IDs or reference UUIDs | — |

- **Media:**
  - start_image and end_image, both counted in the 10-image limit.
  - image_references (max 10): ordered middle frames in image-to-video (multi-keyframe), reference images in other modes.
  - video_references (max 5): in video-edit, the base video goes first, then the reference videos.
- **Aspect ratios:** 21:9, 16:9, 9:16, 1:1, auto.
- **No native audio parameter.**
- **Unlim:** not supported.
- **Uses:**
  - It is the engine behind Enhance Video (a 1:1 re-render with a timed brief).
  - It is the only model listed here with HDR and ordered multi-keyframe image-to-video.

## 4. veo3_1 — Google Veo 3.1 (Google)
"Ultra-realistic, top-tier cinematic quality."

| Param | Values | Default |
|---|---|---|
| duration | 4, 6, 8 s | 8 |
| quality | basic, high, ultra | basic |
| variant | veo-3-1-preview (best quality), veo-3-1-fast (faster) | veo-3-1-fast |

- **Media:** start_image only (image-to-video); omit it for text-to-video. No references, no end frame.
- **Aspect ratios:** 16:9 and 9:16 only.
- **Tags:** ultra-realistic, cinematic, quality, audio (native audio is implied by the tag; there is no toggle).
- **Unlim:** not supported.
- **Best for:** short hero shots of 8 s or less with built-in sound. Pick variant `veo-3-1-preview` plus quality high or ultra for final shots.

## 5. cinematic_studio_video_3_5 — Cinematic Studio Video 3.5
No provider or description string was returned.

| Param | Values / range | Default |
|---|---|---|
| resolution | 480p, 720p, 1080p | 720p |
| duration | ≥4 s, whole number (no max stated) | 15 |
| genre | auto, action, horror, comedy, noir, drama, epic | auto |
| generate_audio | bool | **false** |
| enhance_prompt | bool (automatic prompt rewrite) | false |
| prompt_language | en, zh | **zh**: set "en" for English prompts |
| multi_shots | bool, splits the video into shots driven by multi_prompt | false |
| multi_shot_mode | auto (model plans the shots), custom (uses multi_prompt) | custom |
| multi_prompt | up to 6 × `{prompt (required), duration:int}` | — |
| camera_style | classic_static, silent_machine, one_take, epic_scale, intimate_observer, impossible_camera, documentary_snap, raw_chaos, dreamy_flow | null |
| light_scheme | soft_cross, contre_jour, overhead_fall, window, practicals, silhouette | null |
| color_grading | naturalistic_clean, bleached_warm, hyper_neon, teal_orange_epic, sodium_decay, cold_steel, bleach_bypass, classic_bw | null |
| style_prompt | free-form visual style, ≤2000 chars | null |

- **Media:** start_image, end_image, image_references, video_references and audio_references, at most **15 media in total** across all roles.
- **Aspect ratios:** auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16.
- **Unlim:** not supported.
- **Gotcha:** prompt_language defaults to zh, so always send `prompt_language:"en"` with English prompts.
- **Strength:** this is the only model here with explicit enumerated look controls (camera_style, light_scheme, color_grading) plus a per-shot multi_prompt of up to 6 shots.

---

## Related models seen in the same search (for routing)
- **cinematic_studio_3_0** (Cinema Studio Video 3.0): 4–15 s; 480p–4k; genre auto/action/horror/comedy/noir/drama/epic; generate_audio defaults to false; image, start_image and end_image.
- **cinematic_studio_video_v2:**
  - Duration 3–12 s.
  - genre: auto, action, horror, comedy, western, suspense, intimate, spectacle.
  - mode: pro or std; sound: on or off.
  - speedramp: auto, custom, linear, slowmo, speedup, impact.
  - multi_shots supported; cfg_scale 0–1 (default 0.5).
- **cinematic_studio_video** (v1): 5 or 10 s; slow_motion; sound.
- **grok_video_v15:** 2–15 s, 480p–1080p; start_image, ≤7 image_references, 1 audio reference (needs an image ref).
- **hf_mult_motion_control** (Genjutsu): motion transfer, 1–49 image refs plus exactly 1 video ref, 480p–1080p.
  - `hf_mult_motion_control_flash` (Genjutsu Lite): ≤10 images, output capped at 15 s.
- **videoshop_camera_move** (Editing Room Camera Move): re-films a 0.5–30 s clip.
  - mode `move` takes a move_id preset slug; mode `angles` takes an angle object `{azimuth, elevation, shot ws/ms/cu/auto, preset, text, zoom}` or text.
  - render `reference` (a new generation) or `edit` (closer to the clip, priced as an edit).
  - 480p–1080p.
  - Useful for adding the camera energy that Seedance plates lose.
