# Blockbuster 4K short film — technique notes

Source course: `blockbuster-4k` (10 lessons), Higgsfield Academy. Our own technique notes, written after studying the course; no prompts are copied from it. For the course itself see higgsfield.ai/academy.

Subject of the course: an adventure short in several worlds, where one actor plays every role, re-costumed per world. Built from Claude-written structured prompts on Seedance.

## 1. Pipeline

1. **Script with Claude**, planned as a sequence of producible beats.
2. **Assets before any video**: character sheets, a crew sheet, location stills and prop/vehicle sheets on the Higgsfield image canvas. Claude writes these image prompts too: you give it a short request, it returns the long production prompt.
3. **Scene generation through a prompt-builder Claude skill**: a short scene paragraph with @handles is expanded into a full multi-section Seedance prompt.
4. **Per-beat loop**: one beat ≈ one 10–16 s generation → watch → send numbered fixes or new creative notes → regenerate → move on.
5. **Assembly** of all beats in the edit.

## 2. Assets

- **Character sheet**: three panels in one row (full-body front, full-body back, chest-up portrait); mid-grey seamless background, never white; very soft, low, slightly underexposed light, same in all panels; filmic rather than CGI skin.
- **Identity anchors** written into the sheet: small deliberate asymmetries, one small scar on a stated side, jewellery, facial hair, a signature garment. Add anatomy insurance (two whole arms, normal hands).
- **Edit the sheet after generating**: e.g. remove the face from the full-body panel so the close-up is the single face authority; harden wording that failed (light grey drifted to white, so specify mid-grey).
- **Location stills**: give Claude angle, light source and mood; it returns a cinematography-grade still prompt (angle, lens, aspect, practical light, colour list, grain, haze).
- **Vehicle / prop sheets**: the same object twice in a split frame (front three-quarter and rear three-quarter). Edit afterwards with short instructions; give brand-critical colours as exact hex codes and reuse one signature accent colour across the film.
- **Crew sheet**: one image of a group gives a pool of consistent extras. Per shot, say how many are taken from it and name them by position.
- **Re-costuming one actor**: a new character asset per world, same face.
- **State variants**: when a mid-shot change (e.g. torn clothes) keeps reverting, make a dedicated variant asset and switch to it at the event.
- **Naming**: lowercase snake_case handles with `@`, with suffixes like `_sheet`, `_prop`, `_crew` and a `loc_` / `location_` prefix.

## 3. Video settings

- Seedance on Higgsfield; 2.39:1 (21:9); duration set per shot (4–16 s).
- Real time by default; slow motion only starts at a hard cut.
- A one-line style descriptor (photoreal, fine grain, high-resolution master) plus scene flavour.
- No seeds or negative fields; control is prose plus a closing locks block.

## 4. Prompt skeleton (section order)

1. **Scene context**: 2–5 sentences: the beat, tone, how it ends, pacing hints.
2. **Active references**: one line per handle: short look + scope statement (see §5); optionally one sequence-wide identity line.
3. **Location map**: foreground/midground/background, distances in metres or km, sun position, and world rules (e.g. exactly two ships exist). Variants: a reusable stage block shared by several cuts, exact prop placement (even as frame percentages), and the 180° axis for dialogue.
4. **First frame / blocking**: what is visible in frame 1, crop, mid-motion state, camera height and distance, haze density. No empty opening frame when action must start at once.
5. **Format mode**, one of three:
   - a sequence of cuts without timecodes (cuts only where specified);
   - a timed multishot with time ranges and hard-cut markers;
   - one continuous take with zero cuts, optionally in phases or with a timed action list.
6. **Optics**: FOV per cut in degrees, no drift; define special optics (a monocular spyglass vs twin-circle binoculars); focus plan.
7. **Camera**: physical operator language: handheld breath in cm, operator position and walking speed, crane speed, a rigid mount on a moving object, locked-off frames, a blast that kicks the camera. Keep the camera on the shadow side.
8. **Action**: choreography in strict event order, sometimes as an arrow chain; speeds in km/h.
9. **Performance**: muscle-level acting (jaw, breath, eyes, a smile starting on one side); deadpan comedy, not mugging; living micro-movement and skin realism.
10. **Physics**: object permanence (things keep their shape and move only when touched), mass and inertia, cloth behaviour, sway in cm, and physics used to fix plot outcomes (a dive can't reach an object 8 m away).
11. **Lighting**: sources with Kelvin, direction, exposure differences in stops, haze/dust as %, god rays, silhouettes.
12. **Colour grade** (optional): palette and one sharp accent.
13. **Audio**: diegetic sound in chronological order, dialogue lines with voice direction, POV sound tricks, and no music.
14. **Style**: one line plus anamorphic traits (oval bokeh, horizontal flare).
15. **Output settings**: aspect, duration, speed.
16. **Positive locks**: every constraint restated as what is true, with named locks (headcount, stage, hands, flight, direction, outcome, opening, single-take, clean mouth, wardrobe-state timeline), salience caps (an object under 5% of frame height, at most N animals sharp at once) and continuity (same sun, sea, wardrobe in every cut; cuts only where specified).

## 5. Reference scoping

- Each reference line = handle + short look recap + scope clause.
  - Characters: identity, face and wardrobe locked; the sheet's studio background and layout are not inherited.
  - Locations: environment, materials and mood only; framing not inherited. Or atmosphere only.
  - Props: exact match, including any drawing on them.
  - Vehicles: only the named parts are controlled.
- **Appearance windows** inside the reference line: where and when the element may appear, and how large.
- **Multi-plate sets**: one room shot from three angles = three references, all tied to the master plate's exposure so they read as one lighting state; any screen in the set is pinned to the master.
- **A timeline can override a reference**: e.g. the trousers follow the wardrobe-state timeline, not the sheet.

## 6. Camera language

- **FOV ladder in degrees**: 8 (super-tele compression) · 12 (binocular POV) · 29 (portrait compression) · 47 (neutral, human-eye) · 63 (observational wide) · 84 (architectural wide) · 107 (ultra-wide). Lock the lens per segment; one continuous crane-out may widen 29°→107°.
- **Moves**: fast vertical crane reveal; one smooth constant-speed crane retreat (tens of metres in a few seconds, like a drone); handheld chase that runs slightly behind the action; a rigid mount flying with a projectile; a sweeping arc ending frontal; a crash zoom inside a POV; rack focus to a deep-background reveal; slow dolly-in; locked-off frames that let subjects exit.
- **Angles**: eye level, low wide, camera resting on the ground, water level, overhead, ~15° Dutch mirrored across a cut, an upside-down POV via a vertical flip.
- **Handheld in cm**: breath 1–2, shake 2–3; POV hand tremor that calms when the zoom locks.
- **POV grammar**: blinks drawn as soft featureless dark shutters; 4–5 blink cycles with focus locking only on the last; constant frame size, only focus changes.
- **Screen direction**: one direction axis per prompt; for dialogue, declare the 180° line and keep every camera on one side of it.

## 7. Iteration

- **Numbered fixes**: answer a failed take with a short numbered list of changes; Claude rewrites the whole structured prompt.
- **Creative notes** work the same way (make a run funnier, give an animal a voice, show the enemy at the end).
- **Annotated frames**: draw on the frame and refer to the mark in the note.
- **Edit the cut list in text** (remove a cut, reorder).
- **Harden wording where it failed**: a monocular view came out as binoculars, so repeat "one round image" in several sections; a dust reveal cleared too fast, so give its density over time (100→70→50→30%); tighten blink counts.
- **When a state change won't stick, add an asset, not more words.**
- **Retarget performance**: describe the intended emotion (dismissive disbelief, not loud shouting) and force effects to complete (a dissolve must finish).
- **Camera discipline**: lock the camera and repeat one identical single for a character's lines.

## 8. Dialogue and audio

- Write each line in quotes inside the action and again in the audio section, with delivery direction.
- Give each character a voice spec in its reference line (age, texture, emotion).
- Script gags precisely: echoes, phonetically spelled long screams whose volume fades in sync with the picture.
- For crowds or extras, ask for wordless rough phrases with no clear language.
- Diegetic, chronological sound; one beat of silence before a big hit; no music.
- Time off-screen sounds to the second.

## 9. Assembly

- Beats of ~4–16 s chain together; multi-part scenes hand over geography and end state to the next part.
- Build transitions into generations: end inside dust or fog, open from black.
- Slow motion only after a hard cut; music, titles and the final cut happen in the edit.

## 10. Numbers

- FOV 8 / 12 / 29 / 47 / 63 / 84 / 107°; Dutch 15°.
- Handheld 1–2 cm breath, 2–3 cm shake, 3 cm blast kick; operator walk < 2 km/h; dolly ~5 km/h.
- Speeds: scurry ~10 km/h, sprint 12–20 km/h, fast animals 40–60 km/h with at least three strides per second, storm front ~80 km/h, crane rise ~6 m/s.
- Light: practicals 3200K, daylight 5600K, doorway daylight ~3 stops over interior, storm dims the sun 20–40%, staged haze densities, jungle fog ~50% with ~20 m visibility.
- Salience caps and exact-N locks on people, ships, explosions, blinks.
- Props measured in cm, with button travel in mm and an audible click; hex-exact signature colour.
- Readable in-world text is one static line, identical in every frame.
- Repeat every hard constraint at least twice (body + locks), phrased positively.

## Key takeaways

1. Script → still assets → a Claude skill expands short briefs into full Seedance prompts.
2. A fixed 16-section skeleton ending in positive locks.
3. Scope every reference: what is locked and what is not inherited.
4. Engineer sheets for identity: three panels, mid-grey, soft light, small asymmetries as anchors; a crew sheet for extras.
5. Lenses in degrees, camera moves in physical units, camera on the shadow side.
6. Physics text prevents artifacts and pins outcomes.
7. Named positive locks with exact counts, sizes and positions.
8. Iterate with numbered fixes and annotated frames; add a variant asset when a state won't stick.
9. Dialogue = classical coverage in text, with voices specified per character.
10. Generate real time and music-free; speed effects and score in the edit.
