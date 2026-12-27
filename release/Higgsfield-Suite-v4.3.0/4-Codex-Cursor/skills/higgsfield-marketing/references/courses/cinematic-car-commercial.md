# Cinematic AI car commercial — technique notes

Source course: `cinematic-car-commercial` (11 lessons), Higgsfield Academy. These are our own technique notes, written after studying the course; they contain no prompts copied from it. For the course itself, see higgsfield.ai/academy.

Subject: a comedic car spot (a disguised racing champion gives a hurried traveller a ride to the airport), used to teach **continuity engineering**: keeping people, cars, props and geography stable across dozens of generations, and fixing failures one variable at a time.

## 1. Pipeline

1. **Watch and decompose.** Watch the finished spot once as a viewer, then again counting what must survive from shot to shot (car, driver in two looks, passenger, side characters, key, recurring locations). Write a dependency list before generating anything.
2. **Build asset sheets**: product, multi-panel characters, a disguise state, props, location plates. Compare image models side by side for hero moments (e.g. Seedream vs Nano Banana); use Soul Cinema for lived-in performance images; use a face-swap edit to merge a performance image with the approved identity. Give Claude the same @names as Higgsfield.
3. **Lock each location's look** in Cinema Studio: a loose vibe pass (a few candidates) → the chosen image's colours transferred → a detailed pass that fixes the architecture.
4. **Generate scenes with a Seedance prompt-generator skill**: describe each scene beat by beat with the locked @references; generate batches.
5. **Select at shot level**: judge each beat, not each generation; stitch usable fragments from several generations.
6. **Bridges and derived stills**: geography bridge shots; matching position/interior stills taken as frames from one continuous "statics" video.
7. **Correct one variable per pass.**
8. **Block the finale backward**, then assemble and audit in five passes.

Claude's roles: shared naming, splitting overloaded dialogue scenes into beats, and writing structured video prompts via the skill.

## 2. Assets

- **One stable @handle per returning visual**, identical in Higgsfield and in Claude (car sheet, steering wheel, key, hero, hero-in-disguise, passenger, side characters, prop photo, each location, a position marker). States get separate handles.
- **What each asset class locks**: product (shape, paint, badges, cabin), character (face, wardrobe, variants), props whose actions must read in motion, location (palette, geometry, a clean plate).
- **Character sheet**: one canvas, three panels: full-body rear and full-body front shown headless (wardrobe only), and a tight face close-up as the only identity source. One-change edits (e.g. only remove the beard). Invent non-IP branding (team, sponsors, number). Same light and proportions in all panels; dark grey studio background; thin dividers.
- **Why headless**: the close-up is the only face evidence. When a full-body face conflicted with the close-up, it was erased in an image editor rather than regenerating. Remove conflicting evidence.
- **Split performance from identity**: sheet = identity + clothes; Soul Cinema = expression and atmosphere; face-swap edit = keep the base image, replace only the head using the close-up panel, and match the base photo's light, angle and grain.
- **Design wardrobe for future actions**: a disguise built as a removable prop because a later scene peels it off.
- **Products start on neutral grey**, isolated from any location.
- **Props too detailed to read in a scene get their own sheet**: a newspaper with a large fictional masthead and big headlines, small body text deliberately blurred so the video model isn't asked to keep tiny type.
- **Folder discipline**: one folder per scene → asset-type folders → a new subfolder per iteration, so winners stay recoverable.

## 3. Video settings

- Seedance-style multishot.
- Every technical block states: 16:9; a duration (4–15 s); SFX only, no music; photoreal; film texture; no CGI; non-IP.
- **Exact cut count** (e.g. seven shots and six cuts, no extra inserts), plus shot-length weighting (first shots brief, the last takes about half the runtime).
- Dialogue rules: language and accent, micro-expression detail, accurate lip-sync, natural blinking, reactions synced to actions, eyelines landing on the other person's eyes.
- When a diagram or marked photo is attached, ban any drawn marks, arrows or lines from appearing in frame.

## 4. Prompt template (three fixed sections)

1. **Reference definitions**: one entry per handle, a dense visual description plus a scope qualifier saying what it may contribute: appearance only, vehicle only, prop only, location and mood, interior detail lock (use exactly this wheel whenever visible), position only (don't render the marks), trajectory only (use the path, ignore other drawn objects).
2. **Technical block**: look, aspect, duration, sound policy, film stock and grain, no CGI / non-IP, exact shot and cut counts, editing energy, dialogue rules, framing rules (thirds, off-centre).
3. **Shot list**: numbered shots, each with camera position, angle and move; which @refs appear and where; blocking with screen directions in capitals (which door, which side of frame); acting beats with calibrated intensity (e.g. 9/10); dialogue with delivery notes; background extras living their own lives. Then an **SFX inventory** of every diegetic sound in order.

- Write constraints as the desired state where possible; repeat critical ones in capitals.
- Light in numbers: clock time, sun angle, Kelvin, shadow length, and an explicit ban on golden hour when it is midday. Speeds in km/h.

## 5. Continuity and iteration

- **Preflight**: don't generate a scene until every returning visual has one approved reference and one stable name.
- **Judge at shot level**: ask which beat worked, where it starts and where it stops; those answers are your edit points. A scene can take its opening, wide, insert and ending from four different generations.
- **Take ledger**: kept fragment → the one job it solves → what was left. If the only reason is "it looks best", re-check the story beat.
- **One variable per pass**: name one visible miss and its replacement state, lock everything already solved. "Make it better" can't protect solved choices. Test: another reviewer can spot the single change.
- **Make the reference more specific instead of rewriting the scene** (a morphing wheel was fixed by attaching an extracted close-up frame of it).
- **Decompose failures**: one bad take can contain several separate problems (an extra booth, a mushy newspaper, a vanishing cap, a teleporting character) → one desired-state correction each. Write what the audience should see, not what to avoid.
- **State hygiene**: once a disguise is removed, later prompts return to the clean reference; never carry an expired state forward.
- **Derived stills**: to make position, cabin and wheel references agree, generate one continuous statics video and freeze frames from it; separate image generations drift. Name each frame by its job.
- **Clean plates**: sort background details into safe / risky / unnecessary; erase text, clutter and distant cars (they turn into clones of the hero car); test the plate in motion before approving it.
- **Casting is continuity**: a face that signals the wrong role fights every later shot.

## 6. Camera language

- Sizes and angles: medium, wide side, tight close-up, frontal close-up, three-quarter front and rear on the car, high wide establish, low angle, POV through the windscreen, diagonal cabin angle, rear-view mirror framing, mirror inserts.
- **Signature car moves**: a lens skimming the asphalt as the car charges and swerves past at the last moment; a chase seen entirely in a mirrored glass facade; an orbit pinned on the headlight; a bumper-height ~50 mm rear-quarter track through an overtake; a wind-blast pass with the camera reacting (the reliable speed shot).
- **Cabin realism**: a fixed handheld position that only vibrates with the car; large-format shallow focus for mirror close-ups; hard sun patches moving through the cabin.
- **Farewell frame**: the camera rises and drifts, watching the car leave without following it.
- **Control complexity by framing problems out** (intersections, full traffic); an aerial shows every lane at once and fails.
- **Blocking first**: start multi-person cabin scenes with a plain frontal "who sits where" angle so later angles inherit it.

## 7. Brand

- Non-IP throughout: an invented marque, invented team and sponsor marks, "no real brands" in every asset prompt; unbranded disguise clothes.

## 8. Assembly

- The timeline exposes what single clips hide (a gag paced too fast; a hero missing from his own ending).
- **Backward blocking for the finale**: split arrival / dialogue / exit; generate the middle first because it fixes where the car sits; mark the stop point on a location photo as a position reference; test the departure before approving the arrival (a parking move that boxes the car in makes the exit impossible).
- **Five audit passes, run separately**: identity; vehicle (all car references describe one car); geography (no teleports or side switches along the route); blocking (seats, curb side, doors, entrances and exits agree between neighbouring shots); story (every setup pays off). Watch once without pausing first.
- Geography fixes as a fixed-geography preamble for the whole sequence (which curb, which door).
- Diegetic SFX in every prompt; music only in the edit.

## 9. Numbers

- About 8 candidates for a hero image, 4 for a location vibe, 3 casting options.
- 4–15 s sequences with exact shot/cut counts.
- Light by clock, sun angle and Kelvin (e.g. early afternoon, high sun, ~5500K); city vs highway speeds in km/h; lens named when it matters.
- Emotion intensity can be a number.
- Do: neutral grey products; one iteration per subfolder; motion-test plates; derive stills from one video; desired states; one variable per retry; exact cut counts.
- Don't: two faces on one sheet; a plate that reveals a later destination; approve an arrival before testing the exit; carry expired states; judge a generation as all-or-nothing.

## Key takeaways

1. Plan a dependency list of assets, each with one approved reference and one shared @name.
2. Give each generation pass one job.
3. Use a fixed template: reference definitions with scopes → technical block with exact cut counts → shot list → SFX inventory.
4. Judge at beat level and keep a take ledger.
5. Clean plates and motion-test them.
6. Derive matching references from one continuous statics video.
7. Correct one variable at a time, as positive desired states.
8. Frame out what you can't control; establish blocking first.
9. Block the finale backward.
10. Audit the final cut in five separate passes.
