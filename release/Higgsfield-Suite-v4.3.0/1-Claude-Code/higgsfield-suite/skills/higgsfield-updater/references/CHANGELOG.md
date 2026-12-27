# CHANGELOG — Higgsfield Suite

## v4.3.0 — 2026-12-27 (weekly update: Genkai, Arena Zero Contest, Sound Effects skill)
- Live catalog (free `models_explore`): 77 video (+1) and 64 image models. New: `genkai_video` (video to anime, 3–44 s, Kling 4.5). New digest `workflows/genkai.md`; models.md and SYSTEM-MAP updated.
- WHATS-NEW: Dec 20–21 changelog items (Sound Effects skill, FLUX.3 Upscaler 60 s, Opus/Sonnet 5.6 in Supercomputer, Arena Code to Video) and the Arena Zero Contest (closes 2027-01-06).
- blog-digest: 12 new posts (3 read in part, 9 UNVERIFIED by title). `/generate` route baseline refreshed (369 routes).
- No price re-quotes this week (Genkai needs a real video to quote); price ladder unchanged. Workflows other than `/genkai` were not re-diffed.
- `learnings/LEARNINGS.md` still empty; nothing promoted. CORE-RULES untouched.

## v4.2.0 — 2026-12-20 (weekly update: Seedance 2.6, Kling 4.5, Muse 2, Anime Studio)
- Live catalog (free `models_explore`): 76 video (+5) and 64 image (+5) models. New: `seedance_2_6`, `seedance_2_6_flash`, `kling_4_5_preview`, `muse_video_2_0`, `animation_studio_video`; image `muse_image_2_0`, `nano_banana_3_layer_separation`, `animation_studio_image/location/prop`.
- Free price quotes (10 s, 16:9): Seedance 2.6 70/160/280 credits (720p/1080p/4k), 2.6 Flash 30 (1080p), Kling 4.5 Preview 25 (1080p) and 10 (480p draft), Muse Video 2 10 (promo to Dec 22), Anime Studio 25 (1080p). Price ladder and TL;DR in MODEL-GUIDE updated.
- Seedance 2.6 is opt-in only; `auto` and all defaults stay Seedance 2.5.
- New digest `workflows/anime-studio.md`; SYSTEM-MAP, WHATS-NEW (Dec 12–19 items), blog-digest (16 new posts) and the `/generate` route baseline (359 routes) refreshed.
- Module 05 model matrix: one row for Anime Studio / Kling 4.5.
- `learnings/LEARNINGS.md` still empty; nothing promoted. CORE-RULES untouched.

## v4.1.0 — 2026-12-14 (public release: course content rewritten)
- All 15 Academy course notes (courses folder) rewritten as our own technique notes. No instructor prompts or near-verbatim passages; each file links to higgsfield.ai/academy.
- Removed the lessons folder (163 captured lesson pages with original prompts) and the references to it from the skills.
- Skills no longer describe course files as "verbatim" or "original prompts".
- Updater rule: never store course/lesson/post content verbatim; paraphrase techniques and link the source.
- Old release folders removed; only the current release is kept.

## v4.0.2 — 2026-12-14 (weekly check, site reachable, no content change)
- higgsfield.ai reachable again. Re-read: changelog (newest entry still Dec 11, already in WHATS-NEW), blog sitemap (393 URLs, every slug already in blog-digest), academy sitemap/catalog, `/generate` route list (345, identical to baseline), community, creators, blogs, Arena, contests.
- Live catalog (free `models_explore`): 71 video and 59 image models, all ids already documented. No additions or removals.
- `learnings/LEARNINGS.md` still has no entries; nothing promoted. No price re-quotes run, so the price ladder is unchanged.

## v4.0.1 — 2026-12-13 (weekly check, no content change)
- Live catalog re-read (free `models_explore`): 71 video and 59 image models, every id already documented; no additions or removals.
- `get_preset_instructions` recipe list read; no new recipes diffed against the digests.
- higgsfield.ai blocked by the run's network policy (proxy 403), so Blog/Academy/Community/changelog/route diff were NOT refreshed this week.
- `learnings/LEARNINGS.md` has no entries; nothing promoted.

## v4.0.0 — 2026-12-13 (Higgsfield Suite: conductor + 11 specialists + weekly self-update)
- One system replaces higgsfield-video-director, seedance-25 and seedance-shotlist-director.
- **Conductor (`higgsfield-master`)** classifies every request via CONTENT-TYPES, asks "prompts / direct production / hybrid", plans, routes to specialists with HANDOFF blocks, gates every paid run with a cost card, enforces the 5-attempt change-direction rule and workflow-fit review.
- **11 specialist skills + 12 Claude Code agents:** prompt-engineer, film, characters, image, marketing, brand-graphics, shorts-social, vfx-edit, audio, agentic, updater.
- **Shared golden rules (CORE-RULES)** in every skill.
- **Per-model prompt cards** (module 17) from official sources only; NOT FOUND where undocumented. Mask colour conflict documented (Ideogram black = edit; Nano Banana 3 / FLUX 3.1 white = edit).
- **New official workflow digests:**
  - Marketing and graphics: product-photoshoot, brand-asset-creation, thumbnail-generation, ads-studio, faceless-video, monsters, photo-to-3d-model, galleries.
  - Studios and tools: shorts-studio, content-factory, musical-cards, property-studio, editing-room, isekai (model `cameo`), audio-studio, image-tools, video-tools, agentic-gpu-apps, mcp-integrations.
  - SYSTEM-MAP of every site menu item.
- **Official Higgsfield skills repo** (MIT) included as playbooks (brandkit, faceless-video, generate, marketplace-cards, product-photoshoot, soul-id, video-explainer, youtube-thumbnail, COOKBOOK).
- **Community/Academy research from higgsfield.ai** (references/community/).
- **Prices re-verified against live quotes.** Seedance 2.5 at 1080p is 16 cr/s (was listed as 12); 4K is 28 cr/s.
- **Learning journal** (learnings/LEARNINGS.md) with promotion of confirmed lessons; weekly updater (read-only, no credits) diffs the catalog and site, cleans stale content, rebuilds, validates and reports.
- **Single-source build** (src/build.py) with link and Seedance-2.0 validation; packaging for Claude Code (plugin + marketplace), claude.ai (12 zips), ChatGPT/Gemini (instructions + 8 knowledge files) and Codex/Cursor.


## v2.1 (higgsfield-video-director) — 2026-12-13 (full model guide)
- **Seedance 2.0 removed from use**: new rule 12 (never pick `seedance_2_0` / `_mini`); catalog entries marked NOT USED; course notes and lesson transcripts now name Seedance 2.5 (each affected course note says it was filmed on 2.0).
- New `higgsfield-2026-12/MODEL-GUIDE.md`: every one of the 71 video and 59 image models in the live catalog, "why it is the best / when to pick it", key specs, and per-second / per-image prices from free quotes.
- Deep sections: **Happy Wan / Happy Wan Prime** (2–45 s, 50 image refs, edit/extend, 4 vs 6.5 cr/s at 1080p, prompt order from /short-drama) and the **GPT Image family** (GPT Image 2 vs 2.5 vs 2.6 Sunburst vs Flare; GPT Image 2 = 1 ref, default quality low, 7 cr at 2k high, Unlimited-eligible).
- Seedance 2.5 Edit noted as 480p–720p on the site; Seedance 2.5 Flash Edit added as the cheap edit.
- Image catalog coverage raised from the first 40 to all 59 models.

## v2.0 — 2026-12-13 (sync with the live Higgsfield catalog)
- Default video model Seedance 2.0 → **Seedance 2.5** (4–30 s, up to 4K, 30 image / 10 video / 10 audio refs).
- New iteration loop: **480p draft → 4K final from the same draft** (`draft_job_id`, 7 days).
- Beats may run 16–30 s with a timestamp script (new FORMAT MODE).
- Native **video_extension** and **video_edit** replace re-generation for continuations and single-layer fixes (new §7.5).
- New shot model matrix (§5.2): Seedance 2.5, Cinema Studio 4.0, Kling 4.0 (HDR/4K/keyframes), Kling 3.0 Omni multi-shot, Veo 3.1, Intone, Genjutsu, Flash/MAGI-2 for cheap passes.
- Asset table updated: Soul 2.0 faces, GPT Image 2.6 sheets/products, Seedream 5.5 edits, Nano Banana 3, FLUX 3.1 boxes, Soul Location, Cinema Studio Image 2.5, 3D Jutsu Angles.
- Official Higgsfield workflows wired in: /character-sheet, /higgsfield-enhance-video, /sfx, /dubbing, /video-montage, /katana, /genjutsu, /3d-jutsu, /ad-multiplier, /ugc-video, /short-drama.
- New post chain (§8.2): montage → Kling 1:1 enhance → upscale → deflicker/fps → HDR → SFX mastering → dubbing.
- New modules: §14 PREVIZ (3D Jutsu), §15 TALK (Intone, Lipsync 3), §16 Cinema Studio 4.0 camera controls.
- New references: `higgsfield-2026-12/` (catalog + workflow digests), `seedance-25/` (full 2.5 guide).
- New agent rules 9–11: diff the catalog per project, confirm credits before paid generations, load the official workflow first.

## v1.0 — 2026-08
Initial SOP from 15 Higgsfield Academy courses, 46-move prompt bank, 163 lesson transcripts.
- §17 field notes from the official workflows: Seedance costs, camera-energy loss, timestamp drift, plate rules; §16 corrected (Cinema Studio 4.0 control ids are not published).
