# Building a brand's visuals with AI — technique notes

Source course: `brand-visuals-ai` (9 lessons), Higgsfield Academy. These are our own technique notes written after studying the course; no prompts are copied from it. For the course itself see higgsfield.ai/academy.

Subject: a complete fictional streetwear brand built from zero: logo and logo system, a five-product line, site and social stills, UGC and try-on videos, product motion ads, a TV spot, packaging and an unboxing video. No factory, photoshoot or crew.

## 1. Stack and order

One tool per job:
1. **Claude** writes every brief and prompt (short idea in, detailed structured prompt out).
2. **Soul Cinema** generates logo candidates and product mockups.
3. **Nano Banana Pro** does reference-driven edits: logo refinement, putting the logo on products, logo variations, social/site stills, face swaps.
4. **A checklist** (e.g. in Notion) so no asset class is missed.
5. **Marketing Studio** turns everything into finished ads through presets: UGC, Pro Virtual Try-On, UGC Try-On, Hyper Motion, Wildcard, TV Spot, Unboxing, plus preset avatars.

Order: identity → products → try-ons → product motion ads → social video → TV spot → stills → packaging and unboxing.

## 2. Images

- **Logo**: brief Claude with the name, one accent colour as a hex code, flat vector, minimal, memorable rather than clever. A stacked composition (icon over a lowercase wordmark), no gradients or shadows, embroidery-friendly. Generate a small batch cheaply and pick one.
- **Logo refinement**: don't regenerate. Have Claude write a micro-edit (reproduce the logo exactly, change only the wordmark weight or tilt) and run it in Nano Banana Pro with the original as reference.
- **Logo variations**: one prompt for a mini brand sheet: monogram, standalone icon and one more variation, each on white and on black.
- **Products** (Claude → Soul Cinema, then a Nano Banana Pro logo pass):
  - a basic jersey as a flat-lay ghost-mannequin on pure white; swap the placeholder mark for the real one, then a second pass to fix its size;
  - one "loud" statement jacket, with front and back side by side, nothing cropped;
  - sneakers as a four-view sheet (side, top, heel, outsole) with logo positions given in cm;
  - bridging trousers that repeat the palette;
  - an accessory in the accent colour.
- **Mockup prompt structure worth copying**: a headline line (flat lay / ghost mannequin / isolated on white / studio light), then labelled sections: fabric and texture, silhouette, base colour, panel construction, front graphic (font style, size in cm, nothing extra), back, colours, technical. Hex codes everywhere, exact counts ("one stripe, not three"), explicit negatives (no drawstrings, no text callouts).
- **Social stills**: 3:4 for Instagram; a Claude skill turns character + clothing sheets into a social-post prompt. Site product photos: a minimal studio prompt, with each garment uploaded as its own reference.
- **Ambassador face swaps**: a finished image + a character sheet, with a one-line instruction to replace the person and keep the outfit, pose and light.
- **Packaging**: a bag and box as one identity; one expressive, one ultra-minimal in the accent colour, with small serial-number style typography; generated with the logo attached.

## 3. Marketing Studio presets

- **Product intake**: point it at a product URL and it reads the details from the page, or upload images.
- **Avatars**: upload or pick named avatars and reuse them as brand ambassadors.
- **UGC**: product + avatar, no prompt; it can dress the avatar in the whole scraped collection with consistent logos.
- **Pro Virtual Try-On**: polished transformation ads; takes detailed prompts; a couple of minutes per generation.
- **UGC Try-On**: looser candid clips, e.g. a five-beat dress-up.
- **Hyper Motion**: high-end product ads from the product alone (part-by-part assembly ending on a clean pack shot), or from a custom brief (stress-testing a jacket against snow, fire, water); it can also animate a bare logo.
- **Wildcard**: shots that couldn't be filmed (levitation, hopping between worlds).
- **TV Spot**: a commercial look from a Claude-written brief.
- **Unboxing**: preset + product + avatar + packaging image, no prompt; the avatar opens and reviews the item.
- Aspects: 9:16 for social video, 3:4 for stills, 2.39:1 for editorial reels.
- Some outputs come with music already included.

## 4. Video prompt anatomy (Claude-written)

- **A hard camera lock at the top, in capitals**: fully static, only subjects move; or the same eye-level full-body angle for every clip; or a strict side-on tracking move in one take.
- **Numbered locations** with light and material detail.
- **A timeline in seconds** (each segment: shot size, action, a reminder that the camera doesn't move), or a multi-clip layout with a short duration per clip.
- **Negative locks against drift, repeated** (e.g. the model never carries a bag in any clip).
- **Named transition mechanics** (a liquid scan ripple that rebuilds the world and dresses the model in one wave; hard straight-edged vertical cuts between worlds).
- **Item-by-item wardrobe lists** with placement.
- **Grade tail**: deep blacks, contrast, the accent colour as the only saturated colour, consistent grain; stability tags (no ghosting, flicker or text overlays; realistic cloth).
- **Sound**: diegetic only, sometimes ending in silence.
- **Realism tricks**: a rig operator's sway, exposure shifting under cloud shadows, a stranger reflected in the background. Imperfection sells reality.

## 5. Iteration

- Edit, don't regenerate: every fix is a Nano Banana Pro pass with the previous result as reference.
- Logo swaps often take two passes: place it, then rescale it.
- The quality bar is logo integrity: the same mark on every item, through scene changes, on sole, back and front.
- When testing a preset, change only one input between runs.

## 6. Camera

- Static full-body eye-level for try-ons; a static low angle for throws; a medium close-up ending.
- Editorial reels: side-on tracking at constant speed and height, one take, Cinemascope.
- Wildcard: wide anamorphic handheld chase with deliberate sway, one continuous shot.
- TV spot: walking toward camera, long-exposure crowd streaks, inversion flashes on cuts, monochrome world with only the product in colour.

## 7. Brand system

- **One accent colour everywhere**: logo, garments, packaging, and the grade of every video. Choose it through category and psychology research, not taste.
- **A logo system, not a logo**: master, monogram, icon, lockups in two colourways, made early.
- **Lock the logo in image space**: never let a video model redraw it; put it on products first and let those images anchor the videos.
- **Line architecture**: a basic, a statement piece, bridging pieces, accessories. Five products, one identity.
- **Persistent ambassadors** across try-ons, grid and site, so the feed reads as one account.
- **Packaging as a touchpoint**: a contrasting pair that reads as one drop, then fed into the unboxing preset.
- **A completeness checklist**.

## 8. Business framing

Replace day-long shoots with large volumes of content; run one preset across the whole catalogue; a polished presence builds trust.

## 9. Assembly

Little to none; presets output finished, ready-to-post ads and images.

## 10. Numbers

- A small batch of logo candidates for under a credit; a couple of minutes for a try-on; a TV spot in minutes; a few dollars vs hundreds for traditional UGC.
- 5 products; a five-beat dress-up of ~3–4 s clips; a 6-output logo variation sheet.
- Aspects 9:16 / 3:4 / 2.39:1 / 16:9.
- Do: batch and choose; edit with references; feed products by URL; one avatar per campaign; hex codes and counts; camera locks in capitals; drift locks for bags and stray text.
- Don't: type data the Studio can read; over-prompt presets that work with zero prompt; pick colours on taste alone.

## Key takeaways

1. Split the stack: Claude writes, Soul Cinema designs, Nano Banana Pro edits, Marketing Studio finishes.
2. Meta-prompt everything through Claude, including follow-up tweaks.
3. Brand before product before ads; track completeness.
4. Batch cheaply, select, refine by reference edit.
5. Mockups: ghost-mannequin on white, sectioned specs, hex, cm, counts and negatives; multi-view sheets for complex objects.
6. Presets map to real ad formats, and many need no prompt.
7. Video prompts: camera lock in capitals, timeline, named transitions, drift locks, one saturated colour, diegetic sound.
8. Logo integrity is the quality bar; persistent ambassadors unify the feed.
9. Face-swap edits and URL intake save reshoots and typing.
10. Finish with packaging and an unboxing video.
