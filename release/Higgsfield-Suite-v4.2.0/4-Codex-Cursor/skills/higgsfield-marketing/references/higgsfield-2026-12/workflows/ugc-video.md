# UGC Video (`/ugc-video`) — digest

Source: `/ugc-video` + references `boards`, `duration`, `ugc-clip` (read 2026-12-13). Many more format/prompt refs exist (formats/review|product|unboxing|try-on|tutorial|website, monologue-craft, ugc-board, ugc-character, soul-v2-ugc-character, website-capture, saas-*, etc.).

## What it is
One shared pipeline, six format profiles — pick exactly one from intent (default **review**):
| Format | Result |
|---|---|
| review | consenting/generated adult creator demonstrates a product or tells a supplied story (product optional) |
| product | product is the hero, off-screen native voiceover, no on-camera speaker |
| unboxing | visible creator opens packaging and reacts |
| try-on | creator wears an item, demonstrates fit/texture |
| tutorial | creator demonstrates use with on-screen **Step N** labels |
| website | real captured website/app screenshots with a presenter |
A product URL identifies the product; it doesn't imply website format. Excludes: scripts/text plans only, generic ads, stills, footage edits, testimonials, impersonation. Silent product-only commercials -> ordinary generation.

## Runtime contract
- Batch tools for headless stages: `generate_image_batch` / `generate_video_batch`, each request `{index, params}`, `count:1`, ≤12 per call; stable indices across retries. `jobs_wait` ≤12 jobs, `timeout_seconds:15`; poll only active jobs; never pass a `submission_failed` entry without job_id. Retry only failed indices.
- Every call carries the run's `run_id` in params. Finish with `register_result` kind `ugc_video`.
- Locked model unavailable -> report and stop that phase (no substitution).

## Pipeline
1. Format-specific intake & safety gates before spending; reuse supplied creator/product assets; never invent a product in productless review.
2. **Duration planning**: integer target ≥4 s (never assume 15). Each Seedance clip 4–15 s. `plan_duration.py` gives minimum clip count: 16 -> 12+4; 19 -> 15+4; 31 -> 15+12+4; 46 -> 15+15+12+4.
3. Read the format's prompt references. Approved claims are an allowlist; never fabricate personal use, endorsements, results, measurements or reviews.
4. **Physical formats — board execution**: GPT Image 2.6 Sunburst (`gpt_image_2_6`, 2k, quality high) board -> **Seedream 5.5 cleanup** -> visual inspection -> Seedance 2.5. Boards are **21:9 strips with inner 9:16 shots**; review/try-on have 8 slots, product/unboxing/tutorial 4. Board K uses locked product/creator + inspected cleaned previous board, sequentially. Cleanup: `seedream_5_5`, count 1, 21:9, 2k, raw board as image input, prompt: "KEEP EXACTLY the framing, composition, slot layout, camera distances, poses, identity, body, product geometry and real label. Change only micro-realism: natural skin/material texture, gentle daylight and fine sensor noise, authentic phone photo, deep focus. Preserve face proportions exactly. Avoid waxy skin, beauty filters, oversaturation, HDR glow, oversharpening and cinematic bokeh. No added watermark or text. Preserve existing tutorial Step N headings exactly." Only the inspected cleaned board seeds the next board/video; never fall back to the raw board.
5. Clips: **`seedance_2_5`, `mode:"omni_reference"`, `generate_audio:true`** (native speech — no separate TTS), `aspect_ratio:"9:16"`, `resolution:"1080p"`, duration = clip seconds, medias = board (role image), character (image), product (image, omit if none). Submit ≤6 per `generate_video_batch`.
6. Inspect clips (identity/product continuity, duration, framing, speech, text: only tutorial Step N labels allowed).
7. Assembly + optional captions via `/video-montage`.
Failures: timeouts = unknown (poll first); moderation stops the dependent path (no provider switch / identity regen / T2V bypass).

## Seedance UGC clip prompt rules (ugc-clip reference) — highly reusable
**Key insight**: one 9:16 clip renders **8 internal hard cuts** (one per board slot). A boundary becomes a crisp cut only when adjacent beats are visually far apart (different POV + distance band + action); low-delta neighbours morph. Never let two consecutive cuts share both POV and distance band. The written prompt is the primary signal; a sparse prompt makes Seedance copy board panels stiffly — keep it dense with motion, breath, micro-expressions.

**Structure**:
```
Style & Mood: UGC iPhone aesthetic, [light], [SELFIE: front-facing camera, intimate handheld feel | STATIC: locked-off static camera, completely static, frozen frame | MIXED: ...], social media vertical format.
Narrative Summary: [1 sentence + register calibration phrase]
Dynamic Description:
Cut 1 (0-Xs) — [FRAMING] [POV]: [action, hand allocation, 2+ micro-behaviors, expression]. Hard cut to.
... Cut 8 (Ys-end) — ...
Static Description: [setting, props, light direction]
Audio: She speaks to camera, iPhone microphone audio with natural room tone: "<monologue verbatim>"
[Music line only if requested]
Facial features clear and undistorted, consistent clothing throughout. Shot on iPhone, natural lighting, social media aesthetic. [POV movement language]. No on-screen text, no subtitles, no captions, no watermarks, no legible text on any object except the product's own label..., no real brand logos anywhere, no cinematic grade, no film grain, no bokeh, no lens flare, no fisheye lens, no ultra-wide distortion, no slow motion, no beauty filter, no third arm, no extra hands, no duplicated limbs, no deformed hands.
```
- Register: NATURAL default ("performed by a natural, engaged creator — genuine reactions, lively but human, never staged screaming energy"); HYPED only on explicit energy words; CALM (skip phrase) on goth/noir/clinical/luxury/GRWM/quiet etc.
- Framing distances: MEDIUM CLOSE-UP, TIGHTER CLOSE-UP, TIGHT CLOSE-UP, MEDIUM, MEDIUM-WIDE, MACRO, WIDER, PRODUCT-EXTENDED.
- Time-slicing: even across 8 cuts (8 s ≈1.0 s/cut, 10 s ≈1.25, 12 s ≈1.5, 15 s ≈1.9); sum = duration exactly.
- 4–10 sentences per cut; don't transcribe the board — render the beat in motion.
- STATIC cuts: absolutely frozen; forbidden words: handheld, shake, drift, wobble, sway, micro-shake, natural/subtle movement. SELFIE cuts: phone NEVER visible; forbidden: mirror selfie, phone in hand, over-the-shoulder, reflection.
- **Hand-count law**: ≤2 simultaneous hand roles, name each hand's role, park the other; SELFIE = 1 free hand.
- Product mechanics tables (perfume: hold base -> lift cap -> cap disappears -> press nozzle -> mist on wrist; serum, cream jar, tube, pump, lipstick, mascara, compact, spray). Cap removed before contents exit and then ceases to exist; ≤1 opening + 1 usage per cut.
- Per cut: 2–3 concrete micro-beats from register menu (natural: raised brows with genuine grin, small bright laugh, lean-in, head tilt with appraising eyes…), ≥1 within-cut motion beat, expression evolves (never repeat), movements land between phrases.
- ≥1 unguarded micro-beat per clip (recovered eye-flick, mid-thought stumble); ONE small goofy improv moment; optional ONE sound intrusion (named off-frame sound, glance, return within 1.5 s). Peaks 1–2 max, product-motivated.
- **`Hard cut to.` verbatim between each pair of cuts (7 markers)** — without them cuts collapse into smooth motion.
- **0.1-second hook law**: Cut 1 opens mid-event (first clause = motion); first word or bracketed sound within 0.0–0.4 s.
- Hook devices: H9 operator-action (drop-catch, lens wipe, pocket start, walk-and-slam, zoom-out reveal, light switch, focus hunt — "frame physics" language only). H1–H8 patterns: impact action, mid-sentence confession, pattern interrupt, freeze-reaction (≤0.7 s performed silence), hostile open, quirk-first, mechanism-first, product cold open.
- Baked camera moves opt-in: ≤1 deliberate move per cut (slow push-in / ease-back; candid handheld pinch-zoom opener); never on every cut.
- Set-Down / Pick-Up one-take transition (default Pick-Up on the closing clip into the final SELFIE cut; "reaches past the lens", never "grabs the phone").
- Loop ending on last clip: Cut 8 ends mid-motion or frame-matched to Cut 1.
- Audio: monologue verbatim distributed across cuts; max 1–2 CAPS words per line; one closed-mouth beat per clip (lip-sync weakest zone). K=1: 1–3 bracketed sounds (`[*small bright laugh*]`, `[*soft gasp*]`, `[*delighted 'oh!'*]`). K>1: no greetings/re-intros, open mid-thought. No phrase repetition across cuts.
- Banned first words: OK/Okay, Alright, So, Um, Well, Like, Wait, Hold on, OMG, Hey guys, Story time, Stop scrolling… Banned AI-tells: "obsessed", "you have to try this", "game changer", "10/10", "holy grail", "hits different", "elevate", "seamless", "effortless"; "This is X, not Y". Use specific sensory/mechanical language; claims only from an allowlist.
- Accents only on explicit request: persona sentence + "[strength] [origin] accent", described two levels stronger, never phonetic; add "no neutral accent, no generic American voice".
- Music opt-in only: one line, ducked, no lyrics.
- Static description: neutral tone — never golden hour/sunset/amber; one motivated source; never studio lighting. UGC camera realism: deep focus, 23mm-wide look, mild phone-wide distortion, one AE/AF adjustment mid-clip in selfie cuts, pore-level skin.
- Universal: product angle lock (front label only), exactly ONE product instance (Seedance multiplies products), ≤1 state change per cut, hand-relative scale in cm, no legible text on props, no extras, age-blind wording (never boy/girl/young/teen), no mirrors/reflections, phone never visible, ≤3 characters per shot, ≤4 visual beats per shot.
