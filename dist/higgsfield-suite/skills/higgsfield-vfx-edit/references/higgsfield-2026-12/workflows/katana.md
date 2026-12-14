# Katana (`/katana`) — digest

Source: `get_preset_instructions /katana` + references `generation`, `creative-quality`, `stills` (read 2026-12-13).

## What it is
Editing workflow for (a) creative edits of **supplied footage** to a brief, and (b) **reference remixes**: study a reference edit (TikTok/Reels/Shorts-style) frame-by-frame and author a NEW edit for the user's subject in its visual language (rhythm, energy, textures, typography, transitions, music relationships). Not for: analysis alone, standalone subject swap / restyle / motion transfer, ad variants (-> `/ad-multiplier`), or adapting only an ad's persuasive structure.

## Entry / task selection
- Bare `/katana` with no media/brief -> open `get_presets({source:"katana"})` and stop (no question, no generation).
- `/katana/<slug>` = same workflow with that preset's published video as the reference + its CMS prompt as additive context. User request takes precedence. Never guess a slug; unnamed preset -> open gallery so the user picks.
- Explicit Katana + reference video + subject image = full production request even with no text brief (video = edit reference, image = output hero).
- Supplied media + editing brief ("make a sigma edit out of it") = creative edit of the footage itself, not a reference remix.
- Brief with neither reference nor footage -> discover a reference autonomously (TikTok Creative Center, YouTube Shorts search; shortlist up to 3, actually inspect full playback; record popularity evidence with date).
- Attachments with no requested result -> inspect/describe only. Analysis-only stays analysis-only.

## Core rules
- **Every reference deliverable is a remix**, never shot-for-shot rebuild or hero-swap inside the reference footage — even if user says "copy 1:1". Locks (song, opening shot, title, wording) apply only to the locked element.
- Save `analysis/task-contract.json` (`explicit_locks`, `creative_freedoms`, `references`) before planning.
- **Hero wears the clothing from the user's own image in every scene** unless user asks otherwise. Never the reference performer's outfit, never an invented one.
- **Fully autonomous**: no questions, no consent/credit confirmations, no choice menus, no font requests, no "want me to continue?" endings. Progress messages are statements.
- All processing in the Higgsfield sandbox (`sandbox_exec`, engine at `$HF_WORKFLOWS/katana/scripts`, start with `source "$HF_WORKFLOWS/katana/scripts/rr.sh"`). Never local ffmpeg. If sandbox unavailable: free prep only, end with one declarative line.
- One tool search at chat start loading all needed tools (sandbox_exec, get_preset_instructions, get_presets, media_upload/confirm/import_url, generate_image/video (+_batch), estimate_image/video_cost, jobs_wait, show_generations, balance, transactions, get_preferences, create_project, remove_background, show_result). Never search again.
- Context budget: open each reference file once, only when needed (compositing.md at assembly; qa-delivery.md after first full render). After each durable stage run `rr_save` and post `RESUME katana slug=<slug> state=<STATE_URL> stage=<stage> jobs=<id>:<status>,...`. A new chat restores with `rr_restore` and never re-pays listed jobs.

## Spend / budget
- Read budget.md before any paid op. Free analysis first, then a finite plan with quotes via `estimate_image_cost` / `estimate_video_cost` (the `get_cost` quote: no job, no charge). A `generate_*` call is never a price probe.
- One finite cap for the whole workflow (`ledger.py cap`) before the first paid job; never raised automatically. Downstream jobs keep `"<result of LINE>"` placeholders until upstream completes.
- Canary per family first; then remaining independent jobs of one kind in one `generate_*_batch` call (≤12), within plan concurrency (`balance` gives plan; "Rate limit reached: max N concurrent job(s)" gives N).
- Attempts: max 3 per still (registered takes + one documented re-roll per take; a one-take line has 2), one corrective retry per failed video job. Reconcile timeouts against jobs/transactions before retrying (never auto-resubmit after transport timeout: double charge risk).
- Never buy credits/top-up/subscribe.

## Reference analysis (mandatory gate before any paid step)
- Every reference video read **frame by frame**: `analyze_ref.py`, `energy.py map` (-> `analysis/energy.json`: cuts, flashes, shake bursts, camera moves, hits with rates per second), `viewproof.py stamp` + log every page; ledger refuses paid steps until `viewproof.py status` passes.
- Drawn/stylised cuts: `style.py census`; record each cut's medium and the **style owner frame** in `analysis/style.json` (a drawn cut showing a character's face — never a title card or opening frame).
- Records required: `analysis/coverage.json`, `seconds.json` (per-second notes incl. final partial second), `breakdown.json` (format_lock: measured fps, frame count, PTS, audio offset), `motion-reviews.json`.
- Per cut/second: content, subject visibility, camera & subject motion, cadence, text (wording, glyphs, spacing, animation), effects (start/peak/end, direction, intensity, easing, layer order), transitions, audio events. Correct auto cut detection incl. one-frame inserts.
- Don't normalize/crop/transcode the reference master. `output_target` chosen separately in `plan/creative-plan.json`.

## Creative plan
- Concept, causal arc or visual motif, setup/payoff, intentional visual rhymes. Don't force conflict/plot onto product/abstract edits.
- `plan/creative-plan.json`: concept, `output_target` (dims, aspect, fps, duration, audio interval), shot roles (hook, context, hero, action, detail, contrast, payoff...), intended actions & cameras, reusable assets, reference evidence, text & sound plan, and `energy` (where reference's flashes/shakes/moves/hits land on output timeline).
- Routing priority: suitable existing footage / whole-plate editing -> image prep (source frame + supplied identity) -> **Seedance 2.5** when genuinely new motion is needed. Motion transfer only where a specific performance/camera path is required. A still + code can suffice for holds/pans.
- **Energy**: keep the reference's flashes, shakes, punch-ins, zooms, whips, glitches at similar rate/intensity. Generated plates come back calmer (~1/3 of reference camera movement) — put the rest into the EDL as camera work (`shake`, `handheld`, `pan`, `punch`). Also write the energy into prompts with magnitude ("fast handheld push-in", "whip pan left", "hard shaky tracking").

## Model locks
- **New video footage: only `seedance_2_5`** (drafts, retries, extensions too). Never Kling/Veo/Wan/other Seedance to save credits. Only exception: `hf_mult_motion_control` (Genjutsu motion transfer) for a shot needing particular source motion, or a verified Genjutsu preset.
- Location plates: **photoreal look -> `soul_cinematic`** (quality `1.5k`/`2k`, ≤1 input image, ~0.12 cr/image; quote `credits` rounds to 1); **stylised look -> `gpt_image_2_6_flare`** (quality high, 2k; style owner `@image1`, location evidence `@image2`; plan line `"location_plate": true`).
- Every distinct location of a newly generated scene needs its own environment-only plate (no people), reused across shots. Passed to Seedance as separate `role:"image"` media. Never let Seedance invent location from text alone.
- **People check on plates**: Soul Cinema drew a person into 6 of 8 measured plates despite "no people", and ignored cartoon styles (2/2). `faces.py detect` is a free first filter; then visual check. Soul Cinema plate lines register `takes: 2`.
- Photoreal identity input to Seedance = user's photo as supplied or a G1 character sheet (`seedream_5_5` / `soul_2`) — **never a generated hero still or hero-in-location composite** ("slop input"). Stylised identity = accepted keyframe.
- Stills/keyframes: `gpt_image_2_6_flare` (stylised default) or `gpt_image_2_6` "Sunburst" (identity-first); `nano_banana_2_1` cheap secondary fallback; `seedream_5_5` only photoreal identity-first. Explicit `quality: high`, `resolution: 2k`.
- Genjutsu prompts: one sentence, max two, ≤40 words; references carry appearance/motion.

## Seedance 2.5 `omni_reference` (G7/G8) — tested facts
- Params: `model: seedance_2_5`, `mode: omni_reference`, `duration` (integer 4–30), `resolution`, `aspect_ratio`, `bitrate_mode: "high"` (free), `generate_audio: false` (model default is TRUE), `medias` with `role:"image"` entries (composition/style/keyframe, identity, location plate). `start_image` role exists (in omni_reference treated as a reference; pick in-points from returned frames). Default if unset: t2v, 720p, 5 s, 16:9, audio on. `t2v` rejects all reference media.
- **Never send audio refs** to Seedance (audio ref + generate_audio:true -> nsfw 4/4; it re-speaks audio refs).
- Price (live quote 2026-12-13): **16 / 7 / 3 cr/s at 1080p / 720p / 480p** (4k: 28), same for t2v/omni/extension; audio, bitrate, aspect, ref count don't change price. Verified: 10 s 720p 4:3 = 70 cr.
- Output 24 fps. 720p 4:3 = 1112×834 H.264; 1080p 4:3 = 1664×1248 HEVC Main10. 10 s plate = 241 frames.
- Multi-shot plate duration = Σ slots, slot = clamp(2 × needed screen seconds, 2, 4). Continuous routine: ceil(1.6–2 × routine length), must-have beats in first half. Don't pad to 15 s (a past project generated 11× what it used).
- Prompt shape: header (what each `@imageN` is + exhaustive identity/garment inventory "in every shot"), optional prop line, style & scene line, `Shot n (a-bs): role, framing, action`, closing line. Timecodes are **ordering hints** — gestures arrived 1.5–2.7× late in some plates, on time in others; pick in-points from contact sheets.
- Selfie/UGC plate skeleton: capture device; hero (identity ref, user's clothing); location; light; camera/framing; action routine; timestamped beat list; expression & cut structure. Don't ask for "repeat the same routine".
- Avoid backlit silhouettes, specular glints, props into lens, low-angle faces under a threshold/xerox look. "Barely visible smirk" -> coy grin.
- **Draft mode**: `draft: true` bills 480p rate (3 cr/s), output 752×560, finalize within 7 days via `draft_job_id`, finalize always 1080p and full price -> draft+finalize ≈ 1.19× direct 1080p; only pays if >~16% of direct takes would be rejected.
- Re-roll a failed shot as single-shot job of max(4, ceil(2 × slot)) s.

## Stills (keyframe-first, star topology)
1. S1 primary hero keyframe: style owner frame `@image1` + user photo `@image2`. Nothing else generated first.
2. Judge (`prodcheck.py styleframes`, verdict `match`/`rewrite` in `qa/styleframes.json`).
3. S3 secondaries all use the accepted keyframe as `@image1`, photo `@image2`, optional composition frame `@image3`, location plate `@image4`. Never chain secondary->secondary.
- Keyframe prompt order: (1) style owner sentence with 9 concrete descriptors (outline, shading, eyes, nose & mouth, skin, hair, proportions, palette & light, background) — "anime style" teaches nothing; (1b) stylisation lock (likeness via face shape, hair, skin tone, build; construction from the reference; "a drawing, not a photo, not a 3D render"); (2) exclude reference performer's named items; (3) identity owner: photo's face, hair, exactly the visible garments (hidden garments stay unobserved, never named); (4) the shot in 1–2 sentences; (5) rendering lock repeated at end; (6) exclude photo's background/lighting/accessories (earphones, cables...); (7) "No text or lettering anywhere; signs are blank shapes"; (8) no face blending.
- Measured (2026-10-13): gpt_image_2_5 flare best style adherence & repeatability (3/3), obeys text lock; nano_banana_2_1 generic face, composition moves; seedream_v5_pro best likeness but drifts; ideogram_4_5 violates no-text, copies reference character traits; flux_3_image ~7 min per image. Aliases: `nano_banana_pro` served as `nano_banana_2`; `nano_banana_2` served as `nano_banana_flash`.
- A good likeness in the wrong medium is a `rewrite`; right medium + weaker likeness is acceptable.
- Verified: accepted cartoon keyframe + flare beach plate -> one seedance_2_5 omni 720p 5 s shot kept style, design and plate geometry (35 cr).

## Never change faces with code
No crop/paste faces, landmark warps, local face-swap/beauty/restoration, face-only grades. Code may: time, move/scale the whole plate, composite complete generated subjects, whole-shot grades, separate text/graphics. Face fixes only via model regeneration within the plan.

## Typography, music, SFX
- Text planned before generation, rendered as a separate final overlay; choose fonts by glyph geometry; verify glyph coverage. Never ask for fonts. Locked source text: reuse its pixels/outlines.
- Use real recorded music (keep source track if it fits; else a TikTok/stock track). **Never synthesize music/beats/SFX in code.** SFX from bundled CC0 library first (`sfx.py bed`). Lyrics: preserve supplied lyrics/timing as a separate text pass; never fetch protected lyrics.
- Three motion reviews (rhythm/timing; spatial motion & continuity; distinctive detail & polish) before generation, on previews, and on final render — internal, not paid takes.

## Assemble / QA / deliver
- Before final render: `energy.py check` and `prodcheck.py ranges` must pass (no source frame placed twice unless reference repeats; no placement in logic bad ranges; every generated clip has a logic verdict — `prodcheck.py logic`: whole frame every 0.5 s at ≥960 px; hands, props, merging, identity, stray text).
- Before first Seedance job of a family compare accepted stills with reference frames (`prodcheck.py styleframes`).
- Inspect the full output per second; deliver the size-capped file from `deliver.py` (not the near-lossless master); display with `show_result` action `"katana"` (media_id or url). Report actual spend, unresolved deviations; label partial results; end without questions.
