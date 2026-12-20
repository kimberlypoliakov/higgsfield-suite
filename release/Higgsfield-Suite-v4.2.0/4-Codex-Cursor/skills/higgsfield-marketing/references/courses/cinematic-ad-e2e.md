# Cinematic ad end to end — technique notes

Source course: `cinematic-ad-e2e` (10 lessons), Higgsfield Academy. These are our own technique notes, written after studying the course; they contain no prompts copied from it. For the course itself see higgsfield.ai/academy.

Course promise: one brand → one cinematic ad. Build reusable assets, learn a fixed prompt framework, then shoot a 12-scene story (two scenes per lesson) that ends in a comedy beat and a pack shot. Its closing thesis: iteration is the skill.

Demo shape: a fictional energy drink. A thirsty hero finds a glowing can, drinks, turns into an armoured robot athlete, loses a first match against a rival robot, loses the armour, drinks a second can, wins the rematch, poses, and a logo pack shot closes.

## 1. Pipeline

1. **Stage 1, assets**: every recurring visual becomes a locked reference image first: product sheet, human hero sheet, location plate, robot sheet, ball prop, goal prop. One test video validates the world.
2. **Stage 2, framework**: one fixed prompt structure (§5), used as the opening of every scene prompt.
3. **Scenes 1–12**: each scene is one 15 s Seedance generation from one large structured prompt with assets attached by @handle.
4. **New support assets mid-production** when text can't hold something (an aerial location plate, then a top-down layout map with the goals composited in).
5. **Pack shot** as the last scene; the recap is about iterating against failed takes.

## 2. Asset locking

- **Product sheet** from a real product photo: front, back and top views, which lock geometry and label. In scenes, re-state finish and condition (matte, dry, no droplets) when it matters.
- **Human hero sheet**: two panels, full body and face close-up.
- **Location plate**: an empty, sunny street still with an anamorphic, filmic look. In scenes it is demoted to a style reference: keep look, architecture and light; let the model extend the world so the character can travel; don't reproduce the plate's framing.
- **Robot sheet**: labelled front and rear full-body views at identical scale, neutral grey background, explicit three-point studio light. The design carries a colour budget (60/30/10) and brand details (a jersey number). List per-view details so each panel shows what it must.
- **Props**: shot as clean centred product stills, including fantasy VFX objects (an energy-field goal on a neutral studio background, no characters, no text).
- **Layout map**: two image steps. (1) A high-angle wide of the location; (2) composite the goals into it as a labelled scheme. Later prompts use it for positions and scale.
- **Handles**: a semantic @handle per asset, re-attached in every scene with an explicit "matches the input exactly" pin. Early tests used positional image references before the handle system.

## 3. Story → 12 scenes

Each scene is one ~15 s generation with its own shot count (3–11 shots):

1. Discovery of the glowing can, in five beats.
2. Transformation: drink → sprint → mid-air armour assembly (many fast hard cuts).
3. The rival appears; the hero takes a ready stance.
4. The goal forms from lightning, is struck through, explodes (macro study).
5. First duel with feints; the hero scores.
6. The rival outplays him and scores.
7. The fall: a self-caused loss of balance, the armour comes off, a red low-energy wrist meter shows.
8. Comeback: panic, a second can, drink mid-sprint, re-armour.
9. Rematch as one continuous, tightly timed take (the technical showpiece).
10. Winning goal, placed using the layout map; a sliding tackle with feet only; a mandated close-up of the ball passing through the goal.
11. Victory gag: a pose held too long; comedy in the timing.
12. Pack shot (§6).

**Continuity tools**: the same preamble on every prompt, the same handles, an explicit no-identity-drift line, restated world facts (empty avenue, hard midday sun, sun position), the layout map once geography matters, and scripted emotional continuity (the grin must exist before the sprint starts).

## 4. Video settings

- Seedance; 15 s per scene; 16:9 in every constraints block.
- Multishot with hard cuts and per-shot timecodes for most scenes; one continuous take for the emotional close-up and for the rematch (stated as one action scene, not a storyboard or panel grid).
- In-prompt technical lines: 24 fps, high detail, 180° shutter, no jitter.
- White balance per scene: ~6500K midday, ~5600K dawn, ~6000K pack shot.
- Diegetic sound only, no music, no subtitles; music belongs to the edit.

## 5. Prompt framework

**Preamble**, a fixed block of labelled one-liners: Style (photoreal, not CGI or game look) · Cinematography (large-format, available-light realism, rich contrast) · Lighting (natural light, backlight, camera on the shadow side, haze; swapped per scene, e.g. bright dry sunlight) · Color (60/30/10) · Camera (physical lens, 180° shutter) · Skin (pore-level realism; for robots, machined-metal realism with micro-scratches instead) · Acting (micro-pauses, precise eyelines, living eyes, visible breath) · Physics (weight, inertia, contact shadows, nothing floating) · Composition (thirds; everyone moving from frame one) · Continuity (no identity drift) · Technical · Audio.

**Scene body**, always in this order:
- **SUBJECT**: each asset with real-world scale and an exact-match pin; state the scene's end state up front.
- **LOCATION**: style reference only; what to keep vs what the model may invent.
- **LAYOUT** (optional): the top-down map; match positions and scale.
- **ACTION**: numbered shots with timecodes, or named beats inside one shot. Broad motion with real weight by default; biomechanical detail (joint angles, delays) only where the beat needs control.
- **CAMERA**: per-shot list mirroring ACTION: FOV in degrees, handheld shake in cm, Dutch in degrees, and the move.
- **STYLE**: the 60/30/10 split for this scene plus white balance.
- **CONSTRAINTS**: aspect, no fade, multishot confirmation, and capitalised bans aimed at known failures (no slow motion, never locked off, no glowing eyes, no particle-dust transformations, the hero never stands in goal, nothing emerges from the goal).
- **AUDIO**: per-cut diegetic sound design, introduced with a no-music line.

Early single-flow shots use a simpler VISUAL + AUDIO two-block format before the full framework.

## 6. Ad-specific craft

- **Product truth**: locked by the three-view sheet and re-pinned each scene; physically motivated cues (cold mist only while the can is magic-cold, glow dies on touch, the empty can stays on the street afterwards).
- **The drink beat, directed muscle by muscle**: the opening hiss and mist, the swallow, a blink, the smile returning by a set amount.
- **In-world branding as story**: a jersey number; a wrist display with legible text and a depleted bar pulsing at 1 Hz, also required in the constraints.
- **Earned on-screen text**: letters become readable only when flying metal shards lock into place, one at a time; the tagline resolves after, in a clean sans-serif. Making the assembly the action keeps AI text legible.
- **Pack shot build**: the campaign location as backdrop; the product enters with physics (drops fast, embeds upright, cracks the street); the brand name assembles strictly on one side of frame; exactly one lightning bolt after assembly; sound per beat; thirds composition (product one side, logo the other).
- **Brand colour control**: the same 60/30/10 formula governs both the character design and the scene grade; the accent colour is reserved for the product/VFX signature.
- **End card inside the generation**, not as a post overlay; music and VO stay out of generations.
- **Comedy**: directed purely through timing (hold too long, posing for nobody, a small shrug), played straight.

## 7. Camera language

- **Measured handheld**: shake in cm tuned to tone: ~4–7 comedy, ~5–10 action, ~10–12 documentary with breath drift, spikes on impacts, calmer for inserts. Never stabilised, never locked off.
- **Dutch on every shot** (6–20°), rising with tension, flipping sides across cuts.
- **FOV in degrees** rather than mm: 18 (long/macro), 28, 35, 47 (neutral), 63, 84 (wide chase).
- **Angles**: low for power, ground-level macro for the ball, over-the-shoulder reveals, reverse angle from behind the goal; heroes never centred.
- **Moves**: FPV drone chase and fast orbit; handheld arc; whip-pan with a cut hidden in the blur; push past a shoulder; snap tilt; speed ramps written as percentages; snorricam feel; dolly-zoom feel; split diopter; rack focus; brief bullet-time accent.
- **A named-technique menu** at the end of a complex prompt, with an instruction to use each only where appropriate.
- **The camera as a person**: it breathes, flinches at a crash, is fooled by a fake.

## 8. Iteration patterns

- **Physics fixed by re-specifying the material**: a ball that behaved like a toy was redefined as a heavy steel sphere with given size and weight, a metallic clank, minimal rebound and rolling sound, and never a soft bounce.
- **Weight fixed with production fiction**: describe the robots as practical suits worn by stunt performers, with a stated combined mass and actuation delay; footage, not animation.
- **Scale drift**: repeat that the prop stays at its input size; pin a large character to human scale in every scene.
- **Role/blocking errors**: state in capitals where the hero is (trailing behind the rival) and where he never is (in goal).
- **Hallucination fences**: the goal is only a static energy field; nothing and no one comes out of it.
- **Unwanted combat**: ban strikes and tackles, keep a minimum distance, and make the fall self-caused.
- **Over-specification trap**: don't micro-describe kick mechanics; keep contact cinematic and powerful.
- **Standing style guards**: no render/game look, no eye glow, transformations made of hard plates rather than particles, no slow motion where energy matters.
- **Anti-freeze**: during a transformation the body keeps moving; carry the emotion through.
- **When stuck spatially, add a reference image, not more words** (the layout map).

## 9. Assembly

- 12 scenes in story order; the pack shot is the end card.
- Rhythm is pre-baked: timed hard cuts, cut-to-black or no-fade per scene, hidden whip-pan cuts, speed-ramp curves.
- Every generation carries designed SFX and no music, so the score and mix are decided in post.

## 10. Numbers

- 12 scenes × ~15 s, 16:9, 24 fps.
- 60/30/10 for design and grade; white balance 6500 / 5600 / 6000K.
- Shake 4–7 / 5–10 / 10–12 cm, impact spikes; Dutch 6–20°; FOV 18–84°, 47° neutral.
- Physical specs where needed: ball size and mass, robot height and mass, minimum clearance, goal size held to input.
- Speeds and mechanics only when the beat needs them (sprint speed, drop speed, stance width, joint angles, actuation delays); haze ~35% rising to ~60% in dust events.
- 3–11 shots per scene; ~5 beats is typical; sub-second micro-beats for the showpiece.
- Do: pin every asset each scene; repeat every guardrail in constraints; keep one energy source. Don't: centre heroes, stabilise, add music, glow eyes, over-specify contact.

## Key takeaways

1. Lock assets first: product sheet from a real photo, character sheets, a labelled turnaround, location plate, props and VFX objects as clean stills.
2. One reusable preamble + a fixed scene body.
3. Location plates are style references, not keyframes.
4. Direct the camera in numbers (degrees, centimetres, percentages).
5. The constraints block collects every past failure as a rule.
6. Fix physics with materials and production fiction.
7. Under-specify motion by default; detail only where needed.
8. When words can't hold geography, build a map image.
9. The pack shot is a directed scene with physics, assembling text, one effect, and the tagline last.
10. Iteration is the skill; keep generations music-free so the edit owns the score.
