# AI VFX on real footage — technique notes

> הערה: הקורס צולם על Seedance 2.0. בסקיל הזה הכל מבוצע ב-Seedance 2.5 (עד 30 שניות, עד 4K).

Source course: `ai-vfx-real-footage` (11 lessons), Higgsfield Academy. These are our own technique notes, written after studying the course; they contain no prompts copied from it. For the course itself, see higgsfield.ai/academy.

Core idea: big VFX shots from ordinary camera clips, with no green screen, rotoscoping or tracking. It's one move repeated, video-to-video in Seedance, at three levels of difficulty.

## 1. Pipeline

1. **Shoot a real clip** already knowing what it will become. That planning happens on set.
2. **Give the clip to Claude.** Claude reads it as frames, so it knows the person, the movement, the light and the camera move.
3. **A Seedance prompting skill writes the prompt**: a keep-list (everything that must stay exactly as shot) plus one change instruction, including the second the effect starts. The human's job is to say clearly what should change.
4. **Optionally design a reference image** (e.g. a creature) in GPT Image and attach it.
5. **Run in Seedance** with the clip attached as the video input, at native 4K.
6. **Crop**: at 4K, one generation can yield 2–3 sharp shots.
7. **Iterate one change at a time.** When a look drifts, attach a mood reference image instead of adding more words.

Three levels:
- **Level 1, swap the world** around an untouched performer.
- **Level 2, change one element** (head on fire, a hand becomes a snake, creatures behind you).
- **Level 3, handheld showcase**: moving camera, where angle, parallax and shake all change at once.

## 2. Real-footage input

- The clip keeps everything that makes the shot yours (walk, timing, clothing movement); only what you name changes.
- **Source block**: tag the clip (`@source` or a video tag), then write one dense factual paragraph about what's in it: appearance details, action, location, light, camera rig and move, and key performance beats with timestamps.
- **End the source block with a preserve/change contract**: preserve identity, face, wardrobe, framing, lens and camera motion; change only X; do not reframe, retime, relight or recut; carry the source over one-to-one.
- **Good source footage** has a clear real anchor near the camera (face, hands, dashboard), a performance beat to hang the effect on (a snap, a turn, quickening steps), and a move that already suits the destination world (e.g. monkey bars that can become temple rungs, stairs that can become a ship deck).
- **One sentence at a time**: the human instruction is one blunt sentence; the skill expands it into the full keep-list. To learn, copy a working prompt and change one thing.

## 3. Techniques

### World swap, near-static camera
- The keep-list locks identity, wardrobe, gesture, framing, lens and handheld motion.
- Keep the real world for the first beat, then flip on a named trigger. A sun flare blooming to white works as a wipe that hides the transition.
- The new world keeps the same key light direction, adds only plausible bounce light, matches lens, depth of field and grain, and gives the subject a soft contact shadow so he isn't pasted in.

### World swap, moving camera (driving)
- The keep-list grows: subject, car, seatbelt, rig framing, camera position and driving motion preserved; replace only the background.
- Because the model works from your plate, the new world inherits the real motion, so parallax comes out right automatically.
- The generated world relights you for free (neon across paint, lava glow under the chin).
- One locked plate, many worlds: rerun the same keep-list with different world paragraphs; declare a time-of-day change up front.

### One element on yourself (fire)
- One sentence; everything else locked.
- Video-to-video makes the effect ride the head as it turns.
- **The effect must light the subject**: firelight on face, neck and nearby glossy surfaces. Fire that doesn't light the face always looks like a sticker.
- Details: ignition point and spread direction; hair keeps its shape; heat haze warps the background; embers die in the air. Native 4K keeps fine particles clean.

### Body-part transformation (hand → snake)
- Hands are universally known, so the fix is restraint: change only that arm; lock everything else including the spoken performance.
- Tie the morph to a spoken line, state its pace (quick, but neither abrupt nor slow), and give an end state (no hand remains).
- **Give the new thing its own will**: it moves independently and never mirrors the other hand, or it reads as a graphic.
- **Match the daylight**: same key and softness, contact shadow where it meets the sleeve, matched haze, depth of field, lens and grain; never crisper or a different colour temperature. Ban the CGI/plastic/game look.

### Add a creature with a reference image
- Design it first and attach it, scoped to appearance, texture and colour only; ignore the photo's background and light.
- **Request coverage you never shot**: a short telephoto opening (~300 mm look) that snaps out to land exactly on the original framing, after which your take plays with lip-sync intact. One generation, two shots.
- Anchor it: claws on ledges, soft contact shadows, same key direction, matched haze and depth of field so it sits at the right distance.

### Full handheld reskin
- Motion-transfer clause: action, stance, timing, expression and the full camera path stay exactly as shot; only wardrobe, environment, grade and audio change.
- **Let the model add physics you didn't shoot**: slipstream in hair and clothes, propeller blur, banking, clouds in parallax. This invented physics sells the shot.
- **Reskin = one-to-one object mapping**: each real object is named with its new identity (ladder rig → old iron rungs in stone; ground → chasm; handrails → rigging). Wardrobe and grade change in the same pass.
- Rule: lock the motion, rebuild the world. The more your real move stays put, the more the world can change.

### Living giants
- Lock them into your light (same overcast daylight, grade, mist, rain, aerial perspective, wet contact shadows, reflections).
- Hide them in your atmosphere: behind mist and trunks, never fully crisp, long-lens shallow focus, rain between camera and animal.
- **Weight sells size**: slow, heavy, minimal motion (neck sway, blink, breath, heavy steps); never fast, floaty or looping. Skin: wrinkled, cracked, matte, muddy.
- Time the scare to the performer's own beat (the creature moves as he turns).
- Several creatures: declare one species and build for all, then describe the anatomy once in detail.

### Maximum chaos with a full relight
- An ordinary walk down stairs can become fleeing across a storm-hit ship: reskin mapping + wardrobe + night storm relight.
- **Scale is in the light**: everything shares the same cold storm light and the same lightning flashes; wide framing, haze and strong foreground/background separation.
- Scale devices: tentacles bigger than the mast, some far in the background only for scale, never the full body, water pouring off, detail revealed only in flashes.

## 4. Assets

- One still in the whole course: the creature reference, designed in GPT Image and scoped to appearance only.
- Naming: the video as `@source` or a video tag; images as id tags or an inline handle.
- Environment stills come back as a fix: if a graded mood drifts, attach one environment image as a mood-only reference.

## 5. Video settings

- Seedance video-to-video on Higgsfield, native 4K (real resolution, not an upscale).
- In every prompt, as text: realism flag, 16:9, a duration in seconds (5–12 s in the course), an audio policy (SFX only / SFX + source dialogue), no music, a no-real-brands line, and no on-screen text or watermark.
- Why 4K: at 1080p fine detail warps, text garbles and lip-sync drifts when cropping.

## 6. Prompt skeleton

1. **Source block** with a factual description and the preserve/change contract.
2. **Reference block(s)** (optional), each with a scope sentence.
3. **Spec line**: realism, aspect, duration, grade summary, a one-line preserve/replace recap, the no-brands line, audio mode.
4. **Shot/action body**: a continuous shot matching the source frame for frame; what the subject keeps doing; the change with trigger time, direction, pace and end state; the new world in concrete physical nouns; how added elements behave.
5. **Integration/lighting paragraph**: same key direction and softness, the new element graded into the plate, contact shadows, matching exposure, colour temperature, lens, bloom, grain, depth of field and haze; never pasted or crisper.
6. **Lock-down recap**: identity, performance and camera identical; only X is new; no text or watermark.
7. **Audio**: diegetic sounds synced to the beats; no music.

Units: trigger times in tenths of a second, lens looks in mm, hex codes for design colours, grading vocabulary (teal/amber, crushed blacks, bloom, grain, anamorphic falloff).

## 7. Camera language

- Describe the camera twice: factually in the source block, and as a lock in the body (same move, framing, scale and shake, frame for frame).
- Handheld shake is preserved, never smoothed; it is part of the realism.
- You can prepend invented coverage, as long as it returns to an exact match of the original framing.
- On a moving camera, specify that new world elements share the camera's parallax direction and speed.

## 8. Iteration

- One change per run.
- **Looks pasted on**: add light spill, contact shadows and occlusion behind edges.
- **An added limb copies your gestures**: give it independent behaviour.
- **Too crisp or wrong colour**: grade it into the plate and hide it in atmosphere.
- **Night relight**: face drift is more likely, so check the face on the first take.
- **Mood drifts**: attach a mood-only reference image rather than more prose.
- **A creature looks CG**: ask for documentary realism, a wet matte hide, slow heavy motion and living eyes.

## 9. Numbers and rules

- Five rules: keep a real anchor; watch the edges; respect parallax; change one thing at a time; shoot for 4K.
- Trigger timing to tenths of a second; a prepended opener of about 1 s.
- 5–12 s, 16:9, native 4K; 2–3 usable crops per generation.
- Never show a whole creature crisp.
- First attempt: add something behind you.

## Key takeaways

1. It's one move: video-to-video, the same shot out with only the named part changed.
2. Claude reads the clip and writes the prompt; you supply one clear sentence.
3. The keep-list is the trick, and it grows with camera movement.
4. Always keep a real anchor in frame.
5. One change reads as a transformation; many changes read as a glitch.
6. Tie every effect to a performance trigger at an exact second.
7. Integration is lighting: lit by the scene, lighting the subject back, shadowed, behind edges, never crisper.
8. Design specific looks as scoped reference images; re-attach mood references when a look drifts.
9. You can ask for coverage and physics you never shot.
10. Generate at native 4K for detail, lip-sync and crop room.
