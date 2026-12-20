# The 3-step realistic AI ad — technique notes

Source course: `ai-ad-3-step` (16 lessons, ~36 min), Higgsfield Academy. These are our own technique notes, written after studying the course; they contain no prompts copied from it. For the course itself, see higgsfield.ai/academy.

Subject: a headphones commercial. A hero dances through his day in four locations, and a grumpy boss gets a comic payoff at the end. Props include an inflatable sky dancer, sneakers, a backpack and a coffee set.

## 1. The three steps

**Step 1, lock every asset** before any video:
1. Product sheet with GPT Image.
2. Hero character in Soul Cinema.
3. Boss and side characters with AICast (fast casting for one-offs).
4. Locations, one at a time.
5. One face per character sheet.
6. Wardrobe through a photoreal outfit edit.
7. Props, plus scene-matched props made on demand.

**Step 2, script → connected shotlist via a Claude skill.** Save the script as a PDF, give it to the skill as the script, and get back a numbered shotlist with a shared style prefix. All later changes go through the same skill in conversation.

**Step 3, generate scene by scene, then stitch.** Five scenes in order, each using the locked assets and the skill's prompts, then edited together.

## 2. Asset locking

- **Product**: one sheet from a real product photo (attached as an @image), with two canonical angles (front and three-quarter) to lock geometry.
- **Hero**: ask the AI to write the sheet prompt first, then curate it. Conventions: two panels (face close-up + full body, front and back), neutral grey background.
- **One face per sheet**: after generating, erase the face from the full-body panel, so the generator can only sample the single close-up face.
- **Side characters**: a one-line casting brief is enough (age, build, clothing).
- **Locations**: still images at a three-quarter angle (two walls visible, depth for the video model), in bright clean daylight with a premium commercial look. Let the AI draft location prompts too.
- **Remodel a location before locking it**: an edit that names each change (clear a counter, add a stove, replace a TV with a door) and freezes everything else. Shape the set so the planned action is physically possible.
- **Test-animate each location** with a tiny throwaway motion prompt (the hero walks in, dances a little). If it animates well, keep it.
- **Wardrobe in two steps**: ask for ten outfit ideas written as prompts, then combine pieces (a shirt from one, recoloured, trousers from another) into one locked outfit prompt. Keep the edit photoreal.
- **Props**: hero props get their own lesson; scene props are made to match the locked set, written like product photography (materials, finish, distinguishing details, studio light, neutral background, sharp focus).
- **Handles**: source images addressed as `@image_N`; every locked asset becomes an attachable reference.

## 3. Script → shotlist

- The skill returns a connected shotlist: prompts with ids (1a, 1b…) and one **shared style prefix** on every prompt so all shots cut together.
- **Global fixes in one instruction**: when the default look was too moody for an ad, the style prefix was changed once for the whole list (drop backlight and shadow-side framing; soft, even daylight from the camera side, bright and clean; apply to every prompt). Continuity lives in the prefix.
- **Local fixes by id**: e.g. ask for shot 1a to open behind the hero and arc round to profile instead of a static wide, and to compress the coffee business into a three-stage jump-cut tease.
- Five scenes: four product-in-life scenes + one comic payoff.
- Continuity comes from three things: the style prefix, the same locked references, and a schematic for space (reused across scenes).
- The payoff reverses the antagonist: the boss, rumpled, dancing with headphones beside the sky dancer, with smiling passers-by as social proof, in the same street geography as an earlier scene.

## 4. Video settings

The course's public material doesn't name the video model or expose duration and resolution settings; it names only the image tools. Don't assume specifics.

## 5. Prompt types

- **Sheet prompts**: sheet type + panel/view list + background + @image reference.
- **Location prompts**: place + three-quarter angle + light/time + grade words.
- **Image edits**: an enumerated list of changes with spatial anchors + "keep everything else unchanged."
- **Prop prompts**: object + materials + details + studio light + neutral background + product-photography wording.
- **Shotlist prompts**: shared prefix + shot id + camera behaviour + action beats; edited in conversation.
- **Schematic-driven scene prompts**: refer to the schematic + light with shadow logic + screen direction + what is left and right of frame + camera + background life.
- **Delegation**: ask the model to write the prompt, then curate and edit.
- Vocabulary: three-quarter angle, backlight, camera-side light, jump cut, eye-level wide, profile, schematic, style prefix; sizes in human-relative units.

## 6. Ad craft

- **Product truth**: the sheet comes from a real photo; related props get catalogue-level detail.
- **One world**: props are generated to match the set.
- **Colour as a lockable attribute**: deliberate accent recolours.
- **Comedy casting**: hero + boss; the payoff turns the antagonist into proof.
- **Ad light is not film light**: bright, even, camera-side; strip out the cinematic backlight look.
- **Compress product business** into jump-cut teases instead of real time.

## 7. Camera

- Three-quarter view as the standard locking angle for spaces.
- Prefer motivated movement to static coverage (start behind the subject, arc to profile).
- A following camera for walking and dancing; an eye-level wide for ensemble comedy.
- Control the sun through shadows (overhead sun, short hard shadows, no sunset).

## 8. Iteration

- **A global problem gets a global fix** in the style prefix.
- **A local problem gets a fix by prompt id.**
- **Layout problems get an image edit, not a regeneration.**
- **Spatial drift gets a schematic**: a marked top-down map (landmarks, an object locked to one side of another, size in human heights), then rewrite the scene prompt on the schematic, and reuse the same map in later scenes.
- **Validate assets cheaply** with test-motion prompts.
- **Pre-empt model habits**: no sunset (models drift to golden hour), no static wide (models drift to locked-off framing).

## 9. Assembly

Stitch the five scenes. The shared prefix makes different generations cut together; jump-cut micro-montages work inside scenes; the structure is four product scenes + one payoff.

## 10. Numbers

- 3 steps; 5 scenes.
- Product sheet: 2 views. Character sheet: 2 panels, grey background. One face per sheet.
- Locations at three-quarter angle, bright daylight.
- 10 outfit ideas → 1 locked outfit.
- Jump-cut tease in 3 stages.
- A prop locked at a set number of human heights, in line with a landmark.
- Do: let Claude draft, test-animate locations, fix globally via the prefix. Don't: two faces on a sheet, static wides where movement is motivated, sunset or backlit looks in a bright ad.

## Key takeaways

1. Lock assets → shotlist via a Claude skill → generate and stitch.
2. Match the tool to the asset: a strong identity tool for the hero, a fast one for side characters.
3. One face per character sheet.
4. Lock locations at three-quarter angle and remodel with surgical edits.
5. Test-animate locations before committing.
6. The shared style prefix is the continuity engine; relight the whole ad with one edit.
7. Edit the shotlist by prompt id in conversation.
8. Fix spatial drift with a reusable schematic.
9. Ads are bright and camera-side lit; compress product business into jump cuts.
10. Delegate prompt drafting; your job is direction and locking.
