# Thumbnail Generation (`/thumbnail-generation` v1.3) — digest

Source: /thumbnail-generation (read 2026-12-13) + references `thumbnail-frameworks`,
`text-overlay-bake`. Load live: `get_preset_instructions {"preset":"/thumbnail-generation"}`; refs as
`{"preset":"/thumbnail-generation/references/<name>"}`.

## What it is
Owns ALL YouTube / Instagram thumbnails, video covers/previews, big bold viral packaging — load it
before any direct `generate_image`. Pipeline: **concept framework → casting → scene → 4K render →
surgical tweaks → text**. Also consumed by `/faceless-video` (Phase-8b handoff, see below).

## Models (locked)
| Task | Model | Settings |
|---|---|---|
| Main render | **`nano_banana_pro`** (NOT `nano_banana_2`) | `resolution:"4k"` ALWAYS (default is 1k — pass it); one `generate_image` per variant, never `count` |
| 3D logo from flat 2D logo | **`gpt_image_2_6`** | `quality:"high"`, `resolution:"4k"`, `aspect_ratio:"1:1"`, medias = 2D logo id; runs in background, main render waits (poll `job_status`) and uses its finished job id as logo media |
| Surgical tweaks (emotion/bg/colours) | **`seedream_5_5`** | `resolution:"2k"`, i2i `medias:[{value:"<picked job_id>", role:"image"}]`; on submit error or absent -> retry ONCE on `seedream_v4_5` with `quality:"high"` |
Call shape: everything inside ONE `params` object:
```
generate_image({ params: {
  model: "nano_banana_pro", prompt: "<variant prompt>", aspect_ratio: "<ratio>",
  resolution: "4k", medias: [ {value: "<face-id-1>", role: "image"},
                              {value: "<logo-id-or-3d-job-id>", role: "image"} ] } })
```
Medias: faces first in CHARACTER order, then logo; omit `medias` when no assets. Up to 14 refs;
with 2+ medias first prompt line = manifest `IMAGE REFERENCES: image 1 = CHARACTER 1 face
reference; image 2 = brand logo.` Ratios (4K): 16:9 YouTube (default), 4:3, 9:16 (Shorts
3072×5504), 4:5 (IG 3712×4608 — Nano Banana only; Seedream has no 4:5 -> tweak at 3:4 and disclose;
Seedream 5.5 supports 3:4 and 21:9).

## Flow and stops
1. Collect inputs: scene text, face/character refs (0–3), reference thumbnail (style EXAMPLE only,
   never a face source, NEVER in `medias`, analysed by your own eye), logo, headline + whether to
   bake, ratio, emotions, variant count. English prompts; baked TEXT verbatim in user language.
   Precedence: explicit user ask > reference field > default. Load frameworks; brainstorm ≥5
   concepts across frameworks; every concept opens an **information gap**.
   - **Text-in-generation gate**: default CLEAN render, no baked text. Bake only on explicit user
     text request ("add text", given headline, or a text framework requested BY NAME). Auto-picked
     text frameworks render text-free.
   - **Character gate (MANDATORY, first)**: supplied face photo/character -> always upload,
     attach, Identity Lock. Person in concept but no face -> **STOP and ASK ONCE**: "Do you want
     yourself (or a specific person) in the thumbnail? Send a face photo and I'll lock the identity —
     or should it be a generated person, or people-free?" (once per batch). Generated person only on
     explicit choice; people-free -> Landscape / Product / Graphical / Map-Aerial.
   - **Variant-count gate**: if not given, ask once single vs set (offer ~4: same concept, different
     emotion/take). Variants = emotions × takes, hard cap 16.
2. Reference thumbnail supplied -> ask exactly once **Match this reference** (default) vs **Unique
   take** (`ask_user_question` if available). Then extract STRICT JSON: `brief, subject (generic,
   never identity), elements, location, composition, background, split (bool), split_count,
   person_count (0-3), emotion (11 presets or 'other'), emotion_detail`. Mapping: brief→block 2,
   subject→4, elements→5, location→7, composition→8, background→9, split→split branch,
   emotion→Expression. Real person in a Match reference still requires their supplied face photo.
3. Uploads: `media_upload_widget({type:"image", multiple:true, ...})` as the only tool that turn,
   or `media_upload` -> PUT -> `media_confirm` after HTTP 200. Never `media_upload_and_confirm`.
4. 3D logo (if wanted) -> submit now (see model table).
5. Assemble one prompt per variant from blocks 1–11. 6. Submit all variants in parallel.
7. **Post-render check** per image: identity matches refs; no stray text/watermark (or exact baked
   text char-for-char); Expression + hero read at ~120 px wide. Failure -> re-render SAME prompt,
   max 2 retries; then report honestly.
8. Tweaks only on user request (Seedream, chained). 9. Export: no text -> clean renders; headline
   supplied and not baked -> deterministic overlay PNG (below).
**Pre-submit checklist**: right model; block 1 first and GRADE last; person -> lighting rig +
Identity Lock; reference NOT in medias; one variant per call, no `count`; no baking ->
prompt contains `No text, no readable UI labels, no watermark.`

**Defaults**: ratio `16:9`; takes 1; emotion `shock` if person. BACKGROUND: `bold, vivid saturated
color-field gradient with punchy high-contrast tones matching the subject's palette, soft vignette,
edge falloff`. COMPOSITION: `the subject rendered LARGE and dominant — chest-up / medium-close,
filling ~40–60% of the frame, pushed to the foreground on a power third, camera at eye level, strong
separation from the background so the subject pops, shallow depth with a foreground accent element`.
KEY ELEMENTS: most concrete depictable noun of the topic, oversized, flying toward camera (omit if
it duplicates SUBJECT). LOCATION: omit.

## Prompt craft rules — House prompt structure (in THIS order; exact sentences)
1. **Frame contract** — `Bold, punchy YouTube-thumbnail composite — poster-grade, photoreal and
   high-impact, NOT a muted cinematic movie still, <ratio note>, single unified frame — no
   split-screen, no diagonal divide, everything blends smoothly and organically across the same
   continuous shot.` (`<ratio note>` = "`<ratio>` aspect ratio"; 9:16 add `subject framing adapted to
   the tall canvas, faces in the upper two-thirds` — no people: `the hero subject in the upper
   two-thirds`.) Framework 8 Graphical replaces it with a diagram brief and drops photoreal + rig.
2. **Scene brief** — `SCENE BRIEF (must be depicted exactly): <text>.`
3. **Text contract** — default `No text, no readable UI labels, no watermark.` Explicit text:
   `TEXT: bold thumbnail headline text baked into the image, reading exactly "<TEXT>" — massive,
   ultra-legible sans-serif with a clean outline/glow treatment, placed where it never covers the
   subject's face. No other text, no watermark.` Explicit text-framework UI: `BAKED UI: a <generic
   chat bubble / DM row / star-review card / breaking-news lower-third / DAY N badge / map callout
   label> reading exactly "<short text>", clean generic platform styling — NO real brand name, app
   name or network logo. Keep the text short and truthful to the video.`
4. **SUBJECT(s)** — up to 3; render LARGE (~40–60% of frame, chest-up/medium-close, foreground,
   never small in lower third). End with `All faces crisply sharp as the anchors of the shot.`
   Identity Lock per photo person: `CHARACTER N: the person from attached face reference #K —
   IDENTITY LOCK: reproduce this exact person with a photographic identity match — same bone
   structure, eye shape, nose, lips, jawline, skin tone, hairline and hair texture as the reference
   photo. Do NOT beautify, do NOT average with other faces, do NOT restyle the face; it must be
   recognizably the same person at a glance. Expression: <emotion phrase>.` Text-described
   people/creatures described here (not block 5) and also end with `Expression: <phrase>`.
5. **KEY ELEMENTS** — signature props/effects.
6. **LOGO** — 2D: `the attached logo placed into the composition EXACTLY as provided — keep its
   shapes, colors and proportions untouched, clean 2D placement at a strong focal position, subtle
   drop shadow for separation, never covering the subject's face.` 3D: `the attached 3D logo render
   integrated into the scene as a physical volumetric object — glossy dimensional material, catching
   the scene's key light and rim light, casting a soft contact shadow, composited at a strong focal
   position without covering the subject's face.`
7. **LOCATION** — place, time of day, weather, atmosphere.
8. **COMPOSITION** — subject large on a power third, separation, scale hierarchy, angle, depth.
9. **BACKGROUND TREATMENT (blended, not divided)**.
10. **LIGHTING (mandatory on people)** — `signature YouTube thumbnail lighting rig on the subject — a
   strong KEY LIGHT sculpting the face with crisp highlights and controlled falloff, a soft dreamy
   DREAM LIGHT fill lifting the shadows with a subtle cinematic glow, and a defined BACK LIGHT + HAIR
   LIGHT tracing a clean bright rim along the hair, shoulders and silhouette, separating the subject
   sharply from the background.` Coloured rim ONLY when the user names a colour: replace last clause
   with `a defined <color> BACK LIGHT + HAIR LIGHT tracing a vivid colored rim ... with a subtle
   matching glow.` Palette: Ice Blue `#4DA6FF` "electric ice-blue", Neon Magenta `#FF3DBE` "hot neon
   magenta", Toxic Lime `#C8FF2E` "toxic neon lime", Amber Gold `#FFB63D` "warm amber-gold", Pure
   White. Key/fill never change colour.
11. **GRADE** (last) — `vivid high-impact color grade, punchy high contrast, bright clean exposure,
   rich saturated colors that pop off the screen, deep blacks and bright highlights, crisp and
   glossy, poster-punchy, cohesive as one image. <ratio>.` Restrained grade only on explicit
   calm/premium/muted/aesthetic request.

**Emotions (11; Expression = parenthetical)**: shock (mouth open gasp, wide eyes), hype (ecstatic
grin, blazing eyes), fear (terrified stare, frozen breath), confusion (one brow raised, puzzled),
determination (locked jaw, laser focus), smug (knowing smirk), charisma (calm magnetic gaze, relaxed
brows, faintest composed half-smile — charismatic leading-man poise, confident but never
aggressive), disgust (recoiling grimace), awe (jaw dropped, glittering wonder), rage (bared teeth
fury), laugh (head back). Count without names -> first N of: shock → hype → rage → awe → laugh →
fear → smug → charisma → confusion → determination → disgust. Custom phrase used verbatim; reference
`emotion_detail` appended only on variants using the reference's own emotion.

**Takes**: 1 = designed framing; 2 `ALTERNATE TAKE: reframe as a low-angle hero shot — camera below
eye level looking up, the subject towering with extra dominance, background perspective stretching
upward, same scene and lighting.` 3 `ALTERNATE TAKE: extreme close-up punch-in — the face and
expression dominate more than half the frame, background compressed into soft bokeh context, same
scene and lighting.` 4 `ALTERNATE TAKE: wider dynamic shot with a subtle dutch tilt — more of the
environment visible, subject anchored off-center on a power third, stronger motion energy sweeping
the frame, same scene and lighting.`

**Split frames** — only on layout asks ("split", "before/after", "versus screen", "side by side") or
reference `split=true`; "X vs Y" as a scene stays unified. Replace block 1: `SPLIT-FRAME thumbnail,
<ratio note>: the frame divided into N <halves|vertical panels> by clean bold seams, each panel its
own complete mini-scene, unified premium grade across all panels.` + one mode sentence (plain: `Each
panel shows one facet of the story: <…>.`; before/after: `LEFT panel: the BEFORE state — <desc>.
RIGHT panel: the AFTER state — <desc>. Maximum visual contrast between the two states of the same
transformation.`; versus: `Each panel presents one contender lit and framed like a fighter poster:
<…>. Equal visual weight, confrontation energy across the seam.`; custom) + ALWAYS `No labels, no
captions, no words, no numbers on or between the panels — the comparison reads purely visually. All
panels graded as one premium image.`

**Surgical tweaks (Seedream, verbatim)**: Emotion swap `Change ONLY the person's facial expression
... to: <phrase>. Keep identity, face structure, hair, pose, body, clothing, logo, background,
lighting and composition EXACTLY unchanged, pixel-faithful — pure expression swap. Keep the YouTube
thumbnail lighting rig intact.` Background swap `Replace ONLY the background with: <desc>. Keep
subject, face, identity, pose, clothing, logo and all foreground elements EXACTLY unchanged. Rebuild
the lighting wrap around the subject so the new background's light direction, color and rim light
read naturally — keep the YouTube rig.` Background recolor `Shift ONLY the background color palette
to dominant <color> tones. Keep the background's structure, content and depth exactly — only
recolor. Rebuild the subtle ambient color wrap on the subject's edges but keep key light and fill on
the face unchanged.` Rim recolor `Change ONLY the back light / hair light (rim light) color on the
subject to <phrase> — the bright edge tracing hair, shoulders, silhouette. Do NOT change key light or
fill; do NOT change background, pose, identity, clothing, logo, composition.` Each output feeds next.

**3D logo prompt**: `Transform the attached 2D logo into a premium 3D logo render: extrude the exact
logo shapes into glossy dimensional volumes, keep every letterform, proportion and brand color
EXACT, high-end CGI product-render finish with soft studio reflections, subtle bevels, crisp edges,
floating on a clean dark neutral studio background with a soft contact shadow. Centered, generous
margins, no extra text, no watermark.`

## 16 frameworks (concept layer)
1 Before/After (split before/after) · 2 Social UI (generic bubble/DM/review via BAKED UI, no real
platform) · 3 Three-Step Progression (3 panels) · 4 Compelling Screenshot (NOT a generation — real
video frame) · 5 Posed Portrait (default: large subject + Identity Lock + rig + emotion, minimal bg)
· 6 Posed Action Shot · 7 Highlighting a Specific Day (`DAY N` badge, last ~20% of arc) · 8
Graphical Representation (non-photoreal diagram) · 9 Landscape (environment hero, one small subject)
· 10 Map/Aerial · 11 Product (product is the answer) · 12 Adding Text · 13 Repetition of Objects · 14
Size Difference · 15 News Clip (generic lower-third, no real network) · 16 Amplified Reality
(exaggerate ONE real element, plausible). Combine 2+ when it deepens the gap. **Truthfulness law**:
may exaggerate but must honestly represent the video. Rules: one focal subject, strong info gap,
contrast/readability at ~120 px, emotion/intrigue on faces, no clutter, reads in <1 s.

## Text overlay (default for headlines; zero generation credits)
Styles: **Beast** (default; Anton white + heavy black stroke + drop shadow), **Fire**
(yellow→orange→red gradient `#FFE24B/#FF9A1F/#FF2E2E`, dark stroke, warm glow), **Neon Lime**
(`#D4FF3F` + glow), **Clean Glass** (Inter 800 on frosted pill), **Marker** (black Anton on lime
line-boxes). Rules: ALL CAPS, 2–4 words (2–6 allowed in workflow), never on the face (free quarter:
top/bottom/left/right/center), cap height 12–18% of frame height, stroke 8–14% drawn UNDER fill
(`paint-order: stroke fill` / `strokeText` before `fillText`), tight tracking, line-height 0.9, wait
for font load. Font menu: Bebas Neue, Oswald, Archivo Black, Montserrat 900, Poppins 800, Roboto
Condensed, Inter 800, Barlow Condensed, Playfair Display, Cormorant Garamond, DM Serif Display,
Fraunces, Sacramento (accent only; serifs/script use 3–6% stroke).
Bake procedure: `media_upload({filename:"thumbnail.png",content_type:"image/png"})` first; ONE
`sandbox_exec`: curl picked render -> base64-decoded headline file -> `node
"$HF_WORKFLOWS/thumbnail-generation/scripts/bake_text_overlay.mjs" --image work/thumbnail_clean.png
--text-file work/headline.txt --style beast --position bottom --case "$TEXT_CASE" --out
work/thumbnail.png` (`TEXT_CASE=upper`; `preserve` only for faceless recovery) -> PUT, require HTTP
200 -> `media_confirm({type:"image",...})`. Never interpolate user text into shell (base64 it).

## Faceless Phase-8b handoff exception
When `/faceless-video` supplies locked style key, 3–6 word hook, render medium, `bake during
generation:provider-first`, people choice and variant count `one`: no re-intake; render exactly one
16:9 with the hook in the block-3 TEXT contract; validate char-for-char; on mismatch render one
clean no-text version and bake the hook via overlay with `TEXT_CASE=preserve`. Non-photoreal medium:
block 1 becomes `reproduce the exact medium of the style key` (name medium/materials/palette/
rendering verbatim, end `NOT photoreal, no real photography`), drop block 10 rig and block 11 grade,
translate characters into the medium keeping their design.

## Safety / rights
Never invent or substitute a person when one was supplied; never generate a person as a silent
default; reference thumbnails never sent to the model; BAKED UI brand-generic (no real platform /
network logos); truthful to the video.

## Prices
Not stated.
