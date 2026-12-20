# Course Notes: "How to evaluate AI filmmaking demos" (seedance-25-ai-filmmaking, 11 lessons)

Our own technique notes written after studying the course; no prompts are copied from it. For the course itself see higgsfield.ai/academy.

Instructor framing: this course is not about generating video — it is a reviewer's methodology for judging AI filmmaking demos (specifically a Seedance 2.5 showcase reel) so the verdict becomes a defensible production decision instead of a vibe. Every lesson takes one demo clip type (music video, dance, transformation, UGC ad, cinematic pullback, dialogue drama, surreal world) and teaches a targeted inspection pass for it.

## 1. THE PIPELINE ORDER (the review workflow)

The course's "pipeline" is an evaluation loop, not a generation loop:

1. **Watch once without stopping** — absorb the showcase as intended (it is designed to impress on first watch).
2. **Choose ONE review pass** — replay the clip with exactly one question in mind. Never judge camera, faces, bodies, lighting, and resolution in a single pass.
3. **Replay per pass** — one of six evidence categories (see section 8).
4. **Write an evidence note**, not an adjective — the required note format is two-part: "I saw ___, so I would ___." (first half records observable evidence; second half converts it into a decision).
5. **Judge at the intended delivery size** — re-review the output at the screen size/crop it will actually ship at.
6. **Issue a scoped verdict** using the four-row framework (Capability / Constraint / Context / Verdict) and the closing verdict template (section 10).

No image-generation, asset sheets, or prompting stages appear in this course — it is purely about reading finished video as evidence.

## 2. SEEDANCE 2.5 vs 2.0

- The demo's Seedance **2.5 examples are described as 720p**, and the **2.0 comparison footage as 4K**. The course explicitly says to treat those as claims made by this source and to verify the current product interface before planning a real job — model availability and output specs change.
- The central trade-off the course is built around: **a lower-resolution (2.5) result may handle motion better, while a sharper (2.0/4K) result may still lose identity or body continuity**. You are told to record both findings rather than force one score.
- Softness that is invisible on a phone becomes obvious on a TV or in a wide crop — so 2.5's 720p output is judged relative to delivery context, not in the abstract.
- Practically, the course teaches that 2.5's showcased strengths are complex camera trajectories, coordinated facial performance, choreography, transformations, and world coherence — and its visible limit is delivery resolution/sharpness. (Lesson 11 crystallizes this as "name the trade-off.")

## 3. ASSET / IMAGE GENERATION

Not covered in this course — no image models, sheets, or @handles are taught here. (Those appear in the companion generation courses.)

## 4. VIDEO PARAMETERS

Only mentioned as evaluation dimensions, not as settings you set:
- Resolution: 720p (2.5 demo claims) vs 4K (2.0 comparison); "intended resolution" is one of the six delivery-constraint checks.
- Crop / aspect: judge at the intended crop; wide crops magnify facial softness; one lesson audits a **vertical** (phone-format) UGC ad.
- Screen size and duration are part of the "delivery constraint" pass: judge the result at its intended resolution, crop, screen, and duration.

## 5. PROMPT ANATOMY

Not taught in this course. The only template it provides is a review-note pattern: state the delivery context you would use the result for, the context you would not, and the visible evidence that holds versus the specific constraint that fails.

## 6. CAMERA LANGUAGE (as reading vocabulary)

- Describe camera paths with **physical verbs**: push, rise, drop, orbit, whip, settle. If your best description of a camera move is "the shot changes," the edit is hiding something — inspect the cut again.
- A visible full trajectory (whip up → push toward face → drop → orbit) is stronger evidence than two views connected by a cut that skips the difficult connecting movement.
- Camera-motion verification trick: track **one detail on the subject** (scar, sleeve) and **one detail in the scene** (horizon, a light source); both must move consistently as the viewpoint changes.
- A long take is not automatically better — the question is whether the clip *shows* the movement or asks the edit to *imply* it.
- Lens behavior as evidence (music-video lesson): a real fisheye distorts face/hand/set by different amounts according to distance from the lens (depth response); a fake fisheye is a curved border around a comparatively flat subject — a filter imitating a lens.
- Pullback geography (lesson 8): near/middle/far layers must change scale in a way one physical camera could plausibly produce; accelerating pullbacks that compress depth and break distant detail are a failure signature.

## 7. ACTION / PERFORMANCE READING

- **Face under strain** (lesson 4): mute the clip first. A convincing scream lives in the whole face and neck: (1) open mouth and jaw — the lower face changes as one structure, not just lips; (2) neck and throat — visible tension matching the effort; (3) eyes and brow — the upper face commits to the same beat instead of holding a neutral mask. Then re-watch in motion looking for preparation → peak effort → release; one frozen strained face held for the whole sound is a fail-tell. If the face is too small to inspect, mark it **inconclusive** — never convert missing evidence into a pass or fail.
- **Choreography** (lesson 5): repeated moves are the best test material because the same move appears several times and two bodies must agree. Inspect one repeated move at three moments — **Entry** (plausible balance and joint positions), **Contact** (arms/legs stay separate through the fastest overlap), **Recovery** (body continues naturally rather than resetting). Check the floor reflection at the same three moments — it is a second rendering of the movement, so body/reflection disagreement is hard evidence. If the edit cuts exactly at contact, replay one beat before and after it — that is where hidden resets live.
- **Transformation** (lesson 6): a transformation is more than a reveal frame — setup, changing body, damage to the scene, and return to the original must connect as one event. Track continuity anchors (identity: face/glasses; location: garage, pillars, wet floor, overhead lights) and, critically, **consequences**: embers must settle into rubble and the rubble must still be there after the character returns. Forms switching across hard cuts while the environment flickers = outcomes shown without a continuous transformation. List the stable details before judging the creature design.
- **UGC / handheld** (lesson 7): audit **contact points** where body meets object (fingers on glasses, straps on hand, phone set down on a rock) — these frames must explain position and weight and expose errors fastest. Check that handheld wobble precedes placement, the frame settles after placement, and pans follow plausible wrist motion. Log face/lip-sync/coverage issues separately; keep each pass single-purpose.
- **Drama / dialogue** (lesson 9): at every reverse shot check three things — eyelines preserve who faces whom; light source (candlelight) keeps plausible direction and flicker; each reaction develops the argument instead of resetting to neutral. Also check that the edit actually reaches the dramatic beat it builds toward (the weak version had the setup but no final beat). Separating these tells you whether a problem is performance, screen direction, lighting, or edit timing.

## 8. EVALUATION CRITERIA (the six review passes — the heart of the course)

1. **Camera trajectory** — trace position, scale, and direction through the hardest movement.
2. **Edit continuity** — follow one performer, costume detail, or prop across every cut.
3. **Facial performance** — check whether mouth, jaw, eyes, throat, and timing act together.
4. **Body choreography** — track limbs, posture, weight, and reflections through repeated motion.
5. **World coherence** — keep landmarks, perspective, light, and background motion logically connected.
6. **Delivery constraint** — judge the result at its intended resolution, crop, screen, and duration.

Per-pass checks taught across lessons:
- Cut auditing: pause at every cut and ask what the camera or subject *would have had to do next*. Cuts cluster at body crossings, sharp perspective changes, and moments needing more depth. One cut proves little; a repeated pattern of cuts hiding the same difficulty is meaningful evidence.
- Nested-screen checksum (lesson 8): monitors/screens inside the shot must show the same event consistently at two scales — a demanding continuity detail that works as a built-in integrity check.
- Impossible worlds (lesson 10): spectacle does not excuse spatial questions. Freeze the busiest frame and ask ordinary questions: Is this still the same person? Where is the ground plane? Which way is the machinery moving? What lights the face? Complexity counts only if elements keep a stable role; the anchor rule is **one person, one object, one movement, one light source**.

## 9. ITERATION & FIXING

This course's version of "fixing" is fixing the *review*, not the clip:
- Replace adjectives with evidence another reviewer can find and challenge (e.g. lens distortion that varies with depth, a performer who stays recognisable across sets, highlights that follow movement).
- A result can pass one test and fail another — record both instead of averaging into a single score.
- Inconclusive is a legitimate verdict when the subject is too small/distant to inspect.
- The reviewer's output feeds production decisions: an evidence note can guide an edit, a model choice or a reshoot.

## 10. NUMBERS & RULES OF THUMB

- 6 review passes; exactly 1 pass per replay.
- 3-moment choreography check (entry / contact / recovery); replay 1 beat before and after a contact cut.
- 3 facial zones for strain (mouth+jaw / neck+throat / eyes+brow); watch muted first.
- 3 reverse-shot checks in drama (eyeline / light direction+flicker / developing reaction).
- 4-row verdict framework: Capability = passed stress test; Constraint = visible limit; Context = intended screen and crop; Verdict = safe and unsafe use.
- 2.5 demo = 720p claim; 2.0 comparison = 4K claim; verify in the current product before promising a delivery format.
- Anchors for surreal worlds: 1 person, 1 object, 1 movement, 1 light source.
- Note format: "I saw ___, so I would ___."
- Verdict pattern: usable for [delivery context], not for [failure context], because [visible evidence] holds while [specific constraint] does not.

## KEY TAKEAWAYS

1. Review one kind of evidence per replay — six defined passes (camera trajectory, edit continuity, facial performance, body choreography, world coherence, delivery constraint); never all at once.
2. Ban adjectives; every note must be falsifiable evidence in the form "I saw ___, so I would ___."
3. Describe camera moves with physical verbs (push, rise, drop, orbit, whip, settle); if you can only say "the shot changes," the edit is hiding the hard part.
4. Track one subject detail plus one scene detail through any camera move — both must move consistently.
5. Pause on every cut and ask what would have had to happen next; a repeating pattern of cuts at the same difficulty (body crossings, perspective jumps) is the real tell.
6. Judge faces muted first, and demand whole-face coordination (mouth/jaw, throat, eyes/brow) plus preparation-peak-release motion; too-small-to-inspect = inconclusive, not pass or fail.
7. For choreography, audit one repeated move at entry/contact/recovery and use reflections as a free second render of the truth.
8. Transformations and impossible worlds are continuity problems: anchors (identity, location, light) and consequences (damage that persists) matter more than the spectacle.
9. Always evaluate at the intended delivery resolution, crop, and screen size — Seedance 2.5's 720p motion strengths vs 2.0's 4K sharpness is a trade-off you must name per use case, and specs must be re-verified in the product before promising delivery.
10. Scoped verdicts beat scores: state capability, constraint, context, and safe/unsafe use — a clip can legitimately pass one test and fail another.
