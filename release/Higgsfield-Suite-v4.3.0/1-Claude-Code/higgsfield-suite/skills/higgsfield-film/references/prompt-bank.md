# Higgsfield Academy — Prompt Bank (Camera Movements) — condensed study notes

Source: https://higgsfield.ai/academy/apps/prompt-bank (46 examples, 2 pages, all captured).
Philosophy stated by Higgsfield: the camera move is written SEPARATE from the scene — the move prompt keeps working when you swap the frame/scene. Each prompt is a copy-ready template with [bracketed] slots for scene-specific values.

## The universal anatomy of a camera-move prompt (pattern shared by all 46)
1. **One move only, named plainly** ("One continuous dolly in", "Pure TILT UP", "ONE violent whip pan left").
2. **Physical mechanism spelled out** — what physically moves: rotation vs travel vs optics (focal length) vs focus. E.g. zoom = "the entire move is optical, a focal-length change only"; dolly = "the camera physically approaches", "FOV never changes".
3. **Numbers in real-world units** — lens height in meters (0.8 / 1.5 / 1.6 / 1.7 / 2.2), distances (7→2 m), radius (2.5 m / 8 m), altitude (1.2→9 m, 3→25 m), arc degrees (60° / 200° / 360°), FOV in degrees (wide 84°, normal 47°, portrait/tele 29°, tight tele 18°), durations of snaps (0.4 s whip/crash, 1.2 s fast zoom ramps), slider throw (40 cm), offset lanes (0.6 m), follow distance (0.8 m behind shoulder).
4. **Speed profile** — constant speed, ease-in/ease-out, "decelerating into a static hold", "accelerating", "no speed ramps", "brief hold at the top".
5. **Negative constraints (the signature trick)** — an explicit list of every move it is NOT: "no pan, no tilt, no dolly, no truck, no arc, no zoom, no crane, no handheld drift, no speed ramps, no parallax" etc. Each move bans all its neighbors to stop the model from blending moves.
6. **Parallax/perspective physics stated explicitly** — zoom: "zero parallax, background keeps same apparent size"; dolly: "strong parallax, near objects sweep past frame edges"; tracking: "three clean parallax layers" (near/subject/far at different speeds).
7. **Framing rule during the move** — what stays anchored ("subject dead-center at constant size", "horizon stays level", "subject anchored in the lower third", "eyeline just above the lens").
8. **End state** — every prompt closes with the landing: "settle on a clear final composition and hold", or deliberately "ends mid-motion on a live frame — no cut to black, no fade, no freeze".

## Catalog (46 moves, 6 categories)

### Static (1)
- **Static shot** — camera planted, zero motion of any kind (no drift/shake/breathing/stabilization float/micro-drift); all motion comes from the scene; final framing pixel-identical to first.

### Pan & tilt (8)
- **Pan right / Pan left** — pure horizontal rotation from a fixed point ("like a standing head-turn"), ~90°, horizon level, new space enters only through rotation; landing subject stays out of frame until rotation brings it in; settle and hold. Bans travel/dolly/truck/arc/zoom/tilt.
- **Tilt up** — pure vertical rotation upward at constant speed from lower anchor to upper framing (subject lands in upper third); camera position never changes. Bans crane/pedestal/dolly/zoom.
- **Tilt down** — vertical rotation from [+35°] to [−10°], upper anchor → mid-path detail → lower landing framing; decelerate to static hold.
- **Pedestal up / Pedestal down** — whole camera body travels straight vertically (0.8↔2.2 m lens height), lens stays dead level and locked on heading; "framing slides up/down the subject like an elevator window"; horizontal position identical first/last frame.
- **Whip pan left / right** — static composition A → ONE violent 0.4-second full-blur smear rotation → lands on composition B with 2° overshoot-and-settle → static hold. Pure rotation between two static frames.

### Zoom & focus (7)
- **Zoom in** — locked tripod; purely optical; one slow even continuous zoom 84° → 29°/18°; no parallax; perspective constant.
- **Slow zoom out** — 18° → 84°, heavily fortified against the model faking it with a dolly: "NOT a dolly out, NOT a pull-back… camera position and height identical first/last frame; ZERO parallax; new space enters only at frame edges".
- **Fast zoom in / Fast zoom out** — static hold → ONE sharp ~1.2 s ramp between 84° and 18° → static hold on the other framing.
- **Crush zoom** — violent ~0.4 s crash zoom OUT (18°→84°) with real motion blur and a hard stop, between two locked static frames.
- **Dolly zoom (Vertigo)** — camera dollies forward 6→2.5 m WHILE lens zooms out 18→84°, perfectly synchronized; subject's head size stays EXACTLY constant; background stretches/elongates/recedes; both motions start and end together.
- **Rack focus** — tripod hard-locked; the ONLY change is focus: hold sharp on far plane A → one slow smooth rack to near plane B (no hunting, no overshoot) → optional follow focus if subject approaches; exactly one plane sharp at any moment, other melts to bokeh; composition never changes.

### Dolly & tracking (17)
- **Dolly in** — pure forward travel on rails at constant speed, locked lens height 1.5 m, FOV never changes, strong parallax, decelerates into static hold; dead-level travel.
- **Dolly out** — pure rearward travel, lens height 1.6 m; fortified against altitude gain: "the camera NEVER rises… a fixed horizontal set edge holds the exact same height in frame first to last".
- **Push in** — slow creeping forward drift 7→2 m, gimbal-float with "barely perceptible organic sway", "approach should feel like held breath", near-stop at end.
- **Push past** — forward travel on a lane offset ~0.6 m beside the subject; subject grows then exits at frame edge as camera continues without stopping to the reveal beyond; focus racks from subject to far point at the pass; "passes BESIDE the subject, never through them".
- **Tracking / Side tracking** — lateral glide parallel to subject at exactly the speed that keeps framing constant; strict 90° side view; three parallax layers (near objects briefly occluding subject / subject constant at center / background sliding slower).
- **Low tracking** — ground height below knee level, extreme slow motion (~1000 fps look), strict side view, never rises/tilts; ends mid-motion on a live frame (no fade/freeze).
- **Truck right / Truck left** — pure lateral travel, lens axis locked straight ahead, NO compensating pan; subject drifts toward opposite frame edge; lens points same world direction first and last frame.
- **Slider left / Slider right** — compact ~40 cm lateral move on a slider, soft ease-in/out both ends, slow constant pace, clean separation of depth planes; never exceeds the short throw.
- **Arc right / Arc left** — circular path ~60° around subject, locked radius 2.5 m and height, continuous pan keeps subject dead-center at constant size; "the subject stays planted… it is the camera that travels"; bans the "turntable effect" (subject spinning in place).
- **360 orbit** (listed Specialty) — full 360° circle, locked radius/height, one direction, one constant angular speed, returns exactly to opening framing; background streams through the full compass.
- **Follow shot** — locked 0.8 m behind the subject's shoulder, matching walking speed exactly; back of head anchored soft in left third; gentle bob transmitted from the stride; no overtaking.
- **Reverse tracking (walk-and-talk)** — camera travels backward at exactly the subject's walking speed; subject size perfectly constant; world flows past toward camera on both edges; fixed 47° FOV; focus locked on face; eyeline just above lens.
- **Vehicle tracking** — camera travels in tandem with the vehicle, velocity synced precisely (no drifting ahead/falling behind); vehicle steady at constant size while road and scenery rush past on every parallax layer.
- **Chase shot** — sweep in toward running subject then follow handheld; fast unstable, sharp jolts on impacts, imperfect reframes that always recover; shake eases at the end, settle on final composition.

### Aerial & crane (6)
- **Crane up** — jib rise 1.2→9 m with gentle continuous downward tilt keeping subject anchored in lower third as the world opens; one continuous vertical reveal easing into a high hold.
- **Crane down** — vertical descent from a high fixed point facing the target; tilt eases from steep down-angle to eye level; can inherit world motion (rolling ship) without auto-leveling; hold at top → smooth descent → ease-out.
- **Drone orbit** — constant-speed circular flight, 8 m radius, 4 m altitude, ~200° arc, horizon rotating continuously behind subject.
- **Drone push in** — skim low and fast over terrain toward target with gentle banking, climb along slope, pitch up hard tracking a rising subject overhead; "real flight inertia, no instant direction changes"; speed ramps to full throttle.
- **Aerial pullback** — start 2.5 m ahead at 3 m altitude → fly backward+upward continuously accelerating to ~40 m distance / 25 m altitude; subject stays centered while shrinking; horizon rises through frame.
- **Helicopter shot** — slow counter-clockwise long-lens orbit like a stabilized news gimbal, slight operator overshoots/corrections, compressed telephoto stacking through haze; then ONE snap-zoom punch-in on a detail (zoom within the take, not a cut) that overshoots, hunts focus a beat, locks; frame jolts on impact, damps, settles trembling.

### Specialty (7)
- **Handheld** — raw shoulder-rig: visible shake, operator breathing, rolling horizon, imperfect reframes that recover; path written as arrows (opening angle → half-circle drift → lean-in to CU → pull-back and hold); "never stabilized, no gimbal float".
- **POV** — camera is a person's eyes at 1.7 m walking start→end; vertical bob synced to steps, lateral sway, organic head micro-rotations; hands enter frame only for the interaction; walk stops on a trigger event.
- **Snorricam (body-mounted)** — rigid chest rig facing back at the subject; face/torso locked to frame center; the WORLD inherits the walk as bob and sway behind their shoulders.
- **Bullet time** — time near-freezes in the scene (droplets/debris locked mid-air, zero drift) while the camera alone sweeps a smooth arc at normal speed; settles on a striking new angle of the frozen instant before time releases.
- **Robot arm (motion control)** — one fast perfectly smooth path through 4 named positions (front ECU → side arc → low angle w/ slight dutch → top-down 3/4), ~1 s per glide, soft ease-in/out, brief readable holds at each; machined quality, no shake/whips/motion blur.
- **Timelapse (hybrid)** — single slow smooth pull-back while TWO time speeds coexist: world runs in time-lapse (day→night→morning→rain→day, smooth in-frame light morphs) while the subject moves in real time.
- **Crush zoom / 360 orbit** cross-listed above.

## FOV vocabulary (used across the whole Academy)
- 84° = wide
- 47° = "neutral"/normal (dialogue, walk-and-talk)
- 29° = portrait compression (close-ups, finds)
- 18° = tight telephoto (dramatic, crash zooms, dolly zoom endpoints)
