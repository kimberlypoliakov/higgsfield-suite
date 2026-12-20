# Higgsfield Isekai (`/isekai`, model `cameo`) — digest

**What it is.** Replaces the people in a video with the people from the user's photos, keeping the video's motion, camera, framing and sound. Runs on the user's own video or on a gallery template. Model id **`cameo`** (display name "Higgsfield Isekai") via `generate_video`; never pass `isekai` as a model id. Tags: video-to-video, character-replacement, reference. `supports_free_gens: true`.

**When to use (signals).** "Put me/us into this video", "swap the people in this clip with my photos", couple/family/friends story templates, bare `/isekai`.

## Consent (mandatory)
Only photos the user owns or has permission to use. Ask when other real people appear and permission is unclear; refuse non-consenting people; never take faces from search results or catalog examples.

## Entry paths (alternatives)
| Path | Call |
|---|---|
| Bare `/isekai` / browse | `get_presets {"source":"isekai"}` once; say the user can pick a template or send own video + photos; stop. Widget collects photos, shows price, generates on Generate click. |
| Kind of template | categories `isekai` (All), `isekai-individual`, `isekai-couple`, `isekai-family`, `isekai-friends`, `isekai-community` (user-generated; user picks). |
| Gallery template (`isekai:<id>` / `isekai:community:<id>`) | `get_presets {"source":"isekai","preset_id":"isekai:<id>","initial_inputs":{"media":{"<photo field>":["<image uuid>"]}}}` and stop; `execute_preset` only when user asks to generate (never after the widget already submitted). |
| Own video | `generate_video {"params":{"model":"cameo","medias":[{"role":"input_video","value":"<video>"},{"role":"images","value":"<photo1>"},…],"prompt":"<optional ≤2000 chars, @image1…>"}}` — video **4–30 s**, **1–10 photos**, one per person. Without prompt the model decides who replaces whom. |
| Template UUID supplied outside gallery | `generate_video` with `model:"cameo"`, `preset_id`, 1–10 photos, `slots` (`s1`,`s2`… per photo, in order) for templates with roles; community templates take no `slots`; no video, no prompt. Never invent a `preset_id`. |
Never mix own video and template in one run. Read `models_explore {"action":"get","model_id":"cameo"}` before first submission. Wait with `jobs_wait` (`timeout_seconds: 15`); don't submit twice.

## Price
- Run cost = source video length in seconds (rounded up; for a template, the template video's length) × **MAGI-2 per-second credit rate**.
- Free quote (`estimate_video_cost`, model `cameo`, no media): duration 10 → **25 credits**; duration 20 → **50 credits** ⇒ ~**2.5 credits/s** (2026-12-13).
- Gallery template price = `execution.cost_credits` in its `get_presets` detail; absent = unknown, not free. Template descriptions state length, e.g. "Little Reminder" 34 s, "Mirror Swap" 16 s, "Before the Ramen" 100 s, "The Red Riders" 120 s.
- Free generations: only on explicit request and when `free_gens` shows `cameo` left; pass `use_free_gens: true`; source ≤ 30 s; never falls back to credits.

## Gallery snapshot (2026-12-13)
134 templates total. Examples: Little Reminder, Soft Life, First Choice (solo); Mirror Swap, Fire and Calm, The Splash Guard, To Love and Be Loved In Return, They Call This Love, Her, Before the Ramen, Ginkgo Lake Date, Hanok Rain, Poppy Hill Drive, Race Down the Shore, Paris Skate Date (couple: "You, Your partner"); The Ice Wall (Mom, Son), Time-Out for Two (Mom, Son, Dad); Magic Brush, The Red Riders, Fallen Angel (solo).

Source: Higgsfield MCP `get_preset_instructions {"preset":"/isekai"}`, `get_presets {"source":"isekai"}`, `models_explore get cameo`, `estimate_video_cost` (cameo), 2026-12-13.
