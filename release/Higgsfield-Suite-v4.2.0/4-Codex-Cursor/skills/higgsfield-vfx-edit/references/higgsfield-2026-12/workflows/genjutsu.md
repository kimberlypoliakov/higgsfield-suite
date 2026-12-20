# Higgsfield Genjutsu (`/genjutsu`) — digest

Source: `/genjutsu` (read 2026-12-13). No bundled references listed. Related Genjutsu rules from Katana (`generation.md` G10) noted at the end.

## What it is
Browse/choose Genjutsu presets, apply a named **Genjutsu Style** to the user's video, animate an existing AI Influencer character, recreate a selected video (Home "Recreate"), **transfer motion**, or **replace a subject/object**. Routes through `generate_video` / `execute_preset`; `genjutsu` is NOT a model id.

## Entry paths (alternatives, not steps)
- **Bare `/genjutsu`** or "browse presets": `get_presets({source:"genjutsu", category:"genjutsu"})` once and stop. Widget collects refs, shows settings + price, generates only when the user clicks Generate. Don't ask for media first.
- **Trending/top/popular**: `get_presets({source:"genjutsu", category:"genjutsu-trending"})` (community ranking, user-generated). User must select a specific preset; then resolve exact `preset_id`, keep that preset's model and driving video, check `execution.available`, input schema, readiness, price; `execute_preset` only once refs and budget exist.
- Curated examples: `category:"genjutsu"`; new community presets: `category:"genjutsu-new"`.
- **AI Influencer character sheet, no motion chosen**: `get_presets({source:"genjutsu", category:"genjutsu", initial_inputs:{character_sheet:[{id:"<sheet job UUID>", type:"image_job"}]}})` and stop. Don't build another sheet; don't call generate after opening.
- **Specific preset id, open settings**: `get_presets` with `source:"genjutsu"`, `preset_id`, `initial_inputs`; stop for review (opening ≠ generating).
- **Home Recreate** (`media_reference` video URL + optional `genjutsu_request` title/model/mode): use that video as source/driving reference; example id is a catalog card, not media. Ask for the user's reference images (never use the example's characters). No `open_home`. Import the URL once via `media_import_url`.
- Never infer a new generation from prefilled form state; never duplicate a widget-generated job.

## Genjutsu Styles (restyle every frame; motion/camera/framing kept)
1. Find: `get_presets({source:"genjutsu", category:"genjutsu-styles", query:"<style name>"})` (user's custom styles first, then Higgsfield catalog). Examples: Knitted Yarn World, Rounded Toy CGI, Expressive 2D Animation. Several matches -> ask; none -> browse without query.
2. Collect the user's video, **4–30 seconds**; up to **5 optional reference images** (characters, products, clothes) + optional prompt.
3. Price: `get_presets` with `preset_id:"genjutsu-style:<id>"`, `initial_inputs:{video:["<uuid>"], references:[...], resolution:"720p"}` -> `execution.cost_credits`.
4. Generate only when asked: `execute_preset({source:"genjutsu", preset_id:"genjutsu-style:<id>", inputs:{video, references, resolution, prompt}})`. Never twice; a refused style returns no job.

## Direct motion transfer / replacement (`generate_video`)
- Copy/mimic motion, actions, gestures, dance or **camera motion** from a driving video onto reference-image subjects -> **`hf_mult_motion_control`**.
- Replace/swap an object, product, garment or character in a source video using reference images -> **`hf_mult_replace_object`**.
- User's requested operation overrides the catalog example's original model.
- Params: `model`, `prompt` (user's brief), `medias`: reference images with role `image` + **exactly one** source/driving video with role `video`. Read `models_explore get` for current params first.
- Price-only: `estimate_video_cost` with confirmed media. Full prep: include all refs + the one video, read `input_check` (presence only), reuse `prepared_params`.
- Submit once, `jobs_wait` with `timeout_seconds:15`; widget auto-updates.
- `use_free_gens` NOT available for Genjutsu on this connector. `use_unlim` honored if explicitly requested.
- Multiple independent edited variants of one clip -> `/ad-multiplier` only when asked.
- Unconfirmed attachments: `media_upload_widget` (type `auto`, multiple true) as the only tool that turn; URLs via `media_import_url`.

## Practical Genjutsu notes (from Katana `generation.md` G10 / failure table)
- Prompt: one short sentence, max two, ≤40 words — the media carry identity, appearance, style and choreography. Empty prompt only when a preset contract allows it.
- Motion transfer pricing (historical): ~11 / 7 / 3 cr per second of driving video (1080p / 720p / 480p) (לא אומת 13.12.2026).
- Driving input under ~4 s -> HTTP 422 / rejected: export at 24 fps then ping-pong pad to 96 frames.
- Non-whole-second inputs -> truncated or extended with invented shots: freeze-pad to ceil(seconds).
- 25/30/50/60 fps cuts billed 1.25–2.5× and slowed: re-time to 24 fps before padding.
- Bare photo as image -> background pulled from the photo; prepare a source-aligned still.
- Burned text in driving video -> garbled caption copies; drive shorter parts cut at the reference's cuts.
- Two performers -> second may become a faceless mannequin or roles swap; check roles every take.
- Strobe/1-frame cuts -> shots reordered/merged; drive per cut and assemble in code.
- Wardrobe drift unless the clothing is prepared in the input image.
- Genjutsu is not a moderation bypass; never re-route a refused request.
