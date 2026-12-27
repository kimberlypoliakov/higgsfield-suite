# Brand Asset Creation (`/brand-asset-creation` v1.1) — digest

Source: /brand-asset-creation (read 2026-12-13) + all 23 references: intake, brandkit-design-brain,
concept-boards, logo, logo-prompt-enhancer, palette, typography, mockups, social-templates,
posters-banners, packaging, signage, merchandise, brand-lock, asset-analysis, qa-and-iteration,
brandbook, presentation-deck, handoff, inline-widgets, logo-export-payloads, preview-payloads,
state-payloads. Load live: `get_preset_instructions {"preset":"/brand-asset-creation"}`; refs as
`{"preset":"/brand-asset-creation/references/<name>"}`.

## What it is
Graphic production (NOT brand strategy) of a consistent branded system: logos, palettes, type,
brand kits, brandbooks (PPTX+PDF), decks, social graphics, posters/banners, packaging, signage,
merch, mockups — incl. deterministic recolor/SVG-PNG export of an existing official logo even when
no generation is needed. Not for Marketing Studio brand-kit records, unbranded product photos,
generic images, websites. Never invent mission, values, positioning, naming, messaging, claims,
prices, statistics, flavours unless explicitly asked.

Request classes: `apply-existing` (new graphics from supplied assets), `extend-partial` (fill only
missing slots), `create-identity` (only when a new logo/identity is explicitly requested).

## Models (locked)
| Use | Model / settings |
|---|---|
| New SVG logo (sole generator) | **`recraft_v4_1`, `model_type:"vector"`**, exact hexes in `colors` (1–3; >3 only if user asked), selected background in `background_color`; 3 candidates via `generate_image_batch` `{index,params}` each `count:1` (never `count:3`); identical params across the 3. Call `models_explore(action:"get", model_id:"recraft_v4_1")` first. Never substitute GPT Image. |
| Mockups (primary) | **Seedream**: `models_explore(action:"get", model_id:"seedream_5_5")`; if absent, `models_explore(action:"search", query:"seedream", type:"image")` and use newest tier; highest resolution (e.g. `resolution:"2k"`); same model for the whole set. **Soul models forbidden.** |
| Mockup text/detail 2nd stage; social graphics | **GPT Image 2.6 (`gpt_image_2_6`)** — only when readable text appears (mockups) / always for flattened social graphics. |
| Palette/type/combined review boards | deterministic HTML via sandbox script `brandkit.py preview` + Playwright screenshot (never an image model) |
| Logo recolor / mono / export | `brandkit.py logo-export` only (no Recraft/GPT for colour-only change) |
| Brandbook | `brandkit.py brandbook-build` only (fixed 7-slide template, LibreOffice PDF) |
`medias` only accept confirmed PNG/JPG uploads or generation job IDs — never an SVG upload or
the SVG-producing Recraft job ID as a raster input (export a PNG first). Rasterize SVG refs.

## Sandbox / state (mechanics)
- All shell work via `sandbox_exec` (remote). Scripts preinstalled at
  `${HF_WORKFLOWS}/brand-asset-creation/scripts/` (`brandkit.py`, `build_brandbook.py`,
  `render_brandbook_pdf.py`); never read/write them. Commands:
  `brandkit.py state --action get_status | <write-action> --input brandkit/input.json`,
  `preview --input brandkit/reviews.json`, `logo-export --input brandkit/logo-export.json`,
  `brandbook-build --input brandkit/brandbook.json`.
- Inputs written with quoted heredoc (`cat > brandkit/input.json <<'JSON' … JSON`); never
  interpolate user text into shell args. `sandbox_exec.command` ≤128,000 chars.
- Sandbox is ephemeral: state durable copy = this conversation's latest confirmed state JSON URL.
  Each batch: `mktemp -d`, `mkdir -p .brandkit brandkit`, restore `.brandkit/state.json` via
  `curl -fL` from last confirmed snapshot (or `printf '%s\n' '{}'` for a new conversation; never
  adopt leftover state) -> action -> `curl -f -X PUT` snapshot to a pre-reserved `media_upload`
  URL, chained with `&&` -> `media_confirm` `type:"file"`. Never say "saved/approved" until
  mutation + upload + confirm succeed.
- **Reserve uploads before producing files** (`media_upload`), then restore -> render/export ->
  `curl -f` PUT in ONE `sandbox_exec`; confirm SVG/HTML/JSON/PDF/PPTX as `type:"file"`, PNG/JPG
  as `type:"image"`.
- State actions: `get_status`, `get_logo`, `get_palette`, `get_typography`, `get_essential_kit`
  (only when all three needed), `get_visual_axes`, `set_visual_axes`, `lock_authoritative_logo|
  palette|typography` (`source_summary` + slot), `approve_logo|palette|typography`
  (`approval_summary` + slot), `list_brandbook_elements`, `get_brandbook_element {key}`,
  `approve_brandbook_element` (`approval_summary`, `required_slots`, `brandbook_element{key,kind,
  name,asset{id,type,url}}`). Payload shapes: logo `{name, asset:{id,url}, geometry_fingerprint}`
  (asset always an object); palette `{colors:[{hex,name,role}] (2–12), gradients:[]}`; typography
  `{display:{family,source:"google:X",style,weight}, body:{…}, font_links:[…]}`; visual axes
  wrapped `{"visual_axes":{restrained_expressive,geometric_organic,familiar_experimental}}`.

## Flow and stops (approval gates)
1. Classify; persist first-message deliverables/constraints (never ask scope again).
2. `get_status`. 3. **Intake**: ask ONE compact message with only blocking gaps from: Name;
   offering/audience/positioning; identity route (New identity / I have existing brand assets);
   preferences with optional scales "Restrained ↔ Expressive, Geometric ↔ Organic, Familiar ↔
   Experimental. Example: 'Expressive 70, Organic 60, Familiar 40.'" Normalize 0/25/50/75/100
   (unspecified = 50) and `set_visual_axes`. Existing route: separate optional `kind:"files"` boxes
   (Official logos and marks / Official fonts / Palette and guidelines / Other official brand
   materials / Inspiration references), `min:0, max:10`; never mix inspiration into official.
4. **Asset analysis**: inventory with roles (official-logo, logo-variant, font-file, palette,
   brandbook, template, representative-visual, style-reference, content-only, unknown); evidence
   labels source-declared / measured / visually-observed / inferred; precedence user correction >
   editable source/font file > written brandbook > repeated value > measurement > observation >
   inference. Immediately `lock_authoritative_*` each official slot. Fonts from pixels are never
   certain ("visual match"). Homepage URL -> capture with Playwright in sandbox.
5. Minimum slots per output: logo-only -> logo; palette-only -> palette; type-only -> typography;
   symbol mockup / merch / copy-free packaging -> logo (+palette if colour decisions); text-bearing
   social/packaging/poster/signage -> logo+palette+typography; brandbook or deck -> all three.
   Never block on the full Essential Kit.
6. Build missing slots in order (new identity): **Palette review STOP** (2–3 options, HTML boards,
   inline PNG + editable HTML; message "Take your time. Reply with the palette you prefer and any
   colors you want changed." — no choice list) -> `approve_palette` on selection. Intake colour
   wishes are NOT a selection. -> **Logo review STOP**: one status line "I'm generating three logo
   options now.", 3 Recraft SVGs shown via `show_generation_by_ids` + "Download SVG" links ("Take
   your time reviewing the three marks. Reply with the direction you prefer and any shape or balance
   changes.") -> `approve_logo` (logo-only request is complete here). -> **Typography review STOP**
   (2–3 Google Fonts pairs rendered with real brand name next to the selected mark) ->
   `approve_typography`. Optional combined `stage:"essential"` board = presentation, not a gate.
   Explicit auto/no-question mode: still show each review, self-select strongest, persist via state
   (record auto authorization) and continue; never skip the palette step's `approve_palette`.
7. Continue original deliverables via their module; QA; save downstream items with
   `approve_brandbook_element` only after explicit user approval, with exact `required_slots`.
- Never infer approval from silence/tool success. Changing a slot invalidates its dependents only
  (typography or palette change also discards the approved logo -> re-run 3-candidate step).
- User-facing progress: at most one short status sentence per visible batch; never narrate Design
  Brain, Creative DNA, mechanisms, prompt enhancement, model discovery, state writes.

## Prompt craft rules
### Design Brain (internal, never shown)
Creative DNA: PRODUCT TRUTH, AUDIENCE DESIRE, POSITIONING / VALUES, NAME CUES, REFERENCE SIGNALS,
VISUAL AXES, CENTRAL MECHANISM, FORBIDDEN CLICHÉS. Every recommendation traces to a DNA field.
- `PROPOSE_PALETTES`: 2–3 options differing in strategic emphasis (not just hue): name, rationale,
  bg + text colours, 2–4 accents, optional meaningful gradient, usage, cliché avoided, 2–3 rough
  logo-mechanism seeds (palette-only: `logo_ideas: []`). 3–6 named hex colours with roles,
  contrast-safe text/bg.
- `PROPOSE_LOGO_MECHANISMS`: exactly three symbol-only mechanisms (mark_type, central_idea,
  visual_mechanism, distinctive_element, shape_logic, treatment, style_register,
  user_style_directive, composition, palette roles 1–3, forbidden elements). Normally three
  different types: one name/letter-derived, one product/meaning-derived, one concept/benefit
  abstract. Types: lettermark_monogram (ownable construction only), pictorial (literal, no
  cliché), abstract, mascot (character-led only), emblem (heritage/badge only).
- `PROPOSE_TYPOGRAPHY`: 2–3 unique display/body pairs matched to the mark's anatomy; no type scales.
- Anti-slop: reject leaves=organic, sparkles=premium, shields=trust, random gradients=modern,
  generic globe/orbit/network, arbitrary initials, gold+serif=luxury, fused metaphors, adjective-
  only concepts. **One expressive move** per direction (expressive mark -> restrained palette/type).
### Logo prompt enhancer (you apply it; no server tool)
One continuous prompt per candidate, order: **mark type → central subject/mechanism → shape logic
→ style register → palette behavior → composition → constraint tail**. One visual idea in one
clause; no brand name/wordmark/tagline (monogram initials only exception). Exact phrase "no text"
must be in the tail. Hex/RGB/Pantone NEVER in prose (go in `colors`/`background_color`); use role
language "locked primary tone", "locked accent", "locked background". Concrete distinctive element
(silhouette, negative-space device, motif treatment, or unexpected locked colour pairing). No
brand/designer names. For vector treatments never use lens, camera, lighting, depth of field,
photorealistic, cinematic, grain, paper texture, shadows, mockup, scene. 3D forbidden. Tails:
- flat_vector: "Flat vector design, clean lines, no shadows, no texture, no text. Clean editable
  vector paths, SVG-friendly, minimal anchor points."
- monoline: "Monoline vector design, uniform stroke weight, rounded line caps, no fills, no
  shadows, no texture, no text. Clean editable vector paths, SVG-friendly, minimal anchor points."
- vector_gradient: "Flat vector design with the specified locked vector gradient, no shadows, no
  texture, no text. Clean editable vector paths, SVG-friendly, minimal anchor points."
- hand_drawn_vector: "Intentional hand-drawn vector strokes, approved surface variation, clear
  scalable silhouette, no shadows, no text."
Enhancer failure: rewrite once; Recraft failure: retry once same prompt; then stop.
### Brand Lock block (copy verbatim into every image-model prompt)
```
[BRAND LOCK — DO NOT DEVIATE]
Brand spelling: <exact>
Authoritative logo: <reference index/id and preservation instruction>
Palette: <exact hex + role>
Typography: <exact font/style when rendered>
Layout: <grid/alignment/spacing>
Shape language: <radius/border/forms>
Graphic device: <motif/pattern rule>
Must preserve: <fixed invariants>
Never: <forbidden treatments>
```
Field states fixed / proposed / not_applicable / unknown. Label references by role ("Image 1:
official logo").
### Mockup (Seedream) prompt contract
Ask aspect ratio first unless given (1:1, 4:3, 3:4, 16:9, 9:16). New scene: logo variant = Image0;
existing photo: photo = Image0, logo = Image1.
```
[CREATE ONE FINISHED BRANDED MOCKUP]
<specific object/application, credible setting, camera, material, lighting, composition, and one brand-specific art-direction idea>
[AUTHORITATIVE LOGO]
<ImageN> is the exact approved <full-color/black/white> logo. Preserve its spelling, silhouette, geometry, proportions, internal negative space, and exact color. Do not redraw, simplify, crop, stretch, outline, or add effects.
[PLACEMENT LOCK]
Target surface: … Position: … Scale: logo occupies <proportion> of the target surface while keeping <clear-space margin>. Orientation: align to <panel edge/seam/baseline>; follow surface perspective without changing logo proportions. Color: use the supplied <variant> exactly. State why it contrasts correctly with the material/background.
[PHYSICAL APPLICATION]
Render the logo using <credible print/emboss/foil/engraving/ink behavior>. Respect folds, grain, perspective, occlusion, reflections, scale, and manufacturing limits.
No extra logos, pseudo-text, invented labels, warped marks, floating print, unrelated props, arbitrary gradients, plastic sheen, or generic luxury staging.
```
Variant routing: full-colour on smooth multicolour-capable surfaces; black on kraft/cardboard/pale
fabric/stamps; white on dark materials; emboss/deboss/foil/laser/one-colour always monochrome.
Text-bearing mockup: Seedream makes same-ratio scene with blank target surface -> GPT Image 2.6
(Image0 = that base, Image1 = logo/artwork) adds exact text/logo, preserving everything else.
Prefer deterministic compositing for flat front-facing surfaces. Logo corrupted -> retry once
stronger constraints, then composite. Anti-slop: no arbitrary gradients/neon, plastic sheen,
floating products, marble/pedestal luxury, fake microcopy, bloom.
### Social graphics (flattened PNG/JPG only, GPT Image 2.6)
Ask once: platform/ratio/count, exact text ("no text" valid), mode (plain branded poster /
mockup photography), supplied assets. Medias: logo variant, typography specimen (mandatory when
text), product/photo. Prompt states exact copy, font family per text role, logo placement/scale/
clear space/variant, text hierarchy/alignment/line breaks/contrast, palette roles, ratio. Never
compose with sandbox/Pillow. Retry once if letterforms visibly substituted, else report limitation.
### Posters/banners, packaging, signage, merch
Deterministic editable SVG/PPTX/HTML; image models only for replaceable photo/background; never bake
logo or exact copy into a generated image. Packaging: hide dieline guides with `display="none"`;
don't claim CMYK press-ready without supplier ICC profile. Merch one-colour via `logo-export`
`single_color`. Check logo contrast against its immediate background.

## Brandbook / deck / exports
- Brandbook: canonical template (script owns it), input `{brand_name, concept_summary,
  palette_summary, secondary_logo_url, mockups:[{url}], revision}`; run once with
  `sandbox_exec background:true`, poll ≤60 s within 15-min lease; fixed 7 slides (Cover, Branding
  concept, Primary logo, Logo system, Primary palette, Typography, Mockups — 2 per slide; removed if
  none). Final response = PPTX link + PDF link + one font-install warning only. Contract mismatch ->
  stop, no retry. Names `<brand>-brand-guidelines-v<revision>.pptx/.pdf`.
- Deck: editable PPTX (pptxgenjs / python-pptx in sandbox), render with LibreOffice for QA; key
  `presentation-deck`.
- logo-export payload `{name, logo_svg, delivery:"user"|"internal", replacements:[],
  include_monochrome:false}` (+`single_color` for one-colour; `primary_color` with monochrome).
  Geometry mismatch = hard stop; never grep/sed/manual SVG edits.
- Editable policy: decks .pptx; social .png/.jpg; posters/logos .svg; HTML on request. No native
  Figma/Canva/PSD/AI/EPS promises; custom fonts must be installed.

## Safety / rights
Preserve supplied official assets exactly; never redraw an uploaded logo; never copy a reference's
logo/layout/artwork; no live brand/designer names in logo prompts; don't redistribute font files or
assert licences; never invent claims/regulatory copy; exact user copy verbatim.

## Prices
Not stated in the workflow.
