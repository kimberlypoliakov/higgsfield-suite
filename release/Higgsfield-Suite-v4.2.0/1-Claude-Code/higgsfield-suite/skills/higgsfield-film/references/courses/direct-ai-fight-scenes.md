# Directing AI fight scenes through controlled iteration — technique notes

Source course: `direct-ai-fight-scenes` (5 lessons), Higgsfield Academy. These are our own technique notes, written after studying the course; no prompts or briefs are copied from it. For the course itself, see higgsfield.ai/academy.

Subject: the course breaks down one produced fight sequence (a tired hero against a giant monster with a bone blade, and an army rising from snow beneath a landmark tree) and teaches the discipline behind it. Lock references before any motion, hand short measured briefs to Claude or a prompt skill for expansion, read each batch as evidence, and correct exactly one level at a time.

## 1. Pipeline

1. **Watch the finished result as a continuity problem.** On a first watch, track three things: who owns the frame, where the threat comes from, and which way the next shot must face.
2. **Preflight: lock references** for the hero, the monster, the army and the location. Add a scene-specific hero sheet showing fatigue and pain, because that body state must hold through the whole sequence.
3. **Give each reference one continuity job** you can test later (§3).
4. **Lock geography with paired views**: one view facing the landmark, one deliberately empty reverse view, and a fog wall that limits depth. Readiness test: if the camera turned 180° now, which approved reference describes the frame? If none, geography isn't locked.
5. **Write a short, measured brief per shot**: a start point, a path, a timed state change and an end frame, with @handles. Let Claude or the skill expand it.
6. **Generate a batch** (about four takes) and read them together as evidence.
7. **Diagnose the level that failed** (asset, action, camera or roll) and make the smallest justified change.
8. **Reroll briefs that work; rewrite only the lock that failed.** Repeat shot by shot.

## 2. Model behaviour

- Batches contain structural failures (they repeat across takes, so the brief or references are at fault) and one-off defects (another roll fixes them).
- Negative bans ("no CGI", "not a game", "no handles") don't steer the model. Positive, visible instructions do.

## 3. Reference board (one job each)

- **Tired hero**: face, costume, body state, fatigue. A scene-specific sheet, separate from a generic one.
- **Monster**: scale (a set height in metres), skull-like head, and how the arm blade is built (bone growing from the elbow, no hand, no hilt).
- **Army**: one reusable reference at first. Split into heavy and light silhouette classes only after the first batch shows clones. Fix when the evidence demands it, not in advance.
- **Landmark view**: front direction and threat direction.
- **Empty reverse view**: what the camera sees when it turns back, so pull-backs and arcs don't invent new landscape.
- **Fog wall**: a bounded depth field.
- **A transformed state** as its own character reference.
- Preflight success isn't "many images". It's every recurring person, the crowd, and each camera direction having one stable visual source.

## 4. Video settings

- By default, one continuous 15 s take with no cuts. An impact moment is exactly two shots joined by one frame-accurate match cut. A climactic fight is split into four shots.
- Name the camera platform (e.g. FPV drone) and give an explicit direction ("pull straight back", not "dynamic").
- Choreograph time effects inside the brief: freeze before contact → slow 180° orbit → back to real time at the shatter.

## 5. Brief format

- **Header** naming the scene and sequence.
- **Coverage contract**: number of shots and continuity (one continuous take of N seconds; two shots with one match cut; N shots).
- **Beats in camera order**, each clause changing something you can locate or time.
- **@references** for who is present.
- **Locks**: feet planted, an empty formation centre, the hero absent from this shot, exact gaps between chargers.
- **Measurements** where scale matters: start distance and height → a half-circle arc → end distance and height; a state change in under half a second.
- **Behavioural comparisons instead of adjectives**: describe a transformation as mechanical and fast, like a weapon deploying, not a magical sequence. What carries it is the contrast (unarmoured → sub-second snap → armoured).
- **A defined end frame, then hold it.** Include any closing dialogue cue.
- For coverage: per-shot lens labels (50 / 24 / 85 / 35 mm) and no negative bans.

**Measurability test**: if you can't sketch the shot as start point → path → timed change → end frame, it isn't ready. You should be able to point to a layer, a distance, a duration and the held final composition before adding any style language.

## 6. Camera language

- Moves: a continuous FPV pull-back; a sideways track through ranks; dropping low and pushing through legs; a rising crane into a heroic wide; a half-circle closing arc with numeric start and end; a 180° slow orbit around a frozen instant.
- **Each framing has an information job**: an orbit maps geography and encirclement; a low angle magnifies mass (a blow hits the ground and sends a shockwave); a close-up makes a fast counter readable; a wide proves reach and consequence. Lens labels aren't decoration; each framing changes what the edit can prove.
- **Anti-pattern, game-like coverage**: one floating camera trailing behind the character, following without making new decisions. Test it: read only the camera plan without the action words. If every setup shows the same information, you still have one viewpoint split into cosmetic cuts.
- Two final checks: does each shot reveal something the previous one couldn't? Does the prompt describe the frame you want rather than repeat a label you don't want?

## 7. Action direction

- **Show scale with depth layers, not claims**: one sharp foreground figure + a dense middle formation + silhouettes fading into fog. Only a few figures need detail; the layers and limited visibility imply the rest.
- **Stage large actions in beats**, each one locatable and timed (climb out → track → low push → empty centre → everyone drops into stance at once → held freeze).
- **Transformations are timed state changes**: one abrupt sub-second change inside a numerically defined camera path, with before and after carried by separate references.
- **Impact cuts have three linked locks**: **pose** (the last frame of shot one equals the first frame of shot two), **time** (the orbit holds the near-contact instant and speed returns exactly at the break), **material** (state which surface meets which, and which one breaks). The frozen pose is a continuity asset in its own right.
- **Fight grammar**: attacks from every side, parries and counters, defeated enemies dissolving, heavy impacts with weight, all stated as visible images.
- **Reading order for an impact take**: end pose vs start pose → the blade gap through the orbit → the moment time speeds up and which material breaks.

## 8. Diagnosis

- A failure that repeats points to the brief or the references. A one-off defect after the movement works needs another roll.
- Separate locks from variables first: identity, environment and camera direction. If they held, don't rewrite them when something else fails.
- Complexity alone is no reason to rewrite. "Almost right" is not a diagnosis; name the failing lock (pose, time, material or image quality).
- Examples:
  - Figures emerge as a motion smear → the action lacks a clear visual progression → clarify the emergence, keep the scene.
  - The crowd looks cloned → a generic crowd has no silhouette classes → add distinct class references.
  - A pull-back stays flat → the path keeps one height and one framing idea → start on an extreme close-up and end in a raised wide.
- **The wrong body part keeps appearing** (a hand holding a weapon instead of a blade growing from the arm): repeating bans doesn't help. Give a positive, visible instruction instead: raise the arm so its construction faces the camera. That change made the take work.

## 9. Controlled iteration

- **Don't reward a bad result with a total rewrite.** Mark what already works and keep those instructions word for word.
- Three sorting questions: does it repeat across the batch? Does it point to a missing reference? Does it appear in only one roll?
- Fix at exactly one level: **asset** (add or split a reference), **action** (clarify a beat), **camera** (change path or framing), or **roll** (regenerate unchanged).
- A cleaner take from the same brief is a better roll, not evidence that the concept was wrong.
- **Replace every ban with a picture**: "not a game" → where is the camera and why does this shot exist; "no cheap effects" → what texture, light, debris and contact are visible; "not weightless" → what bends, stops, recoils or travels after the hit.
- Make corrections only when the evidence calls for them.

## 10. Numbers

- 15 s continuous takes; batches of ~4; a two-shot match cut; four-shot fight coverage.
- A giant at a fixed height; a weapon built into the body.
- A transformation arc with numeric start and end distance and height; a state change under 0.5 s.
- Lenses 50 / 24 / 85 / 35 mm, each with a job.
- 2 location views + 1 fog wall; the 180° turn test.
- 3 first-watch tracks, 3 impact locks, 4 diagnosis levels, 3 depth layers.
- Positive instructions only; every clause changes something you can locate or time; end frames defined and held.

## Key takeaways

1. Blueprint before motion: references for every recurring person, the crowd and every camera direction, including an empty reverse view and a fog wall.
2. One testable continuity job per reference.
3. Direct with measurements, not intensity words.
4. Show scale with depth layers and limited visibility.
5. Transformations: a sub-second mechanical change inside a measured camera path, with before and after references.
6. Impact match cuts: lock pose, time and material, and check them in that order.
7. Read batches as evidence; repeated failures mean the brief, one-offs mean another roll.
8. Fix at one level only: asset, action, camera or roll.
9. Replace bans with positive pictures.
10. Give every cut an information job, or the coverage is still game-like.
