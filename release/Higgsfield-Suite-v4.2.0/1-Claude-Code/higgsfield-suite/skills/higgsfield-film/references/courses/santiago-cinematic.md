# Ultra-realistic 4K short drama — technique notes

Source course: `santiago-cinematic` (19 lessons), Higgsfield Academy. These are our own technique notes written after studying the course; they contain no prompts copied from it. For the course itself see higgsfield.ai/academy.

Subject of the course: a ~2-minute emotional sports drama built from 15-second Seedance generations, used to teach classical film craft (coverage, axis, Dutch angle, whip pan, speed ramp, match cut) expressed as prompt text.

## 1. Pipeline

1. **Script with Claude.** Give premise, hero, ending and format limits (each shot at most 15 s, about 2 minutes total). Ask for story beats and a shot plan before any prompt.
2. **Character sheets** in Soul Cinema (still images).
3. **Empty location stills, shot from a three-quarter angle** so two walls show and the space has depth.
4. **Prop sheets** for anything the camera will study (ball, trophy, kit).
5. **Prompt-builder skill → first Seedance run** (15 s, 21:9).
6. **Read the failed takes** before rewriting anything; diagnose what broke.
7. **Scene-by-scene craft**: each scene adds one directing tool (Dutch angle, match cut, haze and flares, one-off characters, realistic hands, speed ramp, whip pan, aging for flashback, voice-over, dialogue pacing, final sequence).
8. **Assemble**, combine the best parts of several takes, finish in post.

## 2. Assets before video

- **Three-panel character sheet**: full-body front, full-body back, head-and-shoulders close-up; plain mid-grey backdrop, thin dividers, soft even neutral light (~5600K), visible skin texture. Write an identity block (age, build, height, face geometry, eyes, hair, facial hair), the full outfit, then a short lock list: one identical person in all panels, feet visible, same backdrop and light, sharp photographic look.
- **Younger version for a flashback**: same sheet format, child proportions and height, inherited markers (eye colour, hair, skin tone) plus age-only traits. Let the wardrobe tell story; when text must appear on clothing, state the exact string and how it was made (e.g. hand-painted, uneven, not printed).
- **Location stills**: fully art-directed (furniture, materials, distances, light quality, film grain), always empty: no people, no text.
- **Kit / costume via edits**: generate a uniform prop sheet, edit logo and number, then dress the character in it with an edit instruction. This yields a "before" version of the hero.
- **Prop sheet template**: SUBJECT / VIEW / BACKGROUND / LIGHTING / COLOR / STYLE / CONSTRAINTS. One object, three-quarter view, full object in frame, neutral studio sweep, soft key + fill + rim, fixed white balance. Lock the colour split at the asset stage (60/30/10). Ban render/game-engine looks.
- **Describe handmade props by how they were built** (bound with wire and rope, paint rubbed over rust, no welds). The construction method forces the right look better than adjectives.
- **Reference handles**: Higgsfield element ids or named handles; a suffix marks a replaced version of a reference.

## 3. Video settings

- Seedance on Higgsfield, 15 s per generation, internal cuts timed inside it (up to ~6 shots per generation).
- 21:9, 24 fps, 180° shutter motion blur, stated in every prompt.
- **Force real time.** Ban slow motion, speed ramps and time remapping in the generation; do the ramp or freeze in the edit.
- No seeds or negative fields; everything is prose plus a constraints block.

## 4. Prompt structure

1. **Reusable style header** (same in every prompt): photoreal, not CGI; a named cinematography reference; natural light only, backlit, camera on the shadow side, light haze; 60/30/10 colour; physical lens and 180° shutter; pore-level skin; restrained acting with micro-pauses and precise eyelines; real weight and contact shadows; thirds composition; no identity drift; 24 fps; diegetic sound only, no music, no subtitles.
2. **Context paragraph**: the beat, the emotion and the edit plan (number of shots, cut times, which side of the axis each person holds).
3. **References**: one line each. Characters get a full lock; locations get a scoped role (see §5).
4. **Optional layout block**: distances and positions in metres.
5. **Shot blocks** `[SHOT n] (t1–t2 s)` with SUBJECT (placement, deliberate lack of looking room, even face position as frame percentages), first-frame state (no empty establishing frame when action must start at once), timed ACTION beats, CAMERA (lens in mm with FOV, move budget in cm), per-shot light, and a clear hard-cut marker.
6. **Overall camera**: lens lock per shot.
7. **Scene style**: white balance in Kelvin, light logic, haze density in %, colour assignment.
8. **Constraints**: people count, positions, axis, lens recap, exact number of shots and cuts, aspect ratio.
9. **Sound**: room tone items, scripted lines with delivery, no music.

## 5. Reference scoping (three levels)

1. **Full lock** for characters and key props: must match the input; keep its own outfit, no recolouring.
2. **Location reference**: use look, materials, scale and layout; it is not a keyframe; do not copy its composition.
3. **Style reference**: the model extends the world and subjects move freely, not pinned to the input frame.

- **Override a reference in text** when it conflicts with the shot (e.g. the plate shows empty stands but the scene needs a full crowd: say so explicitly and say to ignore the plate on that point).
- **Prevent identity bleed** into one-off characters: give them no reference, describe them fully in prose, and state that they are a different person who must not share the hero's face; restrict the hero's reference to where he actually appears.
- **Avoid consistency work for extras**: keep them out of focus, or show the hero as a faceless silhouette or hands only.
- **Make a night crowd read as full**: rim-lit silhouettes, many phone lights and flashes, and a ban on empty seats.

## 6. Camera language

- **Lens ladder** with FOV: 24–28 mm wide, 35 mm close-and-wide, 50 mm (~47°), 85 mm (~29°), 100 mm (~18°), super-tele ~8° for a broadcast look. Lock the lens per shot; keep straight lines straight.
- **Handheld tiers in centimetres**: gentle breathing; documentary 1–2 cm tremor; heavy vérité 2–4 cm with searching reframes; extreme 3–6 cm with lagging whip-pans. Always a real operator, never digital jitter or a smooth gimbal.
- **Broadcast camera as a character**: anchored far away, only reframes from its spot, heavy compression.
- **Dutch angle** (~45°, mirrored per character) plus boxed-in framing for unease; return to level frames for sincere moments.
- **Whip pan recipe**: camera pivots between two people; hold A until ~0.3 s before, whip ~0.5 s with motion blur, B settled by ~1.4 s; add an air whoosh in the sound.
- **Coverage grammar**: very short high wide to orient seating (0.5–2 s); repeated singles with identical framing; mirrored over-the-shoulder pairs; hand inserts; rack focus from background to a foreground object; a slow vertical rise from lips to eyes inside one take; the subject running straight at and past the lens; asymmetric framing throughout. Declare the 180° line and repeat it in the constraints.

## 7. Iteration and fixing

- Treat reading failed takes as its own step, and build final scenes from the best parts of several takes.
- **Reference leaking into the plate** (empty stands appear): add an explicit override and a crowd-readability recipe; upgrade loose descriptions to tagged references; add fog and lens flares for depth.
- **Costume drift** (a kit gets recoloured): say the character wears the reference's own outfit, unchanged.
- **Sweat calibration**: a light sheen, damp roots, never dripping.
- **A single long shot that doesn't carry**: rebuild as wide + insert + close-up.
- **The model slows epic moments**: repeat the real-time rule several times.
- **The model improvises outcomes**: lock the result in text (who wins, what the shot ends on, which reactions not to show).
- **AI-perfect hands**: a dedicated hand insert written as a list of real-skin defects (veins, tendons, knuckle creases, hairs, pores, dry patches, small scars, uneven nails) under raking light.

## 8. Dialogue and audio

- Embed each scripted line with delivery direction; split long lines across shots and write pauses as events; say where the stress lands.
- Lock who may move their lips: only the speaker, only for the scripted line.
- **Voice-over**: generate a separate talking scene with vocal direction (pauses, self-reproach, a shaking voice), then lay the audio over other picture.
- **Emotional restraint as a rule**: breath before the line, hold after it, eyes wet but no tears falling.
- **Sound**: always diegetic, itemised room tone, a written crowd chant when needed, named foley hits, never music or subtitles.
- **Readable text**: put the exact words in quotes (notebook writing, shirt lettering); everywhere else ask for no text.

## 9. Assembly and post

- Each 15 s generation is pre-cut internally, so most of the rhythm is generated.
- Match cuts, speed ramps and freezes are done in the edit.
- Music is added in post; plates stay clean of subtitles.
- A video-to-video pass can polish or restyle afterwards.

## 10. Numbers

- ≤15 s per shot, ~2 min total, so about 8–10 generations.
- Move budgets: dolly-in 12–15 cm over 9 s; close-up push ≤8 cm; tremor tiers 1–2 / 2–4 / 3–6 cm; whip pan ~0.5 s.
- White balance: interior ~4800K (soft window key ~3400K), floodlit night ~5000K, daylight street ~5500K, asset sheets ~5600K.
- Haze: interior ~10%; outdoor ground fog ~20–25%, thicker far away.
- Colour: 60/30/10 named per scene and locked at the prop stage.
- Dutch ~45° for unease; level for sincerity.

## Key takeaways

1. Script → three-panel sheets → three-quarter empty locations → prop sheets → prompt skill → 15 s takes → read failures → combine takes → post.
2. A fixed style header in every prompt keeps the film consistent.
3. Shot blocks with time range, subject placement, timed action, lens + move budget, and explicit hard cuts.
4. Scope references (full lock / location only / style only) and override them in text when needed.
5. Write acting as small physical beats, with restraint as a rule.
6. Handheld is a tiered system measured in centimetres.
7. Classical grammar works as text: short orienting wides, a declared axis, repeated singles, Dutch vs level, timed whip pans.
8. Sidestep consistency for extras: blur them, silhouette them, or describe one-offs in prose with anti-resemblance wording.
9. Quote any text that must be readable; ban all other text.
10. Generate in real time; do speed effects, voice-over placement and music in post.
