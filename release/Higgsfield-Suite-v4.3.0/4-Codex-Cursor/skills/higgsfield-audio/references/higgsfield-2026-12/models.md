# Higgsfield model catalog — snapshot 2026-12-27 (video 77, image 64 models)

> **See also `MODEL-GUIDE.md`** — why each of the 77 video / 64 image models is the best pick, with prices.

Pulled live from the Higgsfield MCP (`models_explore`). Model ids are the exact
`model` values for `generate_video` / `generate_image`. Catalogs change: before a
project, re-run `models_explore action:list type:video` and `type:image` and diff
against this file.

---

## 1. VIDEO — generation

### Seedance 2.5 — `seedance_2_5` (= `auto`, the platform default)
- Modes: `t2v` · `omni_reference` (image/video/audio refs) · `video_edit` (edit one
  ref video, billed by its length; duration/aspect ignored) · `video_extension`
  (`extension_mode: forward|backward`, output follows the source aspect).
- Duration 4–30 s (whole). Resolution 480p / 720p / 1080p / 4k. Default 720p.
- **Draft → final:** `resolution: 480p` (or `draft: true`) makes a cheap draft that
  can be finalized within 7 days with `draft_job_id` → renders the draft's full
  duration at 4K (if 4k selected) or 1080p. Duration param ignored on finalize.
- `bitrate_mode: high` for delivery. `generate_audio` default true.
- Media roles: `image_references` (DEFAULT for every image: subjects, characters,
  products, style; role `image` maps here) · `start_image` / `end_image` ONLY when the
  clip must open/close on that exact picture (approved keyframe, continuing the
  previous shot) · `video_references` (≤10) · `audio_references` (≤10). Max 30 images
  across image_references+start+end.
- Aspect: auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16.
- Cost (live quote 2026-12-13, 10 s 16:9): 28 / 16 / 7 / 3 credits per second at 4k / 1080p / 720p / 480p; draft + finalize ≈ 1.19× a direct render. Output 24 fps.

### Seedance 2.5 Flash — `seedance_2_5_flash`
Same modes as 2.5, 4–30 s, **480p/720p only**. Cheap blocking / iteration passes.

### Seedance 2.6 — `seedance_2_6` (opt-in; `auto` is still Seedance 2.5) — added 2026-12-20
- Catalog `purpose`: "Only when the user asks for Seedance 2.6". Source: https://higgsfield.ai/blog/seedance-2-6-on-higgsfield (2026-12-18), changelog 2026-12-18.
- Modes `t2v` · `omni_reference` · `video_edit` · `video_extension` (`extension_mode: forward|backward`). Duration 4–30 s, 720p/1080p/4k (default 720p), `generate_audio` default true, `bitrate_mode: standard|high`, aspect auto/21:9/16:9/4:3/1:1/3:4/9:16.
- Media roles like 2.5: `start_image`, `end_image`, `image_references`, `video_references`, `audio_references`. Up to 50 refs (30 images, 10 videos, 10 audio) per the blog.
- Live quote 2026-12-20, 10 s 16:9: **70 / 160 / 280 credits at 720p / 1080p / 4k** (blog: 80 at 720p on Dec 18; trust the live quote).
- ByteDance claims (not tested by us, UNVERIFIED): better prompt following for action + camera + dialogue sequences, steadier fast motion, better edit/extend.

### Seedance 2.6 Flash — `seedance_2_6_flash` — added 2026-12-20
Same modes as 2.6, 4–30 s, **720p/1080p** (2.5 Flash was 480/720p), up to 20 refs (10 images, 5 videos, 5 audio) per the blog. Live quote 10 s 16:9: **30 credits at 1080p** (blog: about 62–67% cheaper than 2.6).

### Kling 4.5 Preview — `kling_4_5_preview` — added 2026-12-20
- Catalog `purpose`: "Only for an anime video from text alone, or when the user asks for Kling 4.5." Sources: https://higgsfield.ai/blog/kling-4-5-on-higgsfield (2026-12-14), changelog 12-14 and 12-17 (Reference mode, up to 6 images mentioned with `@`; the blog says up to 10 refs, so use the live schema).
- Duration **3–45 s**, `resolution: 480p|1080p` (default 1080p), `draft: true` + `draft_job_id` (480p draft, then render at 1080p), `prompt_mode: director|precision`, `batch_size`. Media roles: `start_image`, `end_image`, `image_references`. No video refs, no video edit, no 4K (use Kling 4.0 for those). Native audio.
- Live quote 10 s 16:9: **25 credits at 1080p (2.5/s), 10 credits as 480p draft**. Blog: 45 s draft 45, 45 s 1080p 112.5.
- Strong in anime action and long multi-shot prompts with per-shot time ranges; weaker in realism/CG (blog, vendor view).

### Muse Video 2 — `muse_video_2_0` (Meta) — added 2026-12-20
Modes `generate | video_edit | video_extend`, 4–30 s, **720p only**, sound always on, aspect 16:9/9:16/4:3/3:4/1:1/21:9; refs up to 20 images, 5 videos, 5 audio (blog). Strong at acting and dialogue, weak at action and object handling (vendor blog). **Promo price 1 credit/s until 2026-12-22** (live quote 10 s = 10 credits); expect a higher price afterwards. Source https://higgsfield.ai/blog/muse-2-0-on-higgsfield.

### Higgsfield Genkai — `genkai_video` — added 2026-12-27
Video-to-video: redraws your own 3–44 s video as an anime film (same action and timing, by Kling 4.5). 480p draft or 1080p, up to 10 image refs, keeps or regenerates sound. See workflows/genkai.md.

### Anime Studio — `animation_studio_video` — added 2026-12-20
Dedicated anime video model of the Anime Studio tool (`/anime-studio`, MCP `/anime`). 3–45 s, 480p (default) or 1080p, `fps` 8/12/16/24, `style` (31 anime styles), `palette`, `tempo`, `direction` (genre), `language` (ja default; en), sound on, batch 1–4, `draft_job_id`, aspect 16:9/9:16/1:1/4:3/3:4/21:9. Refs: `start_image`, `end_image`, `image_references` (up to 10). Live quote 10 s 1080p 16:9: **25 credits**. Workflow digest: `workflows/anime-studio.md`.

### Seedance 2.0 / 2.0 Mini — NOT USED
Still in the catalog (`seedance_2_0`, `seedance_2_0_mini`) but this skill never uses them: always Seedance 2.5 (or 2.5 Flash for cheap passes).

### Cinema Studio 4.0 — `cinematic_studio_video_4_0`
Cinema-grade with automatic prompt direction + **creative controls**: `era_id`,
`camera_model_id` (body), `camera_lens_id`, `camera_aperture_id`, `pacing_id`,
`genre_id`, `light` (preset | user | custom rig with key-first ordered sources),
`light_id`, `light_custom`, `color_palette`. Modes t2v / omni_reference /
video_edit / video_extension. 4–30 s, **max 1080p**. Up to 30 images, 10 videos,
audio refs. The id lists are NOT returned by the API (checked 2026-12-13): never invent ids;
leave them null unless copied from the Higgsfield UI. No draft mode.

### Cinematic Studio Video 3.5 — `cinematic_studio_video_3_5`
4 s+ (default 15), ≤1080p. `genre`, `camera_style` (classic_static,
silent_machine, one_take, epic_scale, intimate_observer, impossible_camera,
documentary_snap, raw_chaos, dreamy_flow), `light_scheme` (soft_cross,
contre_jour, overhead_fall, window, practicals, silhouette), `color_grading`
(naturalistic_clean, bleached_warm, hyper_neon, teal_orange_epic, sodium_decay,
cold_steel, bleach_bypass, classic_bw), `style_prompt`, `multi_shots` with
`multi_prompt` (≤6 shots, auto|custom). Note `prompt_language` default `zh` → set
`en`.

### Cinema Studio Video 3.0 — `cinematic_studio_3_0`
"Most advanced cinema-grade model" tag, 480p–**4K**, `genre`, audio off by default.
Text-driven, no media roles exposed.

### Kling 4.0 — `kling4_0`
Modes: text-to-video · image-to-video (ordered keyframes: start, middle frames via
image_references, end) · reference-to-video · video-edit (base video first, then
ref videos, ≤5). 3–30 s (default 10). 720p / 1080p / **4K**. `dynamic_range: hdr`
(1080p/4K only). `kling_element_ids` (≤7 saved Elements). Aspect 21:9/16:9/9:16/1:1/auto.
**Kling 4.0 Flash** `kling_4_0_flash`: 720p, 3–20 s, fast.

### Kling 3.0 Omni family
- `kling_o3_image_reference`: ≤7 ref images, 3–15 s, std/pro/4k, `multi_shots` +
  `multi_prompt` (ordered shot prompts with durations), sound on/off.
- `kling_o3_flf`: first/last frame, same params.
- `kling_video_edit` (3.0 Omni Edit): one source video + ≤4 ref images, up to 4K.
- `kling3_0_motion_control`: one image driven by one motion video; std/pro;
  `background_source` input_image|input_video.

### Google Veo 3.1 — `veo3_1`
4/6/8 s only. `quality` basic/high/ultra, `variant` veo-3-1-preview (best) |
veo-3-1-fast. Start image optional. 16:9 / 9:16. Native audio. Ultra-realistic,
best for short hero beats. `veo3_1_lite`: budget, start+end frame.

### Gemini Omni Flash 1.2 — `gemini_omni_flash_1_2`
Modes text/image-to-video, reference-to-video (≤7 images, ≤3 videos), edit
(3–15 s source), **extend** (adds 3–10 s to a 1–30 s clip). 360p–4K. Native audio.

### FLUX 3 Video — `flux_3_video`
5–20 s, 720p / 1080p / 2K / **4K**. start/end frame + ≤10 ordered intermediate
frames (storyboard), **video continuation** from a source's final frames,
synchronized speech/SFX/ambience. `flux_3_video_edit`: text edit of first 15 s,
1 credit/s. Note: FLUX's filter refused fight/fire footage that Kling accepted.

### Wan 3.0 / 3.0 Prime — `wan3_0`, `wan3_0_prime`
2–30 s (−1 = smart duration, unlim only), ≤1080p, `enable_thinking` (better
adherence), ≤10 image, ≤5 video, ≤5 audio refs, first/last frame.
**Happy Wan / Prime** `happy_wan(_prime)`: 2–**45 s**, generate / video_edit /
video_extend, ≤50 image refs, ≤10 videos. `wan2_7`: audio-synced, 2–15 s.

### Others
- `magi_2` MAGI-2: low cost, native audio, 4–30 s, fixed 1080p, seed, slower.
- `minimax_h3`: 2K, 4–15 s, batch 1–4, keyframes + refs. `minimax_h3_max`.
- `grok_video_v15` (2–15 s ≤1080p), `happy_horse_video`, `kling3_0`, `kling2_6`,
  `wan2_6`, `minimax_hailuo` — secondary.

## 2. VIDEO — specialised / edit / post

| Model id | Job |
|---|---|
| `intone` (Higgsfield Intone) | Talking heads: 1–2 characters speak 1–6 voice recordings (2–30 s total), optional location image, up to 5 staged shots; or lip-sync an existing video to one recording. 21:9…9:16, ≤1080p, high bitrate default. |
| `sync_so` (Sync Lipsync 3) | Re-sync lips of a video to an audio track; segments, active-speaker selection, `sync_mode`. |
| `hf_mult_motion_control` (Genjutsu) / `_flash` | Motion transfer: one reference video drives subjects of 1–49 images. |
| `hf_mult_replace_object` (Genjutsu) / `_flash` | Replace objects in a 4–30 s video from 1–30 ref images (Lite to 4K). |
| `cameo` (Higgsfield Isekai) | Replace the people in a 4–30 s video with people from photos (consent required). |
| `videoshop_edit` | Editing Room: prompt-edit one 0.5–30 s clip, optional box `selection`. |
| `videoshop_relight` | Relight a clip with placed lights (1–4), keyframed, from words or an image; quick `nudge`. |
| `videoshop_camera_move` | Re-film a clip with a camera-move preset or a new angle (azimuth/elevation/shot size); `render: edit` stays closer to source. |
| `videoshop_genjutsu` | Swap an object in a clip from images. |
| `draw_to_video` | Sketch + driving video → animation. |
| `reframe` | Re-aspect a video. |
| `topaz_video` | Upscale to 1080p/2160p. `bytedance_video_upscale` 1080p/2K/4K. `video_upscale`. |
| `topaz_hyperion_2_5` | **SDR → HDR**, output ProRes (MOV) / H.265 / EXR, same size & fps. |
| `fps_boost` | Frame interpolation to 16–120 fps (bytedance ≥24 / topaz ≤100 MiB). |
| `video_deflicker` | Remove flicker. |
| `sam_3_video` | Background removal / segmentation mask. `video_background_remover`. |
| `depth_anything_video` | Depth map (grayscale/turbo…, side-by-side option). |
| `dubbing`, `voice_change` | See workflows. |
| `marketing_studio_v2_video` | UGC / 2D motion / hypermotion / product_link / ad_reference / app_video. |
| `marketing_studio_v2_reference2video` | Recreate a reference video with your character + product. |
| `ad_multiplier`, `ad_multiplier_v2` | Multiply one ad into variants. |

## 3. IMAGE (asset stage)

| Model id | Use (per Higgsfield's own routing `purpose`) |
|---|---|
| `gpt_image_2_6` (= image `auto`) | **Default** image model: photos, product shots, edits, exact text, design; also native GIF/SVG. quality up to `max`, 1k/2k/4k, ≤16 refs, transparent bg. Used by Higgsfield for **Realism character sheets (16:9, 2K)**. |
| `muse_image_2_0` | Meta Muse Image 2 (added 2026-12-20): text-to-image, Edit (1 image), Composition (2–10 refs), 1k/2k PNG, batch 1–4; strong at faithful edits, weak with very short prompts. Live quote 2k ≈ 0.25 credit. |
| `nano_banana_3_layer_separation` | Nano Banana 3 Layer Separation (added 2026-12-20): splits an image into `layer_count` layers, 1k/2k/4k. Not yet read in detail. |
| `animation_studio_image`, `animation_studio_location`, `animation_studio_prop` | Anime Cast / Locations / Props of Anime Studio (31 anime styles, 1k/2k/4k). Used inside the Anime Studio workflow. |
| `soul_2` | New photoreal person from text (influencer, editorial, fashion portrait); **character faces** for Realism/90s. 3:4. `style_id` from Soul presets, `soul_id` for trained identity. Not for edits or keeping a face from a ref. |
| `seedream_5_5` | **Character sheets** (non-Realism styles), outfits, and edits of a supplied image that must keep everything untargeted unchanged, incl. face edits on real photos. 1k–4k, transparent PNG. |
| `nano_banana_3` | 8K, SVG, transparency, ≤14 image refs + ≤10 **video refs**, masked edits (white edits/black keeps). |
| `nano_banana_2_1` | New cartoon / illustrated character. |
| `nano_banana_pro` | Still available: text, diagrams, edits, ≤14 refs. |
| `soul_cinematic` (Soul Cinema) | Cinema-grade stills/concept art, 21:9, `soul_id`. |
| `cinematic_studio_2_5` | Cinematic stills up to **4K**, 21:9. |
| `soul_cinema_studio` | Soul cinema with `style_id`, `custom_reference_id`, refs. |
| `soul_cast` | Consistent cinematic character identity (16:9). |
| `soul_location` | Environments / locations, 21:9 and 9:21. |
| `flux_3_1_image` | Edits with mask + **bounding boxes** to place/move objects (≤32), ≤10 refs, 4K. |
| `kling_image_4_0` | 2K/4K/**8K**, `kling_element_ids`. |
| `flux_2_pro_outpaint` | Per-side outpaint/crop in pixels. |
| `nano_banana_2_shots` | Expand one image into multiple shots (coverage from a still). |
| `3d_jutsu_angles` | New camera angles of a location (Seedream 5.0 Pro based). |
| `recraft_v4_1` | Logos, vectors, icons, brand assets. |
| `ideogram_4_5` | Typography-heavy images. |

## 4. AUDIO
- `seed_audio` / Seed Audio 1.5: SFX generation (one isolated sound per request),
  dubbing voices.
- Epidemic Sound library through `search_sound_effects` / `download_sound_effect`
  (no credits) — first choice for SFX.
- `create_voice` / `list_voices`: cloned and preset voices.
