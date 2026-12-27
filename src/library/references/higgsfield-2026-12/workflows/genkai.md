# Genkai workflow digest (checked 2026-12-27)

Our own notes. Sources: free `models_explore get genkai_video` and free `get_preset_instructions /genkai` (instructions only, nothing generated). Not priced by us: a quote needs a real video upload, so no live number was taken.

## What it is
Higgsfield Genkai redraws a whole video as an anime film of the same length, with the same action and timing, drawn by Kling 4.5. Model id `genkai_video`. Direction is only `to_anime`.

## Settings (live schema)
- Input video: 3–44 s (required). Up to 10 reference images of characters or places (do not change the price). Use only photos of people who agreed.
- `style_id`: default `modern_tv` (Modern TV Anime). `resolution`: 480p (cheaper draft) or 1080p (default); no 720p. `sound`: `keep` (default) or `generate`. Aspect ratios 9:16, 1:1, 16:9, 21:9, 4:3, 3:4; without one the film keeps the source frame.
- Price depends on the video length (each started second plus one extra second and the character sheet), resolution and references. To generate, `credit_limit` and a new `request_id` are required; a dearer price is refused with nothing charged.

## Flow (from the official instructions)
Own video: price it with `estimate_video_cost`, tell the user the price, style and resolution, ask one yes/no question, then `generate_video` with `credit_limit` and `request_id`. A photo of a person replaces the main character using the prompt token form `<<<video_1>>>` / `<<<image_1>>>`. Gallery presets run through `get_presets source:"genkai"` and `execute_preset`. Opening a gallery never authorizes generation.

## When to pick it
You already have live-action footage and want it as anime with the same motion. For anime from scratch use Anime Studio.
