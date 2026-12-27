# Seedance native 4K, cinematic realism — technique notes

> הערה: הקורס צולם על Seedance 2.0. בסקיל הזה הכל מבוצע ב-Seedance 2.5 (עד 30 שניות, עד 4K).

Source course: `cinematic-realism-4k` (8 lessons), Higgsfield Academy. These are our own technique notes, written after studying the course; they contain no prompts copied from it. For the course itself, see higgsfield.ai/academy.

Subject: a genre-by-genre stress test of Seedance's native 4K output, judged at 4K rather than 1080p. The genres: realism and hyper-detail, wide crowds, VFX on real footage, 2D cartoon, 3D CGI, ads with sharp text, game trailers, and high-speed action.

## 1. Pipeline

1. **Idea → prompt with Claude and a prompt-building skill.** Describe the idea; Claude expands it into a controlled Seedance prompt. No hand-engineering is needed.
2. **References only where needed**: pure text-to-video for a crowd epic; image-to-video from one reference frame for a game trailer (the frame is the master look and UI reference); several references for an ad (characters + a product line-up); a real clip for VFX.
3. **Generate at native 4K.** Strong results often come on the first or second try.
4. **Export at High bitrate** to keep the 10-bit colour.
5. **Judge at 4K** on the largest screen the work might reach.

## 2. What native 4K changes

- **Busy frames hold**: many moving parts no longer morph or freeze.
- **Crowds work**: thousands of figures stay separate even with camera movement.
- **VFX on real footage becomes usable**: the plate's other details stay untouched.
- **Text and logos stay sharp** through fast cuts, the biggest change for ad work.
- **Skin keeps pores and grain** instead of a plastic sheen.
- **10-bit colour**: over a billion colours instead of ~16 million, so smoke and gradients don't band. Needs High-bitrate export.
- **Weight**: large bodies move with mass rather than floating.
- **Depth**: high-speed depth-heavy shots stay coherent; for these, 4K is a necessity.
- Verdict: worth it in every style tested.

## 3. Image models for assets

- **Soul Cinema** for characters, locations and keyframes: cinematic by default, large batches per credit.
- **GPT Image** when the job needs text, storyboards or motion frames.
- Reference conventions: numbered image handles, each with a one-line description; video handles for source plates; named entity handles; an active-references list; a master style reference that must be matched but extended (a style reference, not a keyframe).

## 4. Video settings

- Native 4K; 15 s is the standard shot, 10 s for some, and VFX shots match the source duration.
- 16:9 by default; 21:9 for crowd epics.
- 24 fps for film, 30 for a game-style oner, 60 for arcade racing; speed ramps written as fps changes (e.g. 24→240→24); 180° shutter.
- Declare the shot structure inside the prompt: one shot, a sequence of N cuts without timecodes, or timed sections.

## 5. Three prompt dialects

**A. Tag-list oner.**
1. A line of comma-separated style tags (single continuous take, photoreal, high detail, film grain, depth-of-field, a camera-feel tag such as steadicam, FPV or a game camera with HUD).
2. A dense scene paragraph: an original, non-franchise subject design, world, palette, the hook, the camera's identity, and where slow-motion beats land (at named seconds).
3. A beat-by-beat paragraph narrating the whole camera path.
4. A footer: total length / number of shots / aspect.

**B. Labelled sections.** STYLE · LIGHTING · COLOR (60/30/10) · CAMERA (optics + how the camera's energy changes per beat; never static) · MATERIAL · ACTING · PHYSICS (mass, fluid behaviour, explicit spatial bans) · CHARACTER DESIGN (original) · CONTINUITY (same entities across cuts) · TECHNICAL · AUDIO (diegetic only, no music) · SCENE CONTEXT · ACTIVE REFERENCES · FORMAT MODE (cut grammar, plus at most one named transition at an exact time) · OPTICS (per-cut shot size + FOV in degrees) · ACTION (per cut or timed section) · HUD (for game shots: exact UI inventory, colour, positions, flat screen-space, pinned) · SUBJECT / LOCATION · SHOT blocks with time ranges · CONSTRAINTS · POSITIVE LOCKS (a closing restatement of what must stay true: entities, exact logo spelling, colours, cut grammar, the one transition at its time).

**C. Video-to-video VFX.**
- Style header with explicit negatives (no render/game look; practical creature-effects realism).
- **INPUT LOCK**: the source clip is preserved unchanged, with an itemised inventory of everything in the plate (objects, light, grade, the handheld move) and a ban on regrading, retiming, smoothing or reframing; then a list of the only additions.
- SUBJECT: the effect or creature design.
- ACTION: timed shots; transformations built piece by piece in a stated order.
- CAMERA: inherit the source move exactly; the effect is parallax-locked to the scene with correct occlusion.
- AUDIO: itemised SFX.
- CONSTRAINTS: aspect, source duration, footage unchanged, a screen acting as a physical portal rather than a flat decal, no slow motion.
- Short variant: one line locking the plate (subject, face, pose, set, camera), a spec line, the effect paragraph, an SFX line. Swap only the effect paragraph to get alternative looks from the same plate.

There is also a minimal preset-style dialect: one sentence asking for a fast product commercial of N cuts, plus one product handle.

## 6. Camera language

- Shot sizes with FOV: macro/ECU ~14–18°, MS ~47°, WS ~63°, EWS ~84°; over-the-shoulder for game framing.
- Optics: anamorphic flares, 24 mm wide POV, 35 mm film feel, 180° shutter, macro focus transitions, droplets on the lens.
- Moves: one continuous take; an FPV drone flying with the subject; orbit, including a frozen bullet-time orbit; crash zoom; push-in; crane out to a huge wide; a small flinch on a scare; whips; low tracking; speed ramps at named seconds; a chase camera locked rigidly to a car.
- Edit grammar: hard match cuts on action; strobe montage cuts of ~0.3 s; one stylised transition of a few frames at an exact time.
- Vary the camera's energy per cut: eerie and slow, then explosive, then weighty; never static.

## 7. Physics

- Always its own instruction: mass, displaced water, collapse, drag, weighty drifts, contact shadows for debris.
- Spatial guardrails stop drift (creatures stay at the water surface; a large character's height capped in human heights).
- Ration slow motion to named beats; full speed for racing.
- Build transformations piece by piece rather than "it transforms."

## 8. How to judge results

Pause and check: texture realism, separation inside crowds, text legibility through fast cuts, HUD pinning, skin pores vs plastic, banding in gradients, weight of big motion, depth coherence at speed. Splashes, eye close-ups and one creature wrapping another are the hard cases.

## 9. Iteration

Little iteration was needed: a controlled prompt from Claude plus the skill; at most a second try. With a real plate, change only the effect paragraph for alternatives. Locks (input lock, positive locks, constraints) prevent defects rather than fixing them after.

## 10. Numbers

- 10-bit = over a billion colours vs ~16 million at 8-bit; export at High bitrate.
- Shots of 10–15 s; VFX at source length. 16:9 default; 21:9 for epics.
- 24 / 30 / 60 fps by genre; ramps to 240 fps; 180° shutter.
- An ad example: 15 s, eight timed sections, several references, 0.3 s montage cuts, one short transition at a fixed second, and logos that must read exactly as spelled.
- FOV 14–18° / 47° / 63° / 84°; 24 and 35 mm; 60/30/10 colour.
- Standing bans: no franchise IP, no readable text unless the shot is about text, no morphing, no plastic gloss, no eye glow, diegetic sound only.

## Key takeaways

1. Native 4K fixes the classic 1080p failures (busy frames, crowds, VFX plates, text, skin).
2. Let Claude and a prompt skill build controlled prompts.
3. Two main dialects: a tag-list oner and labelled sections ending in positive locks.
4. Video-to-video starts with an input lock and a list of the only additions.
5. Give optics in numbers and ration slow motion to named beats.
6. Direct colour with 60/30/10 and keep 10-bit with a High-bitrate export.
7. Write physics explicitly, with numeric scale caps.
8. References carry continuity; a style reference is not a keyframe.
9. Audio is itemised diegetic SFX, no music.
10. Choose the image model per job, and judge at delivery scale.
