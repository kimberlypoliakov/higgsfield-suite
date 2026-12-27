# Short Drama (`/short-drama`) — digest

Source: `/short-drama` (v2, "Run id" header) + references `clips`, `pictures`, `styles` (read 2026-12-13). Other refs: `script`, `auto-edit`. Previous version available as `/short-drama-classic` (Seedance clips, drafts) — only if the user asks for "the old way"; never offered.

## What it is
One short-drama episode (vertical/horizontal/square) made in the chat from a script or idea: look picked from a gallery -> staged plan -> face, outfit, sheet per character + location + prop pictures -> multi-shot **talking clips with native audio** -> one levelled film -> optional edited film (tighter cut, name cards, subtitles, music score). Every step gated by sandbox `check.py` printing `OK`.

## Key limits
- Per run/episode: ≤8 character pictures, ≤4 locations, ≤4 props; clip 4–44 s; film ≤180 s; at most one clip per started 15 s of film. Every speaking/acting person is a character (over 8 -> mark `lead`, others `picture: "words"`).
- Longer scripts: one episode (or part of ≤3 min) at a time, sequentially in the chat; later episodes keep the same `style_id`, `aspect_ratio`, people.
- Defaults: `9:16`, look `realism_cinematic`, script's language for spoken lines.
- Formats: clips & film use plan aspect; location/prop/sheet pictures 16:9; faces & flat-lays 3:4.

## Models (locked)
- **Clips: `happy_wan_prime`**, `mode: "generate"`, `resolution` = chosen quality (480p / 720p / 1080p, made directly — no drafts/finals), `generate_audio: true`, plan `aspect_ratio`, `duration` whole seconds 4–44. Up to 50 image references (`image_references` role), video role `video_references` for extensions. Character reference is always the sheet, never a face alone.
- Approx price: clip **1.5 / 3 / 6.5 credits per second at 480p / 720p / 1080p** (same for extensions). Episode of ~2 min: ~200 (480p), ~400 (720p), ~800 (1080p) credits; pictures ~30 credits; music score ~8 credits per 2 min.
- Face: `soul_2`, 3:4, quality 2k, no refs. Outfit flat-lay: `soul_2`, 3:4, 2k. Sheet: `seedream_5_5`, 16:9, resolution 2k, refs face job then outfit job. Location: `seedream_5_5` 16:9 2k, no refs (prompt in Chinese). Prop: `seedream_5_5` 16:9 2k. Reverse view / state variant: seedream_5_5 edit of the chosen location. Drawn/3D looks: sheet straight from text on seedream_5_5 (no face/flat-lay).
- Before first paid call, `models_explore get` each model; if `happy_wan_prime` can't be read or lacks mode `generate`/video role, say the film can't be made and stop.

## Flow and stops
0. Onboarding: welcome + up to 4 questions (What do you have: script / idea / nothing; Quality 480p (rec) / 720p / 1080p; Mode step-by-step (rec) / full auto; Edit: tighter cut+name cards+subtitles (free, rec) / + music score / subtitles only / none). Script saved verbatim via `check.py script-save`. Second screen after reading the script: look gallery (`get_presets {"source":"short_drama","preset_id":...}`) then format (9:16 rec / 16:9 / 1:1), ages of unclear people, episodes count. Vision test once (`check.py vision-test`).
1. **Plan (stop 1)**: load `script` ref; stage every scene; `check.py plan` until OK; quote one of each kind; plan screen with length, clips, people, scenes, "Changed from your script", Cost; ask "Make it?".
2. **Pictures (stop 2)**: faces/outfits/locations/props in one `generate_image_batch` (≤12), then sheets; `jobs_wait` ≤12 jobs; safety look via `check.py stage`; show all with `show_generation_by_ids`; ask to make clips.
3. **Clips**: write clips, `check.py lines` (paste reference + Continuity lines), `check.py clips` until OK; send via `generate_video_batch`; extensions only after parent completes.
4. **Film**: `assemble.py` (scales to first clip's frame at 24 fps, levels loudness, hard cuts, peak limiting; no music/transitions/titles/subs); upload; `show_result` action `short_drama`; `register_result` kind `short_drama` with `run_id`.
5. Changes (stop 3): remakes only on user's request (`check.py redo`), always re-quoted.
6. Edited film (auto-edit ref): tighter cut, name cards, subtitles, music.

Money: plan yes pays pictures; pictures yes pays clips. Every request `count: 1`. Never resend a request of unknown outcome (check `show_generations`). Every call carries `run_id` in params. Paid files emitted by check.py and sent by reference (`{"requests":{"ref":"sandbox:/...#/requests"}}`).

## Safety ("Who can be in it")
- Protected = no stated age and not a presented adult, stated age <18, creature/undefined kind. Ages only from the script or user's own words, never assigned. Presented-adult roles from a closed list (doctor, nurse, lawyer, CEO, police, parent of a named child, Mr./Mrs./Dr. …).
- Protected people: basic-level prompts, fully dressed, no romance/kiss/embrace/proposal etc.; in romance scenes shots state distances. Three safety questions on every take showing them (underwear/revealing; kissing/intimate; sexualised framing). Any yes/not sure -> take not used.
- No nudity/sexual content for anyone; no real people/celebrities; no brands user doesn't own; names that are famous titles trip `ip_detected` -> use descriptive names.

## Clip directing rules (clips reference — highly reusable)
**Episode map**: hook right after the first establishing shot, open inside the most charged action/line (never a calm arrival); each scene's `decisive_line`; cliff at the end on the open question. Punches only on the script's jolts: ≤1 speed ramp per started 45 s, ≤1 dutch angle per started 90 s, ≤1 punch per started 15 s.

**Grouping**: one place per clip, 4–44 s whole seconds (aim 20–44). Change of place = cut between clips. Split long scenes only after a completed line on the listener's reaction; next clip opens on the other character, same people/sides/postures, first shot differs by subject and ≥2 size steps. Establishing shot 1–2 s no line at a location's first appearance; enclosed places never empty (someone enters within 1–1.5 s). Last line ends 2 s before clip end. Scene-ending clip: ~1 s action/reaction + ~1 s on last speaker's face. Cliff: +3–4 s after last line, reveal once, slow push-in 2.5–4 s on the deciding face, one quiet second, cut before an answer. Fight: 2–3 s per exchange, 6–12 s total. Big effect 3–6 s in 2–4 shots.

**Shot design**: most shots 1–2.5 s; 0.8–1.2 s only at peaks; none <0.25 s; up to ~4 s only for one continuous move / one sentence + listener beat / kiss or embrace. ≤15 shots in a 15 s clip, +1 per extra second. Longest shot on the turn. One readable event and ≤2 actions per shot; ≤1 key action per 1.5 s. Speaker's mouth free while speaking. Walk ≤4 s = one riding shot; longer = 2–4 "Jump cut:" shots of 1.0–1.2 s.
- Size ladder: full, medium_wide, medium, medium_close, close, extreme_close. A face carrying a line/reaction is close enough to read, name the bottom frame edge ("cut at the collarbones"). ≤5 s without a close/extreme_close. Nothing with a person wider than medium except the establishing shot and one wide (1–2 s, no line) per scene. Inserts ~1 s, rarely >1 per clip. Consecutive shots of one person change angle and ≥2 size steps.
- Lines play on the speaker; cut to listener only on scripted reaction or once per scene on the decisive beat (0.5–1 s, mouth closed). Never stack silent faces.
- Positions by screen side and depth (near/middle/far), never character's own left/right; keep sides; state distances.
- **Eyelines never meet the camera**; looked-at person off-frame on the eye side or soft near shoulder; faces three-quarter/profile; say which side eyes pass the lens. ≤2 sharp faces per frame. Height follows power: slightly low on who presses, slightly high on who loses ground.
- Camera: **never zoom**. Allowed: travel ahead/behind a moving body, handheld in heated exchanges, slow push-in when a line lands, pull-out on a shock, tilt/crane with a rising/falling body. Static on a person is rare.
- Every shot line opens in motion, names what each body does ("listens" is not an action), names everyone else in frame by side/depth (or what's behind the subject — an unnamed frame gets invented people). Never name feelings, breaths, sighs, gasps, sobs, blushes, flinches, flawless skin, wet eyes, readable text.
- **9:16**: stage in depth/height, faces centred, faces in close (never medium_close), extreme_close = brows to lips; wide = tall slice of place; travelling body centred; never pan/track sideways/arc. **16:9**: side-by-side two-shots OK, medium_close OK, pans/tracks/arcs OK. **1:1**: balance around centre, negative space, short pans only.

**Timed speech**: Audio window = words/3 s (+≤0.5 s); heated up to 3.5 words/s (faster refused). Spare seconds get filled with invented/repeated words — plan tight; >6 s without a line needs a named wordless beat. Next line 0.1–0.3 s after; after reaction ~1 s; after action 1–2 s. Delivery = one short manner, constant ("clipped and cold"), never sharing a word with the line. Parentheticals never quoted. A 4+ word line quoted in one clip only. Shot lines never quote and never use say/ask/answer/call/cry out. Thoughts = inner voice, lips closed. Narrator: one fixed voice, `Narrator voice-over (a calm, gender-neutral adult narrator), 2.0-6.5s, heard over the picture, no one on screen says it: "…"`. No speed ramp under dialogue. **No on-screen text requests** except on a named prop with that text in its picture prompt.

**Voice consistency**: the model performs voices with no audio refs — only words keep them the same. Voice card (`characters[].voice`, e.g. "woman, 24, soft low alto, light Californian accent, quiet and even") written once per clip on the speaker's first Audio line, unchanged across clips; off-screen lines repeat sex+age each time.

**Prompt order** (English; ≤20,000 chars, aim ≤13,300; shot line ≤55 words, reference line ≤35, cast line ≤170; refer to pictures as "image reference N", never @tags):
1. Sound line: `STRICT RULE: Absolutely no music, only diegetic sounds.` (no line: `...; no one speaks.`; narration: `...and the narrator's voice-over.`)
2. Style line (look's fixed line) + scene light sentence (key source, where it falls, what stays dark; grade; air), identical across the scene's clips. Night scenes name no colour.
3. Look line (live action): `Framed on the rule of thirds, with a light anamorphic lens character: softly oval out-of-focus highlights in the background, and a fine 35mm film grain.`
4. Reference lines `Image reference N (kind Name): Name, face, hair, body and clothes 100% as in the reference.` + `Continuity:` line (from `check.py lines`). Never re-describe what a picture shows (a second description is drawn as a second version).
5. Cast line `In frame only: …` + geography, ending `Eyelines never at the camera.`
6. Opening state (stances, distances).
7. Speech budgets: `Mira speaks aloud 2 times between 1.6s and 10.3s and never again; silent before…` + who never speaks.
8. Intention sentences (≤30 words; drive from excitement, perseverance, inspiration, willpower, grit, zeal, tenacity, persistence, resilience).
9. Pace line (never ask for stillness/holds).
10. Shot lines `S1 0.0-2.5s · size, camera, height, movement · action`, timed sound events.
11. Audio: `All speech is in English. Only the words inside double quotation marks are ever spoken aloud; every voice direction and every other word of this text stays silent.` then `S2 (1.6-3.5s) Mira to Daniel, a woman's voice of about 30, a low clear alto, tight and quiet: "…"`, then `No speech in S1, S4, S6.`
12. Restrictions (fixed): no music of any kind (score, soundtrack, melody, drone, pad, sting, swell); no added SFX (whoosh, boom, impact hit, riser); only diegetic sound; no words but quoted lines in their windows. With background people add: `- Background people never copy the face or hair of any image reference; each referenced character appears once, as themselves.`
(Full 13 s worked example in the reference — kitchen scene, Mira/Daniel.)

**Risky patterns to scan**: late contact (hits/falls in <2 s shots or last 2 s — give 1.5 s+ own shot with before/contact/after), hidden holder, impossible eyeline, crowded short shot (<1.2 s shot holds no slow motion), state change with no beat, undescribed prop, reference conflict, frozen shot.

**Extensions (continuing a scene)**: default for the next clip of the same scene/place/time/look: `mode:"generate"` with the parent clip job first as video role, then its pictures. Result = new seconds only (shot times from 0.0). Chain max 2 clips (head + one link). Link prompt repeats sound line, style line with same light sentence, Continuity, voice words, opening state = parent's last frame; must not repeat the establishing shot, any parent line, parent's last subject/size. **Never use start/end frames.**

**QA of takes**: ffprobe duration within 0.5 s, aspect within 2%, requested resolution — else left out. User told to watch for wrong/repeated/extra words, missing beats, broken bodies, changed faces.

## Pictures craft (pictures reference)
- Positive wording only (image model draws every noun; ignores "no/not/without"). One prose paragraph. No names of people/places/brands.
- Cast read: origin (script > setting > name only if clearly one culture), one skin tone, concrete hair colour. Role (underdog, protector, pure_heart, oppressor, impostor, witness, ally, functional) sets face expression and clothes tone.
- Line-up check: people sharing a scene must differ at a glance (change haircut/texture/facial hair/brows; never origin/skin/age).
- Face prompt template: "front-view shot, face close up of a [ADJECTIVE] [AGE] [ORIGIN], with [FACE], [IDENTITY DETAILS, ]natural skin texture, and [HAIR]. [PRONOUN] has [LOOK], wearing a simple neckline outfit. Head-and-shoulders, whole head and hair visible, seamless bright white studio backdrop, soft even light on both sides of [her] face, neutral colour, true-to-life realism, gaze locked on the lens." Role-specific LOOK phrases (e.g. protector man: "a lean, chiseled male model face with deep-set almond eyes …"). Never write "portrait"/"photo".
- Outfit flat-lay: top-down continuity photograph of the outfit on light stone-grey linen, 3:4, garments top to bottom, palette, textures.
- Sheet: "the first attached reference image is the single source of truth for this woman's face … the second … for her clothes …" three-panel (front neck-down / full rear / head-and-shoulders), one visible face only. Fabrics matte; colours muted (never neon/bright/vivid); natural regular fit (never baggy/oversized); no wounds/props/glasses on the sheet.
- Role colour tones: pure_heart soft (ivory, powder blue, blush, sage); underdog faded (grey, slate blue, washed olive); protector deep (burgundy, navy, charcoal, forest, camel); oppressor bold (black vs oxblood/wine/emerald/old gold); impostor pristine (white, ivory, champagne, pearl); ally warm (terracotta, chambray, olive, mustard).
- Second outfit = a `look` (new flat-lay + new sheet with face, flat-lay, first sheet as refs).
- Locations: one wide empty establishing view, walkable midground, small rooms drawn ~2× wide & 1.5× deep (metres given), doors closed, one film look by light and set (romance high key; dark fantasy ~half in cold shadow; thriller hard light ~2/5 shadow; horror dim & cold). Prompt in Chinese 350–600 chars starting `电影剧照，`, ending `画面中没有任何人，没有人影。`. Reverse view via edit.
- Props: own picture only if story turns on it, seen close, or recurs; "a cinematic live-action photograph", neutral grey surface, three-quarter view, end "no people, no other objects, no brand logos".

## Looks (styles reference) — `style_id` catalog
Live action: `realism_cinematic` (Higgsfield Cinematic, default), `kdrama` (Coming of Age), `k_drama` (K-Drama glossy), `romcom`, `nineties` (35mm colour-negative 90s), `dark_academia` (desaturated steel-blue, amber practicals). 2D: `anime`, `painted_25d` (2.5D gouache), `classic_2d` (ink-and-paint, on twos), `painterly_2d` (brush-and-paper). 3D: `furry`, `classic_3d`, `painterly_3d`, `cgi` (Chinese/Korean 3D drama, xianxia), `noir_3d`.
Each look has fixed "picture words" and a fixed clip "style line" (e.g. realism_cinematic: `Realism cinematic, real skin with pores and small marks, natural eyes, people and set lit only by this place's named sources:`; classic_2d style line specifies animating on twos, arcs, eyes leading head turns, hair/cloth settling a beat late). Drawn looks never use photographic words (lens, pores, grain); live action never uses drawing words.
