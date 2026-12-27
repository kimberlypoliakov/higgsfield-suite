# AI animated short in many styles — technique notes

> הערה: הקורס צולם על Seedance 2.0. בסקיל הזה הכל מבוצע ב-Seedance 2.5 (עד 30 שניות, עד 4K).

Source course: `ai-animated-short` (11 lessons), Higgsfield Academy. Our own technique notes written after studying the course; no prompts copied from it. For the course see higgsfield.ai/academy.

Subject: one continuous story in eight scenes, each in a completely different animation style. The same hero and the same wristwatch must survive every style jump. Tools: Soul Cinema for keyframes, Nano Banana Pro for sheets and edits, Claude as prompt writer, Seedance for motion.

Story shape: a late hero uses a smartwatch "fastest route" option that teleports him through several style worlds (western, chibi arena, neon rooftop, ink manga, clay underworld, a live-action wedding with a cartoon intruder) before landing in a photoreal ending.

## 1. Pipeline (a four-step loop per scene)

1. **Claude writes the scene prompt** from plain-language beats, the references, and the previous scene's prompt.
2. **Seedance executes it**: one ≤15 s generation per scene.
3. **Soul Cinema and Nano Banana Pro supply the building blocks**: keyframes, sheets, targeted edits.
4. **The previous scene's finished video is handed forward** as a reference for the next scene. This is what holds hero and prop steady.

Per scene in practice:
1. Keyframe in Soul Cinema: enhancer on, a very short prompt, batches of 4, pick the best.
2. If a keyframe is close, fix it in Nano Banana Pro rather than rerolling.
3. For extreme style jumps, first build a sheet: give Claude the existing refs, it writes a sheet prompt in the target style, Nano Banana Pro renders it.
4. Claude assembles the Seedance prompt from: new keyframe + relevant sheets + previous scene's prompt + plain beat description. Ask for shot-by-shot structure, not one flat description.
5. Seedance gets three inputs: the prompt, the keyframe as style reference, and the previous scene's video to extend.
6. Every scene ends on a white flash / smash cut, which is where the next scene picks up, so the edit is nearly automatic.

## 2. Reference discipline

- Lock the hero's look first; every scene depends on it.
- In every generation, state each attached asset's role: character + style reference; style reference only (and explicitly do not use any person in it, create a new character in that style); the prop reference to match exactly in all frames; the video to extend.

## 3. Consistency across styles

- **Hand the previous video forward, not just text.** Text descriptions drift over generations; a video reference does not.
- **Invariants travel as text** in every prompt (age, hair, build, outfit, the watch on the left wrist), while the rendering of the hero is redefined per style.
- **A prop sheet for anything in every scene**: Claude writes it from the hero keyframe in the same style; Nano Banana Pro renders it with materials, internals, and several orthographic views (front, side, back, top) so the model knows it from every angle.
- **Style-specific character sheets** for extreme jumps (e.g. an ink manga version built from the first keyframe + the prop sheet).
- **Scope style references** that contain people so their identity doesn't bleed into the hero.

## 4. Scene design

- One ≤15 s generation per scene with several angles and cuts; short generations are easier to edit.
- Write scenes as timed beat blocks and always end on the teleport flash.
- **A style is a grammar, not a filter.** Name the format's own devices or you'll get a reskin: manga needs ink SFX lettering, speed lines, sweat drops, screentone; low-poly needs stiff blocky motion; claymation needs fingerprints, melting, squash; a cartoon in live action needs dust puffs, stars and exaggerated expressions.
- **Sell each world with one small, style-native gag**, and give side characters their own reaction to the event instead of generic reactions.
- **Contrast as a tool**: a flat cartoon in photoreal footage reads as wrong on purpose; returning to photoreal marks the story landing in reality.
- **You don't always need a keyframe**: when a scene continues the previous one, a locked prop sheet + the original prompt + a text description can be enough; the model can even invent a matching new character from one line.

## 5. Assets

- **Keyframes in Soul Cinema**: tiny prompts (style + subject + setting), enhancer on, batches of 4, reroll whole batches until one lands.
- **Prop sheet** (Nano Banana Pro): orthographic views, exploded internals, material breakdown, sheet layout with callouts, consistent proportions.
- **Style character sheet** (Nano Banana Pro) with the style's hard rules (e.g. black ink only, no grey, heavy nib lines).
- **Surgical keyframe repairs** (Nano Banana Pro): change only the named attributes, list what must be preserved (light, environment, angle, depth of field, other characters); or swap only a face/hair to match another image, changing nothing else.
- **Reference names in prompts**: `@image1`, `@video1`, positional image tags, `@char`; each with one role sentence.
- Division of labour: Soul Cinema sets the style; Nano Banana Pro corrects the character on top of it, as an edit, not a new generation.

## 6. Video settings

- Seedance for motion; ≤15 s per scene in the course (Seedance 2.5 allows longer).
- Mostly 2.35:1 at 24 fps; a manga scene may use 16:9 with a free handheld camera.
- Extension mechanic: extend the previous video and continue exactly from its final white flash.
- The style block is the last paragraph of every scene prompt.

## 7. Prompt anatomy

**Keyframe prompts** are tiny: a style word, a subject, a setting. No camera or light language. Busy multi-element keyframes need more rerolls.

**Scene prompts** (Claude-written), same skeleton every time:
1. **Extension header**: extend the previous video from its last white frame.
2. **Reference declarations**, one sentence per asset with its role and scope.
3. **Character block**: invariant identity, wardrobe, the prop, and an expression vocabulary suited to the style.
4. **Format line**: style name, aspect, duration, hard limits (e.g. black and white only, no 3D), camera policy.
5. **Timed beat blocks**: named windows with second ranges, each with action, expressions, shot calls and any on-screen text or SFX for that window.
6. **Style block** (last): full aesthetic restatement + aspect and fps.

Useful vocabulary: exact second ranges; UI text quoted inside brackets; SFX lettering tied to the action that triggers it; distances for tension (centimetres); exact clock times.

## 8. Camera language

- Shot calls inside the beat blocks: ultra-wide top shot, wide reveal with a tiny hero, ECU on a finger and dial, MCU, lateral tracking, slow dolly-in, slow pull-back to white, intercutting several ECUs in a slow-motion set piece.
- Energy modifiers: shaky handheld pans, quick snap cuts with motion-blur streaks, Dutch angles, anime speed lines.
- **Slow-motion rule**: everything in the shot is slow (rain, vehicles, projectiles) except the one event that snaps back to full speed. That contrast sells the slow motion.
- End with cut language (a single white frame, smash cut), never a fade, so the next generation has a clean frame to extend.

## 9. Iteration

- Reroll cheaply at the keyframe stage; simple prompts often land first try.
- When a frame is ~80% right, edit it with an explicit preserve list instead of discarding it.
- Wrong face: swap only face and hair to match the hero reference.
- Video can take a few tries even when the keyframe is perfect; keep the same scaffold.
- Drift guards: video handoff every scene, a multi-angle prop sheet, invariant text in every prompt, and do-not-use scoping on style refs.
- The extra minutes spent structuring the prompt are what lift the result from passable to strong.

## 10. Numbers

- 8 scenes, 8 styles, ≤15 s each, one generation each.
- Soul Cinema: batches of 4.
- 2.35:1 at 24 fps (16:9 allowed for manga); 3 inputs per scene (prompt, keyframe, previous video).
- Precise small numbers make gags work: a fixed number of missed attempts, a projectile stopping 1 cm from a face, an exact clock time.
- Every transition is a white flash + smash cut.

## Key takeaways

1. A four-step loop per scene: Claude prompt → Seedance → keyframes and sheets → previous video handed forward.
2. Pass the actual video forward; text alone drifts.
3. Lock recurring objects with multi-angle prop sheets in the scene's style.
4. Tiny keyframe prompts, large timed scene prompts ending in a style block.
5. Fix images by surgical edit with a preserve list, not by rerolling.
6. Scope every reference; never let a style reference's person replace the hero.
7. End every scene on a white flash and extend from it.
8. A style is a grammar: name its devices.
9. One specific style-native gag per world; side characters react in their own way.
10. Trust the model at the edges once a prop and prior prompt anchor it.
