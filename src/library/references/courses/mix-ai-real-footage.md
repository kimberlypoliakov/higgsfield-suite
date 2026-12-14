# Mixing AI with real footage on the timeline: technique notes

> הערה: הקורס צולם על Seedance 2.0. בסקיל הזה הכל מבוצע ב-Seedance 2.5 (עד 30 שניות, עד 4K).

Source course: `mix-ai-real-footage` (10 lessons), Higgsfield Academy. These are our own technique notes, written after studying the course. No prompts are copied from it. For the course itself, see higgsfield.ai/academy.

Subject: the other half of AI video, editing footage you already shot. The course does it directly on a Premiere Pro timeline through an AI plugin panel, so each edit stays inside the edit instead of a separate render pipeline. The quality bar is a real-or-AI guessing game: in a finished edit, nobody can tell which part of a frame was filmed and which was repainted.

## 1. Pipeline

1. **Install and connect the plugin**: download it from the provider, run setup, open it from Premiere's extensions menu, and sign in inside the panel. It can't generate without a signed-in account.
2. **Eight timeline edits**, roughly from easiest to most creative:
   1. Remove an object.
   2. Add a person or element.
   3. Change clothing.
   4. Swap the background.
   5. Build a transition.
   6. Generate new camera angles.
   7. Reframe for social.
   8. Upscale old footage.
3. **Each result drops back onto the timeline** in place of the original clip.

The plugin has four modes: edit-video (a prompt applied to the whole clip), draw-to-video (paint a mask, then prompt), video generation (bridge a start frame to an end frame), and the reframe and upscale buttons. Choosing the right mode for the job is the real skill.

## 2. Real-footage input

- The input is any clip already on the timeline, including flaws you only noticed after the shoot. Don't reshoot; erase.
- In edit-video mode, pick the clip and say what's wrong or what to add. There's no manual tracking.
- In draw-to-video mode, localise the change by painting a mask instead of describing where it is. Everything outside the mask stays untouched.
- The performance, framing and lighting of the plate stay locked. Only the named or masked element changes.
- Prompts are usually one sentence. References and masks carry the specifics.

## 3. The eight edits

- **Remove an object**: edit-video mode, a plain sentence naming the object, generate, then drop the result back. Same shot and performance, object gone.
- **Add a person**: the same mode, plus a character-sheet reference for the likeness (e.g. an older version of the presenter walking behind). With the reference attached, the prompt needs only a few words. The pass adds to the scene rather than replacing it.
- **Change clothing**: draw-to-video. Paint over the body, name the new outfit, and generate. The swap holds for the whole clip, and nothing outside the mask changes. Wardrobe is a localised edit, so masking beats describing.
- **Swap the background**: edit-video mode, not masking. Describe the new setting and name **the view and the time of day**. Environment and lighting change; subject, pose, gestures and framing carry over. A long-form background swap follows the same structure as the VFX course: source description with a preserve/change contract, spec line, the new world, a relight paragraph that blends the original key light with the new world's light, an identity lock, and diegetic SFX.
- **Build a transition**: instead of hiding an abrupt cut, generate it. Video-generation mode takes the outgoing shot's last frame and the incoming shot's first frame, plus a one-line description of the transition, and invents the motion between them.
- **New camera angles**: one request for a multishot with two extra angles (e.g. from the side and from lower down), both generated from a single take. You can always switch back to the filmed angle.
- **Reframe**: generate several aspect ratios in one run (e.g. 9:16, 4:3, 21:9), compare them side by side, and choose by eye. In the demo, the vertical version felt too narrow, so the editor kept widening until the cinematic wide read best. Reframing is a creative choice, not a mechanical crop.
- **Upscale**: select the clip and press the button. No prompt, reference or frame needed.

## 4. Assets

- **A character sheet** carries the look of any person you insert.
- **Transitions** use frames from your own edit: the last frame of the outgoing shot and the first frame of the incoming one.
- No image-model workflow is taught here; references are simply attached in the panel.

## 5. Settings

- **No model choice or manual parameters.** Choosing the mode replaces parameter tuning.
- **Reframe** targets several aspect ratios per run.
- **Upscale** has no parameters.

## 6. Prompting

1. **Timeline register**: short imperative sentences aimed at one change. Specificity lives in references and masks.
2. **Long-form register** for world swaps: the full Seedance-style structure with a source block, spec line, continuous-shot body, relight paragraph, identity lock and SFX.

## 7. Camera

- **Angle vocabulary**: from the side, from lower, a multishot with N angles.
- **Reframe vocabulary**: aspect ratios as nouns.
- **Treat the filmed camera as sacred by default.** Generated coverage (angles, transitions) is additive, and you can always cut back to the real take.

## 8. Iteration

- **A fast, non-destructive loop**: generate, drop the result on the timeline, judge it in context, and revert if needed.
- **Compare and choose**: request several candidates in one run and pick by eye.
- **Fix at the right layer**:
  - wrong object → remove it;
  - wrong likeness → attach a character sheet rather than writing more prose;
  - wrong area changed → paint a better mask;
  - abrupt cut → generate a bridge;
  - low quality → upscale rather than regenerate.

## 9. Numbers and rules

- 8 edits, all on the timeline; 4 modes, matched to the job.
- A few words are enough when a reference or mask carries the detail.
- 2 frames define a transition; 2 extra angles come from one take; 3 aspect ratios come from one reframe run.
- Always name view and time of day in a background swap.
- A masked wardrobe change holds for the whole clip.
- Upscale needs no input.

## Key takeaways

1. Editing existing footage can happen entirely inside your editor's timeline.
2. The quality bar: nobody can tell which part of the frame is real.
3. Choosing the mode is the craft: whole-clip prompt, mask, two-frame bridge, or one-click buttons.
4. Erase mistakes instead of reshooting.
5. Insert people with a character sheet and a short prompt.
6. Mask wardrobe changes rather than describing them.
7. Background swaps need a view and a time of day.
8. Generate transitions instead of hiding cuts.
9. One take can become multi-angle coverage, and you can always revert.
10. Finish with reframe (compare formats) and upscale.
