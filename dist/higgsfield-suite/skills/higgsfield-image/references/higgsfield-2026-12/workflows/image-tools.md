# Image feature tools (Inpaint, Relight, Soul Moodboard, Mangaka, Upscale, Outpaint, Remove BG, Soul ID, AI Influencer) — digest

## Inpaint (masked local edit)
`/inpaint` command: NOT FOUND (generic fallback). Mask-capable models from `models_explore search`:
- **`flux_3_1_image`** (FLUX 3.1 Image): `image_references` ≤10 (≤9 with mask; first = image being edited) + `mask` (white = may change, black = keep; output keeps first image size); `bounding_boxes` ≤32 (place/move objects, fractions 0–1); `mode` `fast|quality`; `resolution` 1k/2k/4k; batch 1–4.
- **`ideogram_4_6_precise_edit`**: original first + ≤4 refs (≤3 with mask); `mask` **black edits, white preserves** (opposite of FLUX); `context_window` (`auto`/`none`/box, min edge 256 px, max area 4096²); quality low/medium/high.
- **`nano_banana_3`** (Nano Banana 3): masked edits, **white edits, black keeps** (same as FLUX; see `models.md`).
- Default editing model `auto` = **GPT Image 2.6** (`gpt_image_2_6`): `image_references` ≤16 (none for SVG), quality auto…max, resolution 1k/2k/4k, `background` transparent option, output png/jpeg/webp/gif/svg. No mask role on Higgsfield: prompt-only edits ("change only X, keep everything else").

## Relight
- `/relight` resolves to the **Marketing Studio preset "Relight"** (`preset_id 92368425-056b-4996-bb84-fe7208bc2f38`; inputs `product_media_id` (required), `prompt` ≤5000, `brand_url`). Open with `get_presets {"source":"marketing_studio","preset_id":"92368425-…"}`; `execute_preset` only on explicit generate.
- Video relight: Editing Room `relight` action / model `videoshop_relight` (clip 0.5–30 s; placed lights 1–4, `keys`, `nudge` brighter/darker/warmer/cooler/stronger/subtler, or an image to take light from) — see `editing-room.md`.
- A standalone image-relight model: NOT FOUND.

## Soul Moodboard / Soul styles
`get_presets {"source":"soul"}` browses Soul 2.0 styles: user's own custom presets (**moodboards**, incl. ones added from a share link) first, then curated catalog. Item `id` = `style_id` for `generate_image` / `generate_image_batch` with `model:"soul_2"`; never `execute_preset`. Style can combine with `soul_id` but NOT with medias/image refs. `/soul-moodboard` command: NOT FOUND; creating a moodboard via MCP: NOT FOUND. See `galleries.md`.

## Mangaka
`/mangaka` command and a manga-specific model: NOT FOUND (search "manga" returns only GPT Image 2.6).

## Upscale image — `upscale_image`
`params`: `image_id` (confirmed upload or image job), **required source `width` + `height`**, `resolution` `2k|4k` (default 4k), `provider` `bytedance` (only). `get_cost: true` preflights a flat cost without a job. No prompt/count.

## Outpaint / expand — `outpaint_image`
`params`: `image_id`, `aspect_ratio` (`auto|1:1|3:2|2:3|4:3|3:4|4:5|5:4|9:16|16:9|21:9`, default **21:9**), optional `width`+`height` together; `get_cost: true` estimates. Model alternative: **`flux_2_pro_outpaint`** — per-side `expand_top/bottom/left/right` (−8192..2048 px; negative crops; all-crop served locally for free), exactly one source image. Video equivalent: `reframe` (see `video-tools.md`).

## Remove background — `remove_background`
`params`: `media_id` (upload or job), `media_type` `image|video` (matching remover auto-selected); optional `run_id`. No prompt/count/style. Price: NOT FOUND (no preflight).

## Soul ID Character (trained identity)
- Guided: `soul_train_wizard` (UI clients; opening ≠ training; user presses Generate; returns `soul_id`). Headless fallback chain: `media_upload` → `show_characters(action:'train')` → `show_characters(action:'status')` → `generate_image`.
- `show_characters`: `list` / `train` (name + **5–20 images**, ~10 min) / `status`; `type` `soul_2` (default) | `soul_cinematic` | `soul` (legacy).
- Usable ONLY with **`soul_2`** (Soul V2) and **`soul_cinematic`** (Soul Cinema); ONE `soul_id` per generation. Multi-person shots / other models → **Elements** (`elements_create`, `elements_search`; `<<<UUID>>>` placeholders).
- Ambiguity guard: for "use my face / digital twin" ask Train Soul vs Save as Element first. Training price: NOT FOUND.

## AI Influencer (character sheets)
- Flow: `ai_influencer_get_options` (traits) / `ai_influencer_list_presets` (39 presets; each has `recreate.params`) / `ai_influencer_get_settings(job_id)` → **`ai_influencer_prepare`** (design + exact credit quote, no job; `batch_size` 1–4; ≤1 identity image in `medias`, ≤3 Style refs in `item_medias`; `randomize` default true; `randomize:false` defaults tier `freak`) → **`ai_influencer_generate`** with unchanged params + `max_credits` (rejects prices above it). Free-only: `use_free_gens:true`, `max_credits:0`, never falls back. Combined alt tool: `build_ai_influencer` (`options|presets|recreate|quote|submit`).
- Tiers: `normal`, `freak` (Bold), `total`, animals `insects`, `frogs`, `cats`, `dogs`, `capybaras`, `birds`.
- Trait groups (max picks): gender(1: female, male, trans_man, trans_woman, non_binary), body_type(1: slim, athletic, muscular, curvy, heavy, ultra), hair(1: bald, buzz, bowl, mullet, braids, pigtails, afro, punk/Mohawk, long, short), hair_colour(1; 13 colours), aesthetic(1: retro, sporty, y2k, theatrical, goth, suits, streetstyle, casual), ethnicity_origin_base(1; human tiers), age(1: adult, mature, senior), skin_tone(1; 8), height(1), proportions(2), freak_head(1), freak_neck(1), eye_shape(1), eye_color(1), freak_face(4; slot-limited), facial_hair(1), distinctive(2; 14 options), accessory(3).
- After a sheet completes: offer Genjutsu animation; with agreement open `get_presets {"source":"genjutsu","category":"genjutsu","initial_inputs":{"character_sheet":[{"id":"<job>","type":"image_job"}]}}`. Does not train a Soul or make video. Explicit sheet requests use `/character-sheet` (`character-sheet.md`).

Source: Higgsfield MCP tool descriptions (`upscale_image`, `outpaint_image`, `remove_background`, `soul_train_wizard`, `show_characters`, `ai_influencer_*`, `build_ai_influencer`, `get_presets`), `models_explore search` (manga / inpaint / relight), `get_preset_instructions` (`/relight`, `/inpaint`, `/mangaka`, `/soul-moodboard`), `ai_influencer_get_options`/`list_presets`, 2026-12-13.
