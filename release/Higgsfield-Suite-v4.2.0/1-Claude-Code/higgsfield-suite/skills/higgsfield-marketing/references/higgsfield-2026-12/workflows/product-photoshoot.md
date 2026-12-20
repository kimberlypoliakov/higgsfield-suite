# Product Photoshoot (`/product-photoshoot` v1.0) — digest

Source: /product-photoshoot (read 2026-12-13) + all 15 references: product-shot, lifestyle-scene,
closeup-product-with-person, pinterest-pin, hero-banner, social-carousel, ad-creative-pack,
virtual-model-tryout, conceptual-product, restyle, typography, photography-vocabulary,
photographer-references, negative-prompts, refinement-pass.
Load live: `get_preset_instructions {"preset":"/product-photoshoot"}`; refs as
`{"preset":"/product-photoshoot/references/<name>"}`.

## What it is
Finished, polished product stills; the product is the visual hero in every mode. Pick ONE mode,
load that mode's reference + the 5 shared refs (typography, photography-vocabulary,
photographer-references, negative-prompts, refinement-pass) — never all ten mode files.

| Mode | Intent | Default ratio |
|---|---|---|
| `product-shot` | studio packshot, catalog, Shopify | 1:1 |
| `lifestyle-scene` | product in a real environment / in use | 4:5 |
| `closeup-product-with-person` | tight product + hands / partial face (needs product image) | 4:5 |
| `pinterest-pin` | Pinterest-native vertical still | 2:3 (always) |
| `hero-banner` | wide web / email / campaign header | 16:9 (21:9 only if ultra-wide asked) |
| `social-carousel` | 3–10 connected slides | 4:5 IG, 1:1 LinkedIn |
| `ad-creative-pack` | coordinated static paid-social variants | per platform |
| `virtual-model-tryout` | product worn by generated adult model (needs product image) | 4:5 |
| `conceptual-product` | surreal / floating / splash / CGI-style | 1:1 (3:4 editorial) |
| `restyle` | change aesthetic, preserve subject (needs source image) | source ratio |

Routing: platform/format beats environment (pin > lifestyle, banner > lifestyle, carousel > scene,
closeup-with-person > generic lifestyle). `restyle` only when subject+composition stay unchanged.
NOT for: Amazon main images / listing infographics / A+ (compliance workflow), video ads,
YouTube/IG covers (`thumbnail-generation`), creator reviews/unboxings/try-on videos (UGC).

## Models (locked)
- **`nano_banana_pro` always** — no substitution. Before first submission call
  `models_explore({action:"get",model_id:"nano_banana_pro"})` once to verify image-reference + 2K
  support; if unsupported, stop and report (don't switch model or drop the product ref).
- Every request: `resolution:"2k"`, `count:1`, prompt ends with literal line `resolution: 2k`.
- Product images / refinement sources: `medias:[{value:<media_id or job id>, role:"image_references"}]`.
  Omit `medias` for a valid text-only product.
- Request shape:
```json
{"index":0,"params":{"model":"nano_banana_pro","prompt":"<assembled mode prompt>\n\nresolution: 2k",
 "aspect_ratio":"<mode ratio>","resolution":"2k","count":1,
 "medias":[{"value":"<confirmed media_id>","role":"image_references"}]}}
```

## Intake
- Parse the brief first: product description/image, mode, variant/slide count, visual direction,
  ratio, exact text, palette, hands-off intent.
- **Silent defaults** on `full auto` / `auto approve` / `no questions` / `just do it` / `go ahead`
  (+ product image or usable description): 3 variants; `clean-studio` for unspecified product shot;
  `1:1` unless use case implies otherwise; product-visible or stated colours else neutral. State the
  resolved recipe in one sentence (not a question) and proceed.
- Questions only for user-owned gaps; bundle ≤3 in one `ask_user_question` (else one chat question).
  Priority: product_description > preset > variant_count > aspect_ratio > iteration_triage.
  Every choice allows free text. Never ask about model, resolution, prompt structure, negatives,
  refinement, photographer names, lenses, Kelvin, f-stop, lighting terms, internal brand context.
- Media: local image via `media_upload_widget({type:"image",multiple:false,min_files:1,max_files:1})`,
  end turn, resume on confirmed `media_id`. HTTPS image via `media_import_url`. Reuse session job IDs.
  Text-only product allowed if category, form, packaging, material, colour, label treatment,
  distinctive features are described. Never invent claims, materials, pricing, brand colours,
  label copy, features. Don't search for a local `.memory` dir.

## Flow and stops
1. Intake (questions only if needed) -> route mode -> load refs.
2. **Carousel**: draft slide-by-slide outline FIRST and **confirm with user** before generating.
   **Ad pack**: draft 1-line per variant (`Variant N: [Hook] — [What's shown] — [Aspect ratio]`) and
   **confirm** before generating. Default pack (if unspecified): 1 lifestyle-aspiration 4:5;
   2 feature-zoom 4:5; 3 transformation 9:16; 4 social-proof 1:1; 5 curiosity-gap 9:16.
3. **One product identity across a set**: text-only product with several views -> generate index 0
   first, wait, (inspect if viewer), then reuse its job ID as `image_references` for all remaining
   first-pass variants. No separate reference image. Change only scene/lighting/camera. With a
   supplied image use that for all first passes. New unrelated product = separate set.
4. Batch: `generate_image_batch`, split submissions at 6 requests, waits at 8 jobs;
   `jobs_wait({jobs,timeout_seconds:15})`, respect `poll_after_seconds`, poll only active/retryable.
   Freeze completed indices; retry only failed/rejected index. Distinct prompts per variant (never
   `count:N`). Max 12 active `jobs_wait` calls per set, then stop polling and report pending; never
   resubmit slow jobs. Terminal technical failure: retry ≤1 per index; stop on safety/permission/
   quota/billing. Total ≤3 generation submissions per index (incl. failures + refinements).
5. Optional visual QA (only with real pixels; never claim gates passed without them; disclose
   "not visually inspected"). Refinement only for an observed defect or specific user correction,
   ≤2 per index, same index + ratio, latest completed job of THAT index as single `image_references`.
   Carousel/ad pack: audit set coherence first, refine only broken indices.
6. `show_generation_by_ids` exactly once with final job per index, in order (no first passes /
   superseded). `unlim_choice` response = no job created; ask its message, resubmit unchanged with
   user's `use_unlim`.
7. Delivery: final images + one sentence naming mode, preset, ratio, any correction. Hide model
   names, job IDs, internal craft refs, pipeline. Vague rejection -> one triage question; specific
   -> change only that defect.

## Prompt craft rules (near-verbatim)
- English prompts built from the mode's named-section template; exact user on-image strings kept in
  their original language.
- **Sanitize style refs**: photographer / publication / retailer / competitor / studio names are
  internal lookup keys only. Put only concrete lighting, palette, composition, surface, register
  language in prompts. Verify before every submission: no photographer name, publication title,
  retailer/competitor name, or internal preset/mode codename. User's own brand only when it is
  literal text on the preserved product.
- **Vocabulary (photography-vocabulary)**: always specify light direction (`45° camera-left`,
  `frontal flat`, `top-down beauty dish`, `three-quarter back rim`, `side raking`, `butterfly
  under-chin`, `Rembrandt 45° high`, `under-camera fill`) and quality (`large softbox diffusion`,
  `hard direct strobe`, `gobo-shaped`, `gridded spot`, `bounced fill`, `ambient skylight`,
  `dappled foliage shadow`, `motivated practical light`); always a Kelvin value (candle 2000–2800K,
  tungsten 3000–3400K, mixed warm 3500–4000K, mixed 4000–4500K, daylight 5000–5500K, overcast
  6000–6500K, blue hour 7000K+), e.g. "4500K mixed window-and-tungsten" not "warm light"; focal
  length (24/35/50/85/100 macro/135) and aperture (f/1.4 … f/16+) with DoF phrase
  (`shallow depth of field with creamy bokeh background` / `medium depth of field separating subject
  from environment` / `deep depth of field with everything from foreground to background sharp`);
  shadow behaviour (`soft falloff with gradient transition`, `contact shadow only at base, no shadow
  on backdrop`, `gentle wraparound from large diffused source`…); specific palette descriptors
  (`dominant warm earth — terracotta, ochre, dried sage`). Quality markers at end: `magazine-cover
  quality`, `tack-sharp commercial photography`, `hyper-detailed photorealistic rendering`,
  `no AI artifacts`. NEVER: "good lighting", "nice background", "beautiful product", "professional
  photo", "high quality", "realistic", "modern style".
- **Typography three-case rule**:
  1. User gave exact text -> include in prompt: `[TYPOGRAPHY] Integrated typography in the scene
     reads "New Drop" — set in {{font style}}, positioned {{naturally within the composition}},
     color {{contrasting with background for legibility}}.`
  2. User will overlay text later -> `[COMPOSITION FOR TEXT OVERLAY] Leave one area of the frame
     visually calm and tonally uniform — natural soft gradient, atmospheric blur, or smooth surface —
     so the user can overlay typography in post-production. This area must still feel like part of
     the scene (sky, blurred background, surface), NOT a hard-edged empty rectangle.` Never say
     "clean negative space" / "reserved white space" (triggers flat bands).
  3. Nothing said -> don't mention text or overlay zones at all.
- **Negative block** — one combined `[AVOID]`, no duplicates: Universal (always): "no AI artifacts,
  no warped or smeared text, no fake words baked into the image, no plastic look, no waxy surface,
  no cartoonish rendering, no extra fingers, no extra limbs, no melted geometry, no doubled subjects,
  no oversaturated HDR, no HDR halos, no oversharpened look, no flat fluorescent lighting, no harsh
  on-camera flash, no generic stock photography poses, no cliché compositions, no random unrelated
  brand logos, no watermarks, no signatures, no AI sheen on hair or skin, no doll-like rendering, no
  airbrush look, no flat solid color bands, no empty rectangular areas, no dull gradient zones that
  look out of place from the rest of the scene." + Anti-uncanny (humans): "no AI uncanny faces, no
  warped facial geometry, no asymmetric eyes, no extra teeth, no melted facial features, no warped
  fingers or hands, no plastic skin, no orange-tan skin, no over-smoothed retouching, no doll eyes,
  no misaligned facial features, no rubber-like skin texture, no warped jewelry or glasses, no stiff
  unnatural posture." + Anti-text-warp (labels): "no warped product label text, no garbled letters,
  no fake brand names, no melted typography, no doubled labels, no fictional logos." + Anti-stock-feel
  (ad/hero/lifestyle): "no stale stock photography aesthetic, no synthetic stock-photo look, no
  over-staged feeling, no unrealistically clean environments, no perfect symmetry where natural
  asymmetry should be, no clipart elements, no flat illustration mixed with photo, no obviously
  composited backgrounds." + Anti-aesthetic-mixing (restyle): "no aesthetic mixing — commit fully to
  the chosen preset, no half-applied style transformation, no source image style bleeding through
  unchanged." + Anti-flat-band (only Case 2): "the calm area must blend naturally into the scene as
  part of the actual environment (sky, blurred background, surface texture, atmospheric gradient),
  NOT a hard-edged solid-color rectangle, NOT an artificial flat band, NOT a cropped-looking empty
  zone disconnected from the rest of the image." + mode-specific negatives.

### Mode templates (section headers; fill `{{}}`)
**product-shot** presets: `clean-studio` (seamless white-to-light-grey gradient, soft frontal key,
minimal shadow), `dramatic-studio` (hard rim, deep shadows, single source, moody backdrop),
`minimal-design` (pastel/single-colour seamless, geometric, negative space), `etsy-handmade` (warm
natural light, linen/wood/stone), `luxury-editorial` (polished reflections, marble/velvet, jewel-tone),
`vibrant-color` (saturated solid bg, colour blocking), `floating-product` (suspended mid-air),
`ingredient-flatlay` (top-down, raw ingredients around). Template:
```
[SUBJECT] Hero shot of {{exact product description}}, {{material/finish}}, {{label/branding visible}}.
[COMPOSITION] {{Camera angle}}, {{framing}}, {{rule-of-thirds placement}}, {{negative space directive}}.
[LIGHTING] {{setup, direction, quality}}. {{Kelvin}}. {{Shadow behavior}}.
[LENS & CAMERA] Shot on {{focal length}} lens, aperture {{f-stop}}, {{DoF}}, sharp focus on {{area}}.
[MATERIALS & TEXTURE] {{Surface treatments}}, {{reflections}}, {{micro-details}}.
[COLOR PALETTE] Dominant tones: {{2-3 colors}}. {{Contrast directive}}.
[STYLE REFERENCE] {{craft descriptors}}. Commercial product photography, magazine editorial quality.
[BRAND INTEGRATION] {{brand colors}}, {{brand mood}}.
[QUALITY MARKERS] Tack-sharp, hyper-detailed, photorealistic, commercial-grade.
[AVOID] {{universal + anti-text-warp}}
resolution: 2k
```
Ratios: Shopify/catalog 1:1, IG post 4:5, web PDP 3:4/4:5, Pinterest 2:3, wide editorial 16:9.

**lifestyle-scene** presets: morning-kitchen, bathroom-vanity, bedroom-nightstand, desk-workspace,
cafe-table, outdoor-natural, living-room-cozy, gym-active, dinner-table-social, pour-shot,
flat-lay-curated, hand-held-closeup, gift-unboxing. Sections: [SCENE] (location + time of day),
[PRODUCT PLACEMENT], [HUMAN ELEMENT] (hands / partial person / group implied / "no people, traces of
presence"), [ENVIRONMENT DETAILS] (3-5 grounding objects), [LIGHTING], [LENS & CAMERA] (35mm wide /
50mm natural / 85mm intimate), [ATMOSPHERE], [COLOR PALETTE], [STYLE REFERENCE] "Editorial commercial
photography.", [QUALITY MARKERS] "Cinematic depth, hyper-realistic textures, natural skin and hand
details if humans present.", [AVOID] universal + anti-uncanny if humans + anti-stock-feel.
Rules: product is focal anchor even when small (light/colour/DoF); objects tell a story not clutter;
avoid perfect symmetry; specify finger positions.

**closeup-product-with-person** presets: serum-application, lipstick-on-lips, hand-holding-vertical,
pour-into-palm, eye-makeup-closeup, texture-on-skin, dropper-mid-air, hands-cradling-jar,
face-touch-product, mouth-bite-or-sip. [FRAMING] "Tight closeup composition. Product is the hero of
the frame, occupying {{40-60%}} of visible area." [PERSON CONTEXT] "Person is partial context, not
the focal subject." [INTERACTION] "Natural, unstaged, ritualistic feel." [LENS] 100mm macro / 85mm,
f/2.8–f/4. [SKIN & DETAIL] "Realistic skin texture with natural pores and micro-imperfections, no
smoothing, no plasticity. Hands and fingers anatomically correct." [PRODUCT FIDELITY DIRECTIVE]
"Product remains identical to reference — same color, material, design, branding. Person is
supporting context. Product is the visual anchor." Extra AVOID: "no full face dominating the frame,
no person taking focus from product, no plastic skin, no airbrush look, no warped fingers, no
over-staged feeling, no clinical sterile feel where warmth needed." Product 30–70% (target 40–60%);
face partial only (nose-to-chin, eye area, lips, cheek). Lighting per preset e.g. serum: soft beauty
dish key camera-front, slight under-fill, 5000K; dropper-mid-air: hard gridded key 5000K freezes
droplet, deep shadow bg; hands-cradling-jar: warm window 3500K; texture-on-skin: side raking 5000K.

**pinterest-pin** presets: lifestyle-aspirational, product-feature-vertical, recipe-cover,
editorial-flat-lay, before-after-stacked, mood-board-grid, quote-on-photo, tutorial-step-pin.
[FORMAT] "Vertical 2:3 Pinterest pin composition." [AESTHETIC] "Pinterest-native style: warm,
hand-crafted, lived-in." + cottagecore / clean girl / scandinavian / dark academia / coastal
grandmother / quiet luxury. Light warm 3200–4500K. Muted palettes (earthy neutral, coastal soft,
cottagecore, quiet luxury, scandinavian, autumn warm, dark academia, clean girl). Extra AVOID: "no
oversaturated colors, no neon, no Instagram-grid square framing, no horizontal-leaning compositions,
no dated stock photo aesthetics, no sterile feel." Strong entry point at top. Ratio 2:3 (long 1:2.1).

**hero-banner** presets: cinematic-product-hero, lifestyle-environmental, editorial-portrait,
abstract-brand-mood, studio-product-wide, seasonal-campaign, panoramic-landscape, split-composition.
[FORMAT] "Wide {{ratio}} cinematic banner composition." Focal anchor on a vertical third, not dead
centre; foreground depth element; keep critical subject in central safe zone for mobile crop; lens
24/35/50mm "anamorphic feel". Lighting by tier: premium = hard rim vs deep shadow; DTC = soft window
low contrast; bold = strong directional saturated; wellness = diffused overcast haze; fashion = golden
hour anamorphic flare. Ratios: web 16:9, wide 21:9, email 3:1/2:1, LinkedIn 4:1, X 3:1.

**social-carousel** presets: product-launch (Hook → reveal → benefit 1 → benefit 2 → social proof →
CTA), educational-tips, before-during-after, list-roundup, storytelling-narrative, comparison,
feature-deep-dive, process-walkthrough. Lock a `[VISUAL SYSTEM — applies to all slides]` block
(Palette, Surface/backdrop, Lighting, Camera height/angle, Composition rule, Style reference) copied
verbatim into every slide prompt, then `[SLIDE {{N}} of {{TOTAL}}: {{title}}] [CONTENT]
[COMPOSITION VARIATION] [QUALITY MARKERS] Magazine quality, hyper-detailed, photorealistic, slide
{{N}} of a connected carousel — must match visual system of slides 1-{{N-1}}.` Extra AVOID: "no
inconsistent palette across slides, no varying lighting between slides, no different surfaces
between slides, no broken visual continuity." One style-ref set for the whole carousel.

**ad-creative-pack** hook angles: problem-solution, transformation, social-proof, curiosity-gap,
lifestyle-aspiration, feature-zoom, comparison, urgency-scarcity, founder-story, bold-statement,
unboxing-reveal, behind-scenes. Platforms: IG Feed 4:5, IG Story 9:16, FB 1:1, TikTok 9:16,
Pinterest 2:3, PMax 1:1 / 16:9, LinkedIn 1:1. Visual system adds one HIGH-SATURATION accent.
Per variant: `[VARIANT {{N}}: {{Hook Angle}} — {{Aspect Ratio}}] [HOOK VISUAL] [COMPOSITION]
[LIGHTING] [CONTRAST & SATURATION] Higher saturation and contrast than organic content — must fight
the feed. Bold tonal range, deep shadows, bright highlights.` Quality: "Scroll-stopping,
magazine-quality, hyper-detailed, performance-ad ready." Loud but not cheap (no neon tint, no HDR
halos). Same product reference on every variant.

**virtual-model-tryout** presets: studio-clean, editorial-fashion, street-style, outdoor-natural,
home-lifestyle, closeup-detail, runway-style, flat-lay-on-body. No identity training / no Soul ID —
model described from scratch each time (same "type", not same person). Sections: [PRODUCT] [MODEL]
[POSE] [FRAMING] [ENVIRONMENT] [WARDROBE / STYLING] [LIGHTING] [LENS & CAMERA] (50/85/35mm,
f/2.8–5.6) [SKIN & DETAIL] [STYLE REFERENCE] [PRODUCT FIDELITY DIRECTIVE] "The product must remain
identical to the reference — same color, material, design details, proportions, branding placement.
The model wears it without altering it." Extra AVOID: "no clothing items that fight the featured
product, no oversexualized poses, no warped product geometry, no altered product color." Anatomy:
explicit finger position, feet/ground contact, eye direction + expression, spine/shoulders,
"natural human proportions, anatomically correct". studio-clean light: large softbox key 45°
camera-left, fill bounce camera-right, hair light, 5500K.

**conceptual-product** presets: levitating-suspended, splash-frozen-motion, abstract-cgi-render,
sculptural-arrangement, liquid-pour-suspension, broken-deconstructed, floating-elements,
surreal-environment, geometric-pedestal, chrome-liquid-metal. [CONCEPT] must state the composition
is surreal / impossible / CGI-rendered photorealism, not documentary. [PHYSICS DEFIANCE] section.
Commit fully (never half-surreal); product stays photorealistic and crisp; 1 main surreal element +
2–4 supporting; 5000–5500K. Extra AVOID includes "no half-committed surreal — fully surreal or fully
realistic, never in-between, no cluttered composition, no random floating objects without intent".
Weak fit for warm/rustic/budget brands -> suggest lifestyle-scene or product-shot.

**restyle**: two axes — aesthetic (clean-girl, cottagecore, Y2K, minimal, dark-academia,
quiet-luxury, scandinavian, coastal-grandmother, maximalist, brutalist, art-deco, retro-90s,
futurist, japandi, bohemian, mid-century-modern, gothic-romance, pastel-dream) and seasonal
(christmas, black-friday, cyber-monday, valentines-day, mothers-day, fathers-day, easter, halloween,
thanksgiving, back-to-school, pride, new-years, summer, spring, fall, winter, lunar-new-year,
4th-of-july), each with palette/texture tables. Template opens `[SOURCE] Restyle the referenced
image. PRESERVE: {{subject identity, composition, framing, focal anchor, product details}}.
[TRANSFORMATION] TRANSFORM into {{aesthetic}} {{+ seasonal}} aesthetic.` ... `[PRESERVATION
DIRECTIVE] The subject and composition must remain recognizable as the same image — only the
aesthetic and atmosphere change.` AVOID adds "no change to subject identity, no change to
composition, no change to product appearance." Keep source ratio.

### Refinement fix prompt
```
Refine the previous image. Keep composition, subject, framing, and overall scene IDENTICAL.
Only change: {{specific photographic instruction targeting the weakest area}}.
{{Mode-specific preservation directive}}.
```
Pick ONE weakest issue. Canned fixes, e.g. Lighting flat: "Add directional key light from
camera-left at 45°, 4500K, with stronger rim separation on the opposite side. Deepen contact shadow
at the base. Increase tonal range between highlight and shadow." Warped text: "Sharpen the product
label text to fully legible commercial-print quality. Letters must be crisp and intact, not warped
or merged." Flat colour band: "Replace the flat solid-color {{top / bottom / left / right}} area
with natural scene continuation — extend the actual environment (sky, blurred background, surface
texture, atmospheric gradient) into that area. The frame must read as one cohesive scene, no
artificial empty rectangles." (Also: plastic surface, anatomy off, composition imbalance, palette
drift, stock feel, AI sheen, aesthetic half-applied.) Budget: 1 first pass + ≤2 refinements = max 3.
Changing subject/composition = fresh generation, not refinement.

## Safety / rights
- Generated models are adults; no oversexualized poses. Never invent product claims/features/label
  copy/brand colours. Never expose photographer/publication/retailer/competitor names anywhere.
- No third-party logos/text other than the product's own branding.
- `use_unlim` only when the user explicitly asks (standard unlim block; locked model stays locked).

## Prices
Not stated in the workflow.
