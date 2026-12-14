# 05-marketing-ugc-ads.md — Higgsfield Suite v4.1.0
> קובץ ידע. כל קטע מתחיל ב-'=== FILE: <skill>/<path> ==='. הפניה לנתיב (`references/...`, `modules/...`) = הקטע עם הנתיב הזה בקבצי הידע.

=== FILE: higgsfield-marketing/SKILL.md ===
---
name: higgsfield-marketing
description: >
  Higgsfield marketing specialist: UGC videos (review, product, unboxing,
  try-on, tutorial, website — official /ugc-video), video ads and campaigns,
  Ads Studio (Meta ads from a brand, product page or photo), Marketing Studio
  V2 templates, Click to Ad (website) / ads from a product URL, Ad Multiplier (variants of an existing ad),
  product photoshoots (10 official modes: packshot, lifestyle, hero banner,
  carousel, Pinterest pin, ad pack, virtual try-on, conceptual, restyle),
  quick product recipes, Amazon listing images, Property Studio (real estate),
  Virality Predictor. Built on 5 Higgsfield Academy ad courses and the official
  Higgsfield marketing playbooks. Triggers: UGC, פרסומת, קמפיין, מודעה, מטא,
  צילום מוצר, פקשוט, באנר, קרוסלה, אמזון, נדל"ן, שיווק, Ads Studio.
---

# Higgsfield Marketing: מנהלת הקריאייטיב

**לפני הכל:** `references/CORE-RULES.md`. שימי לב במיוחד לכלל 19: טענות על המוצר רק מרשימה שהמשתמשת אישרה, היוצרים מבוגרים, ולא מתחזים לאף אחד.

## 1. בחירת כלי (הספציפי מנצח)

| הבקשה | כלי רשמי | קובץ |
|---|---|---|
| וידאו UGC עם יוצר/ת, או מוצר בלבד | `/ugc-video`. שש תבניות, ברירת מחדל review | `references/higgsfield-2026-12/workflows/ugc-video.md` |
| מודעות למטא: ממותג, מקישור למוצר (באתר: Click to Ad), מתמונה ותיאור, או רק מפרומפט | Ads Studio: טוענים `/ads-studio` לפני כל `ads_studio_*` | `references/higgsfield-2026-12/workflows/ads-studio.md` |
| "תכפילי לי את המודעה", גרסאות לשוק, שפה, קאסט או מוצר אחר | `/ad-multiplier` | `references/higgsfield-2026-12/workflows/ad-multiplier.md` |
| מודעה מהירה מתבנית או סגנון מוכן | Marketing Studio V2 (`show_marketing_studio_v2`). גלריה: `get_presets source:marketing_studio` | `references/higgsfield-2026-12/workflows/galleries.md` |
| צילום מוצר מכל סוג | `/product-photoshoot`, עשרה מצבים | `references/higgsfield-2026-12/workflows/product-photoshoot.md` ו-`references/official-higgsfield-skills/higgsfield-product-photoshoot/PLAYBOOK.md` |
| תמונות ליסטינג לאמזון | playbook marketplace-cards | `references/official-higgsfield-skills/higgsfield-marketplace-cards/PLAYBOOK.md` |
| נדל"ן | Property Studio | `references/higgsfield-2026-12/workflows/property-studio.md` |
| שוט מוצר קצר אחד | מתכונים: `/push-in`, `/product-spin`, `/macro-glide`, `/whip-pan`, `/light-sweep`, `/label-trace`, `/crane-reveal`, `/liquid-wrap`, `/impact`, `/half-turn`, `/floating-roll` ועוד | `get_preset_instructions` עם ה-id |
| תמונת שיווק אחת | מתכונים: `/hero-shot`, `/in-hand`, `/flatlay`, `/water-splash`, `/luxury`, `/before-after`, `/benefits`, `/specs`, `/three-reasons`, `/new-drop`, `/reel-cover` ועוד | `get_preset_instructions` עם ה-id |
| פרסומת קולנועית עם סיפור | צנרת הסרט (סקיל `higgsfield-film`) עם `modules/09-ads.md` | הקורסים למטה |

**הערה על מתכונים:** חלק ממתכוני הווידאו של Higgsfield נעולים על Seedance 2.0. במקרה כזה כותבים את אותו שוט ב-Seedance 2.5, בסגנון ובמבנה של המתכון. המבנה: start frame ← פרומפט תנועה עם ביטים בזמן.

## 2. כללים שחוזרים בכל ה-workflows הרשמיים
- **שאלות לפני ג'נרציה:** 3–4 שאלות עם אפשרויות (סוגי שאלות A–E ב-playbook של product-photoshoot).
- **כשה-workflow מרכיב את הפרומפט בעצמו** (product-photoshoot, Ads Studio, Monsters): לא כותבים פרומפט חופשי ולא משנים בלוקים שהוא קובע.
- **Ads Studio:**
  1. יוצרים או קוראים את המוצר וממתינים ל-`completed` או `texts_ready`.
  2. מבקשים הצעת מחיר ומחכים ל"כן" מפורש.
  3. שומרים על `idempotency_key` יציב.
  4. יחסים אפשריים: 1:1, ‏9:16, ‏16:9, ‏3:4 (אין 4:5).
- **UGC:**
  - לוח ב-GPT Image 2.6, אחר כך ניקוי ב-Seedream 5.5.
  - קליפים ב-Seedance 2.5 `omni_reference` עם `generate_audio: true`, ‏9:16, ‏1080p, ‏4–15 שניות.
  - עד 8 חיתוכים פנימיים בקליפ, ושתי מיקרו-התנהגויות או יותר בכל שוט.
- **מוצר:** זהות של 100% (לוגו, טקסט, צבע, צורה). פריים סיום נקי. בלי לוגואים או מחירים שלא ביקשו.
- **לפני פרסום:** מציעים את Virality Predictor (`virality_predictor`).

## 3. קורסי האקדמיה: לקרוא לפני קונספט

| נושא | קורס |
|---|---|
| פרסומת קולנועית מקצה לקצה | `references/courses/cinematic-ad-e2e.md` |
| פרסומת ב-3 צעדים | `references/courses/ai-ad-3-step.md` |
| ויזואל מותג | `references/courses/brand-visuals-ai.md` |
| רכב | `references/courses/cinematic-car-commercial.md` |
| סוכנות ותמחור ללקוחות | `references/courses/claude-higgsfield-ai-ad-agency.md` |

הקורסים עצמם (עם הסרטונים) באקדמיה: higgsfield.ai/academy. מתכונים רשמיים מקצה לקצה (קמפיין מתמונת פאונדר, סדרת UGC מקישור, עדכון פאונדר): `references/official-higgsfield-skills/COOKBOOK.md`. מצבי Marketing Studio ואווטארים: `references/official-higgsfield-skills/higgsfield-generate/references/marketing-modes.md` ושאר קבצי `marketing-*.md`.

## 4. שילובים
- **נעילת מותג** (פלטה, לוגו, טיפוגרפיה): `higgsfield-brand-graphics`.
- **יוצר/ת או פאונדר כנכס קבוע:** `higgsfield-characters`.
- **קריינות או דיבוב לשפה אחרת:** `higgsfield-audio`.
- **פרומפט למודל ספציפי:** `modules/17-model-prompt-cards.md`.


=== FILE: higgsfield-marketing/references/seedance-25/SEEDANCE-25-OS.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/SEEDANCE-25-OS.md)

=== FILE: higgsfield-marketing/references/seedance-25/capabilities.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/capabilities.md)

=== FILE: higgsfield-marketing/references/seedance-25/editing.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/editing.md)

=== FILE: higgsfield-marketing/references/seedance-25/long-video.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/long-video.md)

=== FILE: higgsfield-marketing/references/seedance-25/prompt-recipes.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/prompt-recipes.md)

=== FILE: higgsfield-marketing/references/seedance-25/prompting.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/prompting.md)

=== FILE: higgsfield-marketing/references/seedance-25/references.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/references.md)

=== FILE: higgsfield-marketing/references/seedance-25/safety.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/safety.md)

=== FILE: higgsfield-marketing/references/seedance-25/troubleshooting.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/troubleshooting.md)

=== FILE: higgsfield-marketing/references/seedance-25/white-model-storyboard.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/white-model-storyboard.md)

=== FILE: higgsfield-marketing/references/higgsfield-2026-12/MODEL-GUIDE.md === (זהה ל-higgsfield-master/references/higgsfield-2026-12/MODEL-GUIDE.md)

=== FILE: higgsfield-marketing/references/higgsfield-2026-12/models.md === (זהה ל-higgsfield-prompt-engineer/references/higgsfield-2026-12/models.md)

=== FILE: higgsfield-marketing/references/higgsfield-2026-12/workflows/ad-multiplier.md ===
# Ad Multiplier (`/ad-multiplier`, v1.5) — digest

Source: `/ad-multiplier` + references `recreate`, `prompt-writer` (read 2026-12-13). Other ref: `media-pipeline`.

## What it is
Turn **one supplied 4.0–30.0 s ad video** into N ordered, independent versions. N counts final videos (never people/assets/takes). Triggers: "ad multiplier", "multiply my video/ad", "make 10 variations of my ad", "regenerate my ad with these people/product", "recreate my ad for Germany", "remake this ad for Gen Z". NOT for: dubbing/translating existing footage (-> `/dubbing`), ad referencing/borrowing ideas, simple edits (-> `/video-montage`), Marketing Studio presets, sources outside 4–30 s, Cartesian combinations of asset lists.

## Three modes
1. **Edit** (default) — `model: "ad_multiplier"`, `mode: "video_edit"`: replace/add/remove/modify people, animals, products, objects, clothing, backgrounds, attributes, explicitly targeted text — while preserving motion, framing, cuts, timing, aspect, default audio, captions, untargeted text.
2. **Recreate** — `model: "ad_multiplier_v2"`: re-shoot the same ad structure (beats, order, timing, pacing, aspect, capture style) as NEW footage for another market, audience, spoken language, cast, product, or setting.
3. **Hook or CTA only** — `ad_multiplier_v2` with `mode:"sections"`, `section:"hook" | "cta" | "both"`.
- If ambiguous: ask one question — keep footage and change targets, or re-shoot?

## Runtime contract
- One position at a time via `generate_image`/`generate_video` with `count:1`; NO batch tools, batch waits or multi-result galleries. Each generate call renders its own self-updating widget — no other display/polling tool; never resubmit a pending job.
- ffprobe/ffmpeg/remux/QC only in `sandbox_exec`; finalize in one self-contained command (download, process, PUT to pre-reserved `media_upload` slots; confirm only after HTTP 200).
- `unlim_choice` = nothing submitted; ask its question, resubmit with user's choice.

## Edit mode
**Output contract**: source exactly 4.0–30.0 s (never trim/loop/clamp). Preserve all captions/subtitles/UI/graphics/labels/branding unless explicitly targeted or physically attached to a replaced target; never auto-add/remove captions. Keep motion, performance, camera, cuts, lighting, pacing, aspect ratio, exact final duration, original default audio. A person replacement covers **every appearance** (through cuts, occlusions, motion blur, reflections, shadows). Person reference image = **complete look** authority (face, hair, skin, build, clothing, footwear, accessories) unless a separate garment/outfit image or explicit user clothing instruction overrides. If each of N outputs replaces 2 people with no refs -> generate 2N distinct people. Renders silently (`generate_audio:false`); finals get only source default audio. Retry each failed position at most once.

**Stages**:
1. Intake in one turn: edit + ordered output list / N; whether references exist (all/some/none); resolution `720p` (recommended/faster) or `1080p`.
2. Register/probe source (ffprobe in sandbox), `video_analysis_create` once, poll `video_analysis_status` every 30–60 s; retry analysis once if unusable. Derive per replaced person a two-axis `source_visual_casting_profile`: apparent racial/ethnic casting presentation + hairstyle (length/texture/shape). Stature/build optional, never gating.
3. Plan ordered outputs (zip lists by position; person identity replacement is global).
4. References: user images (confirmed media ids). Missing **adult** human refs -> **Soul 2.0 (`soul_2`)**, one `generate_image` per slot, no medias/soul_id, `count:1`, `aspect_ratio:"3:4"`, `quality:"2k"`. Never for animals/products/children/teens (source under 20 needs user ref or consent to recast as adult). Each must differ from the source person on both axes (casting presentation AND hairstyle); generated people distinct from each other. **Soul prompt = one 140–190 word natural-language paragraph**, in order: (1) subject & pose: straight-on eye-level full-body portrait of one adult 20+, "strikingly beautiful / strikingly handsome / conventionally attractive", "with high model facial features", "symmetrical features", "well-proportioned figure", "natural skin texture", concrete casting traits, skin tone, hair, posture, direct gaze; (2) wardrobe top to footwear, opaque structured fabrics, ≤2 accessories, both feet visible; (3) seamless matte-white studio, centred, negative space, no props/text/logos; (4) soft diffused high-key natural studio lighting, restrained palette; (5) professional high-res digital camera, deep DOF, razor-sharp head-to-toe, realistic anatomy, natural hands, no plastic retouching, crisp modern editorial mood. Soul 2.0 has no prompt enhancer on this connector. Regenerate once if contrast/quality fails. **User must approve** generated people before use.
5. Write one prompt per output (prompt-writer contract below). Manifest: user images first `@Image1..@ImageK`, generated people after.
6. Submit: `{"model":"ad_multiplier","prompt":…,"count":1,"duration":ceil(SOURCE_DURATION),"duration_policy":"strict","aspect_ratio":"auto","resolution":"720p","mode":"video_edit","generate_audio":false,"medias":[{source, role:"video"},{image, role:"image"},…]}`. Never call `seedance_2_5` directly. One output at a time; widget preview is silent.
7. Finalize ≤4 outputs per sandbox call: download source + raw results, extract source default audio, trim/remux, gates (duration/aspect/resolution/audio), PUT to reserved slots, confirm. Deliver only confirmed URLs labeled `Output 1…`; report completed/total, resolution, source duration, audio restored or silent.

**Failure table (edit)**: source outside 4–30 s -> stop; analysis invalid twice -> stop; ambiguous mapping -> one bundled question; generated-person fails twice -> fail dependent outputs; prompt validation fails twice -> fail that output; Ad Multiplier position fails -> retry once; audible source extraction fails -> never deliver a silent substitute; pending -> report, never duplicate.

## Prompt-writer contract (edit mode)
- Plain text, ≤3900 chars, tags exactly `@Video1` and `@Image1..N` (case-sensitive); no ids/URLs.
- `@Video1` supplies only performance, pose, blocking, interactions, motion, framing, lighting, timing; replacement identity/look always "from @ImageN".
- **Mandatory block, exactly once**: "Preserve every caption, subtitle, and other untargeted on-screen text element from @Video1 exactly as it appears, including its wording, styling, placement, animation, and timing. Text physically attached to a replaced target follows that replacement."
- Person exclusion sentence per replacement: "The original source person identified as [target] in @Video1 must never appear in any frame of the output. Replace that person completely with [ALIAS] from [@ImageN] in every appearance, transferring the complete reference-defined look and retaining only the original performance, pose, blocking, interactions, and timing."
- No conditionals/alternatives; one resolved execution spec.
- Mapping precedence: explicit mapping > declared role > unique match in caption > attribute > primary subject > supplied order. Several outfits -> chronological swaps at caption boundaries.
- Timing: identity replacement covers all appearances; exact user ranges verbatim; else caption boundaries / visible range; whole seconds.
- **COMPACT template** (no person identity replacement, <3 categories): `TASK - VIDEO EDIT:` + preservation block + tiled `<start>-<end>s:` lines with one operation sentence ("Replace only [target] in @Video1 with [replacement] from [@ImageN]"; "Modify only … so that …"; "Remove only … and reconstruct the revealed area consistently with its immediate surroundings"; "Add only [element] at [placement] in @Video1") ending "Keep every unrequested element, camera motion, lighting treatment, and overall color grading from @Video1 exactly the same."
- **DETAILED template** (any person identity swap, multi-shot, ≥3 categories): reference declarations `[@ImageN] — [ALIAS], the complete replacement look for [TARGET]: …` -> preservation block -> "Video edit. Keep this @Video1 clip exactly as it is — the same shots and cuts, camera moves, framing…" -> numbered `1. REPLACE | MODIFY | REMOVE | ADD — …` -> `[IDENTITY | REFERENCE | EDIT] lock: …` -> `Render …` -> `Everything else — … — stays exactly the same.` Multiple replacements forbid identities crossing/merging/duplicating.

## Recreate mode (`ad_multiplier_v2`)
- Backend owns everything: analyzes source, decides language, product, cast, image roles, audio, setting; writes the generation prompt; renders `ceil(source duration)` s at source aspect (unlisted like 4:5 -> nearest supported); restores source audio when kept.
- Don't run video_analysis, don't write video prompts, don't call seedance/ad_multiplier, don't trim/QC — completed job = final deliverable.
- Send ONLY `prompt` (≤4000 chars, the user's request in their words: market/audience, spoken language, product name & user-given facts, who each image is, exact lines in quotes, audio/setting wishes; no invented facts), `medias` (source `role:"video"` + up to **20 images** `role:"image"`; backend classifies product/person/wardrobe/location/prop/logo/style), `resolution` (720p default; 1080p/480p), `count:1`; plus `mode`/`section` for hook/CTA. Never `duration`, `aspect_ratio`, `generate_audio`, `language`, `audio`, `use_unlim`, `use_free_gens`. **Credits only** (rejects unlim/free).
- Don't generate people: describe a new person in words; backend generates one adult likeness free. New performer or new language -> new voice; source voice/music kept only when no speaker changes.
- Cost: `ceil(source seconds)` × Seedance 2.5 per-second rate at chosen resolution. Two outputs with same inputs differ.
- Example: `{"params":{"model":"ad_multiplier_v2","prompt":"Recreate this ad for the German market in German, with the presenter in the image replacing the main presenter.","count":1,"resolution":"720p","medias":[{"value":"<source>","role":"video"},{"value":"<presenter>","role":"image"}]}}`
- **Hook/CTA sections**: backend finds first hook / last CTA, cuts at end of the shot (never inside a word), renders new section in source setting (hook 4–15 s, CTA 4–5 s), stitches with hard cuts. Result length = source − removed + new. No clear hook/CTA -> added before/after. Reserves longest length (hook 15, CTA 5, both 20 s) and refunds unused; `failed_sections` names a failed part (source kept there).
- Failures: 422 duration -> nothing charged, stop; 403 `minimum_pro_plan_required` -> needs Pro plan+; 403 credits -> report; `prompt_enhance_failure: INPUT_ERROR` -> ask user, resubmit once; nsfw/ip_detected -> no resubmit; error w/o reason -> retry once. Job stays `queued` a few minutes while backend plans (not a stall). Recreate renders contain no captions.


=== FILE: higgsfield-marketing/references/higgsfield-2026-12/workflows/ads-studio.md ===
# Ads Studio (`/ads-studio`) — digest

Source: /ads-studio (read 2026-12-13). The workflow lists no reference files.
Load live: `get_preset_instructions {"preset":"/ads-studio"}`. Related command `/drama-ads` (Ads Studio
micro drama) exists but was not read here.

## What it is
Higgsfield Ads Studio = brand research from a website into a brand profile (logo, palette, fonts,
tagline, audience + products), then **static ad creatives with copy AND pictures** (Meta /
Facebook / Instagram style) via the `ads_studio_*` tools. Can start from a brand (website / existing
Ads Studio brand) or from a product with no brand (product page link, photo + description, prompt).
Load before the first `ads_studio_*` call and before any image tool when the user asks for ads.

Routing table:
| User wants | Route |
|---|---|
| Ads / ad creatives (incl. Meta, FB, IG) for product or brand; anything about existing Ads Studio brand/product/run | this workflow |
| Store a Marketing Studio brand-kit record (colours, fonts, logo they already have) | Marketing Studio (`show_marketing_studio_v2`, `marketing_*`) |
| New logo, identity, mockups, brandbook, posters | `brand-asset-creation` |
| Creator/UGC video, product video | `ugc-*` workflows |
| Pictures with no ad copy | `generate_image` / batch |
| Ad copy alone | write in chat; spend nothing |
"Brand kit" is ambiguous: Ads Studio's kit is what research reads off the website; finished values
the user hands over = Marketing Studio. Never call one the other.

Availability: if `ads_studio_list_brands` isn't available, reply exactly: "Ads Studio isn't available
in this chat yet. You can research your brand and create ads at
[Ads Studio](https://higgsfield.ai/ads-studio)." and stop (no substitution). A bare command -> ask
for the brand's website before researching.

## Models
None selected by the agent — Ads Studio picks its own rendering server-side. Never send a product
photo + ad request to `generate_image` / `generate_image_batch`.

## Tools
`ads_studio_list_brands`, `ads_studio_create_brand` (website URL as `input`), `ads_studio_get_brand`,
`ads_studio_add_product` (`url`, `text`, `images`, optional `brand_id`, `overwrite` ids to refresh),
`ads_studio_get_product`, `ads_studio_list_products` (`brand_id` optional; paged `cursor` /
`next_cursor`), `ads_studio_update_product` (merge; user's own words; `picked_for_ads` only controls
brand-page visibility, NOT generation selection), `ads_studio_quote`, `ads_studio_generate`,
`ads_studio_get_run`, `ads_studio_list_runs`, `ads_studio_cancel_run`.

## Flow and stops
1. **Start**:
   - From a brand: `ads_studio_list_brands` first if they may have one; reuse `status: done`;
     `running` = still researching; `failed` = can re-research. New brand -> `ads_studio_create_brand`
     with URL. Name only -> answer `needs_confirmation: true` + `suggested_website`: ask one line
     ("Is that allbirds.com?"), call again with URL after yes. Never guess a domain.
   - Link classification: bare domain/homepage or words brand/store/site/company = brand; single item
     path (`/products/...`) or "this product/item" = product. (Ads Studio doesn't check: product page
     as brand researches whole site; homepage as product files a homepage.)
   - From a product: don't list brands first. If shown brands own the link's domain, file under
     that `brand_id`. "my brand" = research; "just this product" = no brand. Otherwise ask one line:
     "I can file just this product, also research acme.com as a brand, about a minute and a half, so
     the ads carry its logo, colours and tone, or add it to one of your Ads Studio brands. Which
     one?" Also-brand: `create_brand` (domain root) + `add_product` with new `brand_id` in parallel.
   - Chat photo: `media_upload_widget` as only tool that turn, then `media_confirm`, pass its `url`.
   - Exception: prompt with nothing to file (offer/idea/service) -> quote + generate with `prompt`.
2. **Wait — STOP the turn**: brand research ≈1.5 min (research card: gather, synthesis, enrichment,
   products, assets); product row ≈1 min. Tell the user what started, stop. Never poll
   get_brand/get_product/list_products on a timer or loop — read once when the user returns.
   **Ready** = product `status: completed` (+ `images_count > 0` if from a page); brand's products
   `texts_ready: true`; brand `status: done` (+ `profile_ready: true`). "make ten ads, go" while
   reading -> explain the wait, no generate. Partial errors (`gather_error`, `enrichment_error`,
   `products_error`) with `done` still usable — mention what's missing.
3. **Quote — STOP for approval**: list products, suggest fits, call `ads_studio_quote` with exactly
   the args you'd pass to generate; tell the user `credits` and creative count; wait. Generate only
   on explicit yes to that price. Cost question ends at the quote. Use `ask_user_input` /
   `ask_user_input_v3` only if that exact host tool exists, else one chat question.
   - App-submitted `allocation`: "Continue" is NOT approval. Pass the whole allocation unchanged to
     `ads_studio_generate` once with `brand_id`, `aspect_ratio`, `idempotency_key`; server requests
     native form confirmation or returns `approval_required` + aggregate `credits` -> ask, stop; on
     yes repeat unchanged request with `expected_credits` = approved cost. On `QUOTE_CHANGED` get a
     fresh quote/approval without `expected_credits`. Never split the allocation or change the key.
   - Card message "Use this product for Ads Studio ads" (carries `product_id`, maybe `brand_id`):
     don't list/research; read `ads_studio_get_product` once; completed -> quote, give price, wait.
4. **Generate** — `ads_studio_generate` once with:
   - subjects: `product_ids` (each gets its own run) and/or `include_brand: true` (needs `brand_id`
     with kit on) and/or `prompt` in user's words;
   - `brand_id` optional (kit shapes ads); `brand_kit: false` to advertise a brand's product without
     its look; kit only reaches its own brand's products;
   - `images` ≤4 public links: `role:"product"` or `role:"style"` (default);
   - `total` = number named (1 if singular), ≥1 per subject ("two products, three ads each" =
     `total: 6`);
   - `aspect_ratio` always sent: `1:1` (default), `9:16`, `16:9`, `3:4`. **`4:5` not available —
     offer `3:4`**;
   - `objective` only if clear: `sales`, `leads`, `traffic`, `awareness`, `engagement`;
   - `idempotency_key` chosen once; reused unchanged for a retry of the same call; new key = new batch.
   Answer lists `runs` (`run_id`) and `selected_products`; report and stop.
5. **Follow** — `ads_studio_get_run` only when user asks, never in a loop. Rendering ≈3 min after
   writing; `status: done` with `still_rendering: true` = not ready. Concepts carry `headline`,
   `primary_text`, `cta`, `destination_url`, `has_picture`; name creatives by `concept_id`. Never pass
   run/concept ids to `show_generation_by_ids`, `jobs_wait`, `job_status`, `job_display`.
   `ads_studio_list_runs` finds lost runs / in-flight; `ads_studio_cancel_run` only on user ask.

## Outcomes / recovery
- `partial: true`: report started `run_ids` (paid); `not_started` products uncharged — explain
  `not_started_reason`, regenerate only those with a NEW key if user wants; never repeat whole request.
- `ADS_STUDIO_UNAVAILABLE` after generate: read `ads_studio_list_runs` first; never retry with new key.
- Product `failed`: explain `fail_reason`; offer retry with `overwrite` or ask for description+photo.
- Long `queued`/`in_progress` or `images_count: 0`: offer `overwrite` refresh or own description/photo.
- Insufficient credits/quota: state numbers; don't lower count or switch products yourself.
- Edits/variations/different look: not available through these tools -> web app.

## Prompt craft rules
No image prompts are written by the agent. Rules for inputs: copy fields only in the user's own
words (no invented selling points); `prompt` in user's words; give Ads Studio the product (filed and
read) before it writes ads, otherwise ads come out generic.

## Safety / rights
Spend nothing before explicit yes to the quoted credits; never research a domain nobody named; never
promise one brand's look on another brand's product; never pretend to know more than tools returned.

## Prices
Not fixed in the workflow — always from `ads_studio_quote` (`credits`).


=== FILE: higgsfield-marketing/references/higgsfield-2026-12/workflows/galleries.md === (זהה ל-higgsfield-image/references/higgsfield-2026-12/workflows/galleries.md)

=== FILE: higgsfield-marketing/references/higgsfield-2026-12/workflows/product-photoshoot.md ===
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


=== FILE: higgsfield-marketing/references/higgsfield-2026-12/workflows/property-studio.md ===
# Property Studio (`/property-studio`) — digest

**What it is.** Turns a floor plan or building model (DWG, DXF, RVT, IFC, MAX, SKP, FBX/OBJ, PDF, SVG, PNG, JPG), with or without property photos, style refs, a script or a voice-over, into a **photoreal walkthrough film of 45 s – 4 min** in 16:9, 9:16, 4:3 or 3:4. The home is built at exact metric size in **Blender on a rented GPU machine** (`gpu_rent` `kind: blender_studio`), approved room by room, voiced, and re-rendered photoreal with **Seedance 2.5**. Explicit-only (`/property-studio`). Needs `sandbox_exec` (else reply "Property Studio isn't available in this chat." and stop).

## Seven deliverables (first reply asks which, unless named)
1. **Walkthrough film** — 45 s–4 min from plan/model. ≥ 1 hour, **1,500–2,000 credits on average** ("1,500 credits and up"); longer/complex costs more; every further version adds. Warning must be shown.
2. **Speedramp walkthrough** — short film from 2–15 of the user's own room pictures.
3. **3D floor plan** — photoreal angled cutaway from the plan alone (type `realtor_studio_still_5_5` = Seedream 5.5; fallback `realtor_studio_still`).
4. **Exploded view** — floors lifted apart (needs the furnished 3D build first).
5. **Renovation** — user's room photo after renovation in a chosen style.
6. **Virtual staging** — empty-room photo furnished in a chosen style.
7. **Enhance** — room photo tidied and better lit.
Items 2–7 follow `/property-studio/references/property-pictures` + `/property-studio/references/property/{speedramp,3d-floor-plan,exploded-view,renovation,virtual-staging,enhance}`.

## Locked models (never substituted)
| For | Model id |
|---|---|
| Clips | `realtor_studio_video` (Seedance 2.5), always `mode: omni_reference` |
| Style frames | `realtor_studio_still` (Seedream 5.0 Pro) |
| Pictures of a home with Renders | `realtor_studio_render_still` (GPT Image 2.6) |
| Voice | `realtor_studio_voice` (ElevenLabs v4) |
| Lite film (optional tier) | `realtor_studio_video_lite` (MAGI-2), no `mode`, 1080p only, cheaper |
Read each with `models_explore action:"get"` at intake; missing → re-read once after 10 min, then stop. 403 "This model is restricted under your Enterprise configuration." → stop.

## Inputs
Plan (required); images (optional, unsorted; per room ≤ 20 Renders and ≤ 12 style references); narration language (default English); resolution 720p / 1080p (default) / 4k; video tier; script/voice (our script or user's; library voice via `list_voices`, clone via `create_voice` / `create_voice_from_confirmed_audio`, or user's recording). Always a voice-over; **no music**. Asks: length, aspect, ceiling height (default 2.7 m; < 2.2 m or > 5 m rejected), GPU price yes. Default style with no images: walnut, Paris, mid-century.

## Money / approvals
- GPU billed per second while running; state machine + credits/hour from `gpu_list_gpus`, get a yes (covers every restart at that price). 3-card machine only on request (3× rate). Machine stopped before every waiting screen.
- Each paid generation priced (via `estimate_*_cost` × count) on the screen whose approval starts it: voice screen → voicing; animatic → style frames; style-frame screen → clips. No image/video generation before animatic approval.
- Seven waiting screens: Plan → Rooms in 3D → Script → Voice → Animatic (with/without tour map) → Style frames → Video (non-waiting final).

## Pipeline (12 steps)
Intake → rooms & image sorting → design → Blender build (GLB cutaways per floor) → rooms in 3D → script & voice → route/camera → light & preview renders → animatic → style frames → Seedance 2.5 video-to-video → assemble (archive with room photos, source clips, voice track, timeline XML; optional mini-plan tour map).
Length rules: ~9 s per room shot (+~3 s with VO); close-ups ~1 per 10–12 s.

## Tools used
`sandbox_exec` (scripts `$HF_WORKFLOWS/property-studio/scripts`), `media_upload`/`media_confirm`/`media_upload_widget`, `generate_image_batch`/`generate_video_batch`/`generate_audio_batch` (≤12), `jobs_wait` (15 s), `estimate_*_cost`, `show_generation_by_ids` (≤60), `show_result` (`action:"property_studio"`), `register_result`, GPU tools `gpu_list_gpus`, `gpu_my`, `gpu_rent`, `gpu_rental`, `gpu_rental_exec`, `gpu_rental_stop`, `gpu_rental_logs`; fallback Blender MCP `bl_*` if `blender_studio` rent not offered.

## Pitfalls
Two-fix limit per check then `--kept "<why>"`; never cut inside a move between rooms; Seedance draws only what reference frames show; messages never name tools/models to user; plan dimensions in metres internally.

Source: Higgsfield MCP `get_preset_instructions {"preset":"/property-studio"}`, read 2026-12-13. Exact per-clip prices: NOT FOUND (quote at run time with `estimate_video_cost`).


=== FILE: higgsfield-marketing/references/higgsfield-2026-12/workflows/ugc-video.md ===
# UGC Video (`/ugc-video`) — digest

Source: `/ugc-video` + references `boards`, `duration`, `ugc-clip` (read 2026-12-13). Many more format/prompt refs exist (formats/review|product|unboxing|try-on|tutorial|website, monologue-craft, ugc-board, ugc-character, soul-v2-ugc-character, website-capture, saas-*, etc.).

## What it is
One shared pipeline, six format profiles — pick exactly one from intent (default **review**):
| Format | Result |
|---|---|
| review | consenting/generated adult creator demonstrates a product or tells a supplied story (product optional) |
| product | product is the hero, off-screen native voiceover, no on-camera speaker |
| unboxing | visible creator opens packaging and reacts |
| try-on | creator wears an item, demonstrates fit/texture |
| tutorial | creator demonstrates use with on-screen **Step N** labels |
| website | real captured website/app screenshots with a presenter |
A product URL identifies the product; it doesn't imply website format. Excludes: scripts/text plans only, generic ads, stills, footage edits, testimonials, impersonation. Silent product-only commercials -> ordinary generation.

## Runtime contract
- Batch tools for headless stages: `generate_image_batch` / `generate_video_batch`, each request `{index, params}`, `count:1`, ≤12 per call; stable indices across retries. `jobs_wait` ≤12 jobs, `timeout_seconds:15`; poll only active jobs; never pass a `submission_failed` entry without job_id. Retry only failed indices.
- Every call carries the run's `run_id` in params. Finish with `register_result` kind `ugc_video`.
- Locked model unavailable -> report and stop that phase (no substitution).

## Pipeline
1. Format-specific intake & safety gates before spending; reuse supplied creator/product assets; never invent a product in productless review.
2. **Duration planning**: integer target ≥4 s (never assume 15). Each Seedance clip 4–15 s. `plan_duration.py` gives minimum clip count: 16 -> 12+4; 19 -> 15+4; 31 -> 15+12+4; 46 -> 15+15+12+4.
3. Read the format's prompt references. Approved claims are an allowlist; never fabricate personal use, endorsements, results, measurements or reviews.
4. **Physical formats — board execution**: GPT Image 2.6 Sunburst (`gpt_image_2_6`, 2k, quality high) board -> **Seedream 5.5 cleanup** -> visual inspection -> Seedance 2.5. Boards are **21:9 strips with inner 9:16 shots**; review/try-on have 8 slots, product/unboxing/tutorial 4. Board K uses locked product/creator + inspected cleaned previous board, sequentially. Cleanup: `seedream_5_5`, count 1, 21:9, 2k, raw board as image input, prompt: "KEEP EXACTLY the framing, composition, slot layout, camera distances, poses, identity, body, product geometry and real label. Change only micro-realism: natural skin/material texture, gentle daylight and fine sensor noise, authentic phone photo, deep focus. Preserve face proportions exactly. Avoid waxy skin, beauty filters, oversaturation, HDR glow, oversharpening and cinematic bokeh. No added watermark or text. Preserve existing tutorial Step N headings exactly." Only the inspected cleaned board seeds the next board/video; never fall back to the raw board.
5. Clips: **`seedance_2_5`, `mode:"omni_reference"`, `generate_audio:true`** (native speech — no separate TTS), `aspect_ratio:"9:16"`, `resolution:"1080p"`, duration = clip seconds, medias = board (role image), character (image), product (image, omit if none). Submit ≤6 per `generate_video_batch`.
6. Inspect clips (identity/product continuity, duration, framing, speech, text: only tutorial Step N labels allowed).
7. Assembly + optional captions via `/video-montage`.
Failures: timeouts = unknown (poll first); moderation stops the dependent path (no provider switch / identity regen / T2V bypass).

## Seedance UGC clip prompt rules (ugc-clip reference) — highly reusable
**Key insight**: one 9:16 clip renders **8 internal hard cuts** (one per board slot). A boundary becomes a crisp cut only when adjacent beats are visually far apart (different POV + distance band + action); low-delta neighbours morph. Never let two consecutive cuts share both POV and distance band. The written prompt is the primary signal; a sparse prompt makes Seedance copy board panels stiffly — keep it dense with motion, breath, micro-expressions.

**Structure**:
```
Style & Mood: UGC iPhone aesthetic, [light], [SELFIE: front-facing camera, intimate handheld feel | STATIC: locked-off static camera, completely static, frozen frame | MIXED: ...], social media vertical format.
Narrative Summary: [1 sentence + register calibration phrase]
Dynamic Description:
Cut 1 (0-Xs) — [FRAMING] [POV]: [action, hand allocation, 2+ micro-behaviors, expression]. Hard cut to.
... Cut 8 (Ys-end) — ...
Static Description: [setting, props, light direction]
Audio: She speaks to camera, iPhone microphone audio with natural room tone: "<monologue verbatim>"
[Music line only if requested]
Facial features clear and undistorted, consistent clothing throughout. Shot on iPhone, natural lighting, social media aesthetic. [POV movement language]. No on-screen text, no subtitles, no captions, no watermarks, no legible text on any object except the product's own label..., no real brand logos anywhere, no cinematic grade, no film grain, no bokeh, no lens flare, no fisheye lens, no ultra-wide distortion, no slow motion, no beauty filter, no third arm, no extra hands, no duplicated limbs, no deformed hands.
```
- Register: NATURAL default ("performed by a natural, engaged creator — genuine reactions, lively but human, never staged screaming energy"); HYPED only on explicit energy words; CALM (skip phrase) on goth/noir/clinical/luxury/GRWM/quiet etc.
- Framing distances: MEDIUM CLOSE-UP, TIGHTER CLOSE-UP, TIGHT CLOSE-UP, MEDIUM, MEDIUM-WIDE, MACRO, WIDER, PRODUCT-EXTENDED.
- Time-slicing: even across 8 cuts (8 s ≈1.0 s/cut, 10 s ≈1.25, 12 s ≈1.5, 15 s ≈1.9); sum = duration exactly.
- 4–10 sentences per cut; don't transcribe the board — render the beat in motion.
- STATIC cuts: absolutely frozen; forbidden words: handheld, shake, drift, wobble, sway, micro-shake, natural/subtle movement. SELFIE cuts: phone NEVER visible; forbidden: mirror selfie, phone in hand, over-the-shoulder, reflection.
- **Hand-count law**: ≤2 simultaneous hand roles, name each hand's role, park the other; SELFIE = 1 free hand.
- Product mechanics tables (perfume: hold base -> lift cap -> cap disappears -> press nozzle -> mist on wrist; serum, cream jar, tube, pump, lipstick, mascara, compact, spray). Cap removed before contents exit and then ceases to exist; ≤1 opening + 1 usage per cut.
- Per cut: 2–3 concrete micro-beats from register menu (natural: raised brows with genuine grin, small bright laugh, lean-in, head tilt with appraising eyes…), ≥1 within-cut motion beat, expression evolves (never repeat), movements land between phrases.
- ≥1 unguarded micro-beat per clip (recovered eye-flick, mid-thought stumble); ONE small goofy improv moment; optional ONE sound intrusion (named off-frame sound, glance, return within 1.5 s). Peaks 1–2 max, product-motivated.
- **`Hard cut to.` verbatim between each pair of cuts (7 markers)** — without them cuts collapse into smooth motion.
- **0.1-second hook law**: Cut 1 opens mid-event (first clause = motion); first word or bracketed sound within 0.0–0.4 s.
- Hook devices: H9 operator-action (drop-catch, lens wipe, pocket start, walk-and-slam, zoom-out reveal, light switch, focus hunt — "frame physics" language only). H1–H8 patterns: impact action, mid-sentence confession, pattern interrupt, freeze-reaction (≤0.7 s performed silence), hostile open, quirk-first, mechanism-first, product cold open.
- Baked camera moves opt-in: ≤1 deliberate move per cut (slow push-in / ease-back; candid handheld pinch-zoom opener); never on every cut.
- Set-Down / Pick-Up one-take transition (default Pick-Up on the closing clip into the final SELFIE cut; "reaches past the lens", never "grabs the phone").
- Loop ending on last clip: Cut 8 ends mid-motion or frame-matched to Cut 1.
- Audio: monologue verbatim distributed across cuts; max 1–2 CAPS words per line; one closed-mouth beat per clip (lip-sync weakest zone). K=1: 1–3 bracketed sounds (`[*small bright laugh*]`, `[*soft gasp*]`, `[*delighted 'oh!'*]`). K>1: no greetings/re-intros, open mid-thought. No phrase repetition across cuts.
- Banned first words: OK/Okay, Alright, So, Um, Well, Like, Wait, Hold on, OMG, Hey guys, Story time, Stop scrolling… Banned AI-tells: "obsessed", "you have to try this", "game changer", "10/10", "holy grail", "hits different", "elevate", "seamless", "effortless"; "This is X, not Y". Use specific sensory/mechanical language; claims only from an allowlist.
- Accents only on explicit request: persona sentence + "[strength] [origin] accent", described two levels stronger, never phonetic; add "no neutral accent, no generic American voice".
- Music opt-in only: one line, ducked, no lyrics.
- Static description: neutral tone — never golden hour/sunset/amber; one motivated source; never studio lighting. UGC camera realism: deep focus, 23mm-wide look, mild phone-wide distortion, one AE/AF adjustment mid-clip in selfie cuts, pore-level skin.
- Universal: product angle lock (front label only), exactly ONE product instance (Seedance multiplies products), ≤1 state change per cut, hand-relative scale in cm, no legible text on props, no extras, age-blind wording (never boy/girl/young/teen), no mirrors/reflections, phone never visible, ≤3 characters per shot, ≤4 visual beats per shot.


=== FILE: higgsfield-marketing/references/courses/ai-ad-3-step.md ===
# The 3-step realistic AI ad — technique notes

Source course: `ai-ad-3-step` (16 lessons, ~36 min), Higgsfield Academy. These are our own technique notes, written after studying the course; they contain no prompts copied from it. For the course itself, see higgsfield.ai/academy.

Subject: a headphones commercial. A hero dances through his day in four locations, and a grumpy boss gets a comic payoff at the end. Props include an inflatable sky dancer, sneakers, a backpack and a coffee set.

## 1. The three steps

**Step 1, lock every asset** before any video:
1. Product sheet with GPT Image.
2. Hero character in Soul Cinema.
3. Boss and side characters with AICast (fast casting for one-offs).
4. Locations, one at a time.
5. One face per character sheet.
6. Wardrobe through a photoreal outfit edit.
7. Props, plus scene-matched props made on demand.

**Step 2, script → connected shotlist via a Claude skill.** Save the script as a PDF, give it to the skill as the script, and get back a numbered shotlist with a shared style prefix. All later changes go through the same skill in conversation.

**Step 3, generate scene by scene, then stitch.** Five scenes in order, each using the locked assets and the skill's prompts, then edited together.

## 2. Asset locking

- **Product**: one sheet from a real product photo (attached as an @image), with two canonical angles (front and three-quarter) to lock geometry.
- **Hero**: ask the AI to write the sheet prompt first, then curate it. Conventions: two panels (face close-up + full body, front and back), neutral grey background.
- **One face per sheet**: after generating, erase the face from the full-body panel, so the generator can only sample the single close-up face.
- **Side characters**: a one-line casting brief is enough (age, build, clothing).
- **Locations**: still images at a three-quarter angle (two walls visible, depth for the video model), in bright clean daylight with a premium commercial look. Let the AI draft location prompts too.
- **Remodel a location before locking it**: an edit that names each change (clear a counter, add a stove, replace a TV with a door) and freezes everything else. Shape the set so the planned action is physically possible.
- **Test-animate each location** with a tiny throwaway motion prompt (the hero walks in, dances a little). If it animates well, keep it.
- **Wardrobe in two steps**: ask for ten outfit ideas written as prompts, then combine pieces (a shirt from one, recoloured, trousers from another) into one locked outfit prompt. Keep the edit photoreal.
- **Props**: hero props get their own lesson; scene props are made to match the locked set, written like product photography (materials, finish, distinguishing details, studio light, neutral background, sharp focus).
- **Handles**: source images addressed as `@image_N`; every locked asset becomes an attachable reference.

## 3. Script → shotlist

- The skill returns a connected shotlist: prompts with ids (1a, 1b…) and one **shared style prefix** on every prompt so all shots cut together.
- **Global fixes in one instruction**: when the default look was too moody for an ad, the style prefix was changed once for the whole list (drop backlight and shadow-side framing; soft, even daylight from the camera side, bright and clean; apply to every prompt). Continuity lives in the prefix.
- **Local fixes by id**: e.g. ask for shot 1a to open behind the hero and arc round to profile instead of a static wide, and to compress the coffee business into a three-stage jump-cut tease.
- Five scenes: four product-in-life scenes + one comic payoff.
- Continuity comes from three things: the style prefix, the same locked references, and a schematic for space (reused across scenes).
- The payoff reverses the antagonist: the boss, rumpled, dancing with headphones beside the sky dancer, with smiling passers-by as social proof, in the same street geography as an earlier scene.

## 4. Video settings

The course's public material doesn't name the video model or expose duration and resolution settings; it names only the image tools. Don't assume specifics.

## 5. Prompt types

- **Sheet prompts**: sheet type + panel/view list + background + @image reference.
- **Location prompts**: place + three-quarter angle + light/time + grade words.
- **Image edits**: an enumerated list of changes with spatial anchors + "keep everything else unchanged."
- **Prop prompts**: object + materials + details + studio light + neutral background + product-photography wording.
- **Shotlist prompts**: shared prefix + shot id + camera behaviour + action beats; edited in conversation.
- **Schematic-driven scene prompts**: refer to the schematic + light with shadow logic + screen direction + what is left and right of frame + camera + background life.
- **Delegation**: ask the model to write the prompt, then curate and edit.
- Vocabulary: three-quarter angle, backlight, camera-side light, jump cut, eye-level wide, profile, schematic, style prefix; sizes in human-relative units.

## 6. Ad craft

- **Product truth**: the sheet comes from a real photo; related props get catalogue-level detail.
- **One world**: props are generated to match the set.
- **Colour as a lockable attribute**: deliberate accent recolours.
- **Comedy casting**: hero + boss; the payoff turns the antagonist into proof.
- **Ad light is not film light**: bright, even, camera-side; strip out the cinematic backlight look.
- **Compress product business** into jump-cut teases instead of real time.

## 7. Camera

- Three-quarter view as the standard locking angle for spaces.
- Prefer motivated movement to static coverage (start behind the subject, arc to profile).
- A following camera for walking and dancing; an eye-level wide for ensemble comedy.
- Control the sun through shadows (overhead sun, short hard shadows, no sunset).

## 8. Iteration

- **A global problem gets a global fix** in the style prefix.
- **A local problem gets a fix by prompt id.**
- **Layout problems get an image edit, not a regeneration.**
- **Spatial drift gets a schematic**: a marked top-down map (landmarks, an object locked to one side of another, size in human heights), then rewrite the scene prompt on the schematic, and reuse the same map in later scenes.
- **Validate assets cheaply** with test-motion prompts.
- **Pre-empt model habits**: no sunset (models drift to golden hour), no static wide (models drift to locked-off framing).

## 9. Assembly

Stitch the five scenes. The shared prefix makes different generations cut together; jump-cut micro-montages work inside scenes; the structure is four product scenes + one payoff.

## 10. Numbers

- 3 steps; 5 scenes.
- Product sheet: 2 views. Character sheet: 2 panels, grey background. One face per sheet.
- Locations at three-quarter angle, bright daylight.
- 10 outfit ideas → 1 locked outfit.
- Jump-cut tease in 3 stages.
- A prop locked at a set number of human heights, in line with a landmark.
- Do: let Claude draft, test-animate locations, fix globally via the prefix. Don't: two faces on a sheet, static wides where movement is motivated, sunset or backlit looks in a bright ad.

## Key takeaways

1. Lock assets → shotlist via a Claude skill → generate and stitch.
2. Match the tool to the asset: a strong identity tool for the hero, a fast one for side characters.
3. One face per character sheet.
4. Lock locations at three-quarter angle and remodel with surgical edits.
5. Test-animate locations before committing.
6. The shared style prefix is the continuity engine; relight the whole ad with one edit.
7. Edit the shotlist by prompt id in conversation.
8. Fix spatial drift with a reusable schematic.
9. Ads are bright and camera-side lit; compress product business into jump cuts.
10. Delegate prompt drafting; your job is direction and locking.


=== FILE: higgsfield-marketing/references/courses/brand-visuals-ai.md ===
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


=== FILE: higgsfield-marketing/references/courses/cinematic-ad-e2e.md ===
# Cinematic ad end to end — technique notes

Source course: `cinematic-ad-e2e` (10 lessons), Higgsfield Academy. These are our own technique notes, written after studying the course; they contain no prompts copied from it. For the course itself see higgsfield.ai/academy.

Course promise: one brand → one cinematic ad. Build reusable assets, learn a fixed prompt framework, then shoot a 12-scene story (two scenes per lesson) that ends in a comedy beat and a pack shot. Its closing thesis: iteration is the skill.

Demo shape: a fictional energy drink. A thirsty hero finds a glowing can, drinks, turns into an armoured robot athlete, loses a first match against a rival robot, loses the armour, drinks a second can, wins the rematch, poses, and a logo pack shot closes.

## 1. Pipeline

1. **Stage 1, assets**: every recurring visual becomes a locked reference image first: product sheet, human hero sheet, location plate, robot sheet, ball prop, goal prop. One test video validates the world.
2. **Stage 2, framework**: one fixed prompt structure (§5), used as the opening of every scene prompt.
3. **Scenes 1–12**: each scene is one 15 s Seedance generation from one large structured prompt with assets attached by @handle.
4. **New support assets mid-production** when text can't hold something (an aerial location plate, then a top-down layout map with the goals composited in).
5. **Pack shot** as the last scene; the recap is about iterating against failed takes.

## 2. Asset locking

- **Product sheet** from a real product photo: front, back and top views, which lock geometry and label. In scenes, re-state finish and condition (matte, dry, no droplets) when it matters.
- **Human hero sheet**: two panels, full body and face close-up.
- **Location plate**: an empty, sunny street still with an anamorphic, filmic look. In scenes it is demoted to a style reference: keep look, architecture and light; let the model extend the world so the character can travel; don't reproduce the plate's framing.
- **Robot sheet**: labelled front and rear full-body views at identical scale, neutral grey background, explicit three-point studio light. The design carries a colour budget (60/30/10) and brand details (a jersey number). List per-view details so each panel shows what it must.
- **Props**: shot as clean centred product stills, including fantasy VFX objects (an energy-field goal on a neutral studio background, no characters, no text).
- **Layout map**: two image steps. (1) A high-angle wide of the location; (2) composite the goals into it as a labelled scheme. Later prompts use it for positions and scale.
- **Handles**: a semantic @handle per asset, re-attached in every scene with an explicit "matches the input exactly" pin. Early tests used positional image references before the handle system.

## 3. Story → 12 scenes

Each scene is one ~15 s generation with its own shot count (3–11 shots):

1. Discovery of the glowing can, in five beats.
2. Transformation: drink → sprint → mid-air armour assembly (many fast hard cuts).
3. The rival appears; the hero takes a ready stance.
4. The goal forms from lightning, is struck through, explodes (macro study).
5. First duel with feints; the hero scores.
6. The rival outplays him and scores.
7. The fall: a self-caused loss of balance, the armour comes off, a red low-energy wrist meter shows.
8. Comeback: panic, a second can, drink mid-sprint, re-armour.
9. Rematch as one continuous, tightly timed take (the technical showpiece).
10. Winning goal, placed using the layout map; a sliding tackle with feet only; a mandated close-up of the ball passing through the goal.
11. Victory gag: a pose held too long; comedy in the timing.
12. Pack shot (§6).

**Continuity tools**: the same preamble on every prompt, the same handles, an explicit no-identity-drift line, restated world facts (empty avenue, hard midday sun, sun position), the layout map once geography matters, and scripted emotional continuity (the grin must exist before the sprint starts).

## 4. Video settings

- Seedance; 15 s per scene; 16:9 in every constraints block.
- Multishot with hard cuts and per-shot timecodes for most scenes; one continuous take for the emotional close-up and for the rematch (stated as one action scene, not a storyboard or panel grid).
- In-prompt technical lines: 24 fps, high detail, 180° shutter, no jitter.
- White balance per scene: ~6500K midday, ~5600K dawn, ~6000K pack shot.
- Diegetic sound only, no music, no subtitles; music belongs to the edit.

## 5. Prompt framework

**Preamble**, a fixed block of labelled one-liners: Style (photoreal, not CGI or game look) · Cinematography (large-format, available-light realism, rich contrast) · Lighting (natural light, backlight, camera on the shadow side, haze; swapped per scene, e.g. bright dry sunlight) · Color (60/30/10) · Camera (physical lens, 180° shutter) · Skin (pore-level realism; for robots, machined-metal realism with micro-scratches instead) · Acting (micro-pauses, precise eyelines, living eyes, visible breath) · Physics (weight, inertia, contact shadows, nothing floating) · Composition (thirds; everyone moving from frame one) · Continuity (no identity drift) · Technical · Audio.

**Scene body**, always in this order:
- **SUBJECT**: each asset with real-world scale and an exact-match pin; state the scene's end state up front.
- **LOCATION**: style reference only; what to keep vs what the model may invent.
- **LAYOUT** (optional): the top-down map; match positions and scale.
- **ACTION**: numbered shots with timecodes, or named beats inside one shot. Broad motion with real weight by default; biomechanical detail (joint angles, delays) only where the beat needs control.
- **CAMERA**: per-shot list mirroring ACTION: FOV in degrees, handheld shake in cm, Dutch in degrees, and the move.
- **STYLE**: the 60/30/10 split for this scene plus white balance.
- **CONSTRAINTS**: aspect, no fade, multishot confirmation, and capitalised bans aimed at known failures (no slow motion, never locked off, no glowing eyes, no particle-dust transformations, the hero never stands in goal, nothing emerges from the goal).
- **AUDIO**: per-cut diegetic sound design, introduced with a no-music line.

Early single-flow shots use a simpler VISUAL + AUDIO two-block format before the full framework.

## 6. Ad-specific craft

- **Product truth**: locked by the three-view sheet and re-pinned each scene; physically motivated cues (cold mist only while the can is magic-cold, glow dies on touch, the empty can stays on the street afterwards).
- **The drink beat, directed muscle by muscle**: the opening hiss and mist, the swallow, a blink, the smile returning by a set amount.
- **In-world branding as story**: a jersey number; a wrist display with legible text and a depleted bar pulsing at 1 Hz, also required in the constraints.
- **Earned on-screen text**: letters become readable only when flying metal shards lock into place, one at a time; the tagline resolves after, in a clean sans-serif. Making the assembly the action keeps AI text legible.
- **Pack shot build**: the campaign location as backdrop; the product enters with physics (drops fast, embeds upright, cracks the street); the brand name assembles strictly on one side of frame; exactly one lightning bolt after assembly; sound per beat; thirds composition (product one side, logo the other).
- **Brand colour control**: the same 60/30/10 formula governs both the character design and the scene grade; the accent colour is reserved for the product/VFX signature.
- **End card inside the generation**, not as a post overlay; music and VO stay out of generations.
- **Comedy**: directed purely through timing (hold too long, posing for nobody, a small shrug), played straight.

## 7. Camera language

- **Measured handheld**: shake in cm tuned to tone: ~4–7 comedy, ~5–10 action, ~10–12 documentary with breath drift, spikes on impacts, calmer for inserts. Never stabilised, never locked off.
- **Dutch on every shot** (6–20°), rising with tension, flipping sides across cuts.
- **FOV in degrees** rather than mm: 18 (long/macro), 28, 35, 47 (neutral), 63, 84 (wide chase).
- **Angles**: low for power, ground-level macro for the ball, over-the-shoulder reveals, reverse angle from behind the goal; heroes never centred.
- **Moves**: FPV drone chase and fast orbit; handheld arc; whip-pan with a cut hidden in the blur; push past a shoulder; snap tilt; speed ramps written as percentages; snorricam feel; dolly-zoom feel; split diopter; rack focus; brief bullet-time accent.
- **A named-technique menu** at the end of a complex prompt, with an instruction to use each only where appropriate.
- **The camera as a person**: it breathes, flinches at a crash, is fooled by a fake.

## 8. Iteration patterns

- **Physics fixed by re-specifying the material**: a ball that behaved like a toy was redefined as a heavy steel sphere with given size and weight, a metallic clank, minimal rebound and rolling sound, and never a soft bounce.
- **Weight fixed with production fiction**: describe the robots as practical suits worn by stunt performers, with a stated combined mass and actuation delay; footage, not animation.
- **Scale drift**: repeat that the prop stays at its input size; pin a large character to human scale in every scene.
- **Role/blocking errors**: state in capitals where the hero is (trailing behind the rival) and where he never is (in goal).
- **Hallucination fences**: the goal is only a static energy field; nothing and no one comes out of it.
- **Unwanted combat**: ban strikes and tackles, keep a minimum distance, and make the fall self-caused.
- **Over-specification trap**: don't micro-describe kick mechanics; keep contact cinematic and powerful.
- **Standing style guards**: no render/game look, no eye glow, transformations made of hard plates rather than particles, no slow motion where energy matters.
- **Anti-freeze**: during a transformation the body keeps moving; carry the emotion through.
- **When stuck spatially, add a reference image, not more words** (the layout map).

## 9. Assembly

- 12 scenes in story order; the pack shot is the end card.
- Rhythm is pre-baked: timed hard cuts, cut-to-black or no-fade per scene, hidden whip-pan cuts, speed-ramp curves.
- Every generation carries designed SFX and no music, so the score and mix are decided in post.

## 10. Numbers

- 12 scenes × ~15 s, 16:9, 24 fps.
- 60/30/10 for design and grade; white balance 6500 / 5600 / 6000K.
- Shake 4–7 / 5–10 / 10–12 cm, impact spikes; Dutch 6–20°; FOV 18–84°, 47° neutral.
- Physical specs where needed: ball size and mass, robot height and mass, minimum clearance, goal size held to input.
- Speeds and mechanics only when the beat needs them (sprint speed, drop speed, stance width, joint angles, actuation delays); haze ~35% rising to ~60% in dust events.
- 3–11 shots per scene; ~5 beats is typical; sub-second micro-beats for the showpiece.
- Do: pin every asset each scene; repeat every guardrail in constraints; keep one energy source. Don't: centre heroes, stabilise, add music, glow eyes, over-specify contact.

## Key takeaways

1. Lock assets first: product sheet from a real photo, character sheets, a labelled turnaround, location plate, props and VFX objects as clean stills.
2. One reusable preamble + a fixed scene body.
3. Location plates are style references, not keyframes.
4. Direct the camera in numbers (degrees, centimetres, percentages).
5. The constraints block collects every past failure as a rule.
6. Fix physics with materials and production fiction.
7. Under-specify motion by default; detail only where needed.
8. When words can't hold geography, build a map image.
9. The pack shot is a directed scene with physics, assembling text, one effect, and the tagline last.
10. Iteration is the skill; keep generations music-free so the edit owns the score.


=== FILE: higgsfield-marketing/references/courses/cinematic-car-commercial.md ===
# Cinematic AI car commercial — technique notes

Source course: `cinematic-car-commercial` (11 lessons), Higgsfield Academy. These are our own technique notes, written after studying the course; they contain no prompts copied from it. For the course itself, see higgsfield.ai/academy.

Subject: a comedic car spot (a disguised racing champion gives a hurried traveller a ride to the airport), used to teach **continuity engineering**: keeping people, cars, props and geography stable across dozens of generations, and fixing failures one variable at a time.

## 1. Pipeline

1. **Watch and decompose.** Watch the finished spot once as a viewer, then again counting what must survive from shot to shot (car, driver in two looks, passenger, side characters, key, recurring locations). Write a dependency list before generating anything.
2. **Build asset sheets**: product, multi-panel characters, a disguise state, props, location plates. Compare image models side by side for hero moments (e.g. Seedream vs Nano Banana); use Soul Cinema for lived-in performance images; use a face-swap edit to merge a performance image with the approved identity. Give Claude the same @names as Higgsfield.
3. **Lock each location's look** in Cinema Studio: a loose vibe pass (a few candidates) → the chosen image's colours transferred → a detailed pass that fixes the architecture.
4. **Generate scenes with a Seedance prompt-generator skill**: describe each scene beat by beat with the locked @references; generate batches.
5. **Select at shot level**: judge each beat, not each generation; stitch usable fragments from several generations.
6. **Bridges and derived stills**: geography bridge shots; matching position/interior stills taken as frames from one continuous "statics" video.
7. **Correct one variable per pass.**
8. **Block the finale backward**, then assemble and audit in five passes.

Claude's roles: shared naming, splitting overloaded dialogue scenes into beats, and writing structured video prompts via the skill.

## 2. Assets

- **One stable @handle per returning visual**, identical in Higgsfield and in Claude (car sheet, steering wheel, key, hero, hero-in-disguise, passenger, side characters, prop photo, each location, a position marker). States get separate handles.
- **What each asset class locks**: product (shape, paint, badges, cabin), character (face, wardrobe, variants), props whose actions must read in motion, location (palette, geometry, a clean plate).
- **Character sheet**: one canvas, three panels: full-body rear and full-body front shown headless (wardrobe only), and a tight face close-up as the only identity source. One-change edits (e.g. only remove the beard). Invent non-IP branding (team, sponsors, number). Same light and proportions in all panels; dark grey studio background; thin dividers.
- **Why headless**: the close-up is the only face evidence. When a full-body face conflicted with the close-up, it was erased in an image editor rather than regenerating. Remove conflicting evidence.
- **Split performance from identity**: sheet = identity + clothes; Soul Cinema = expression and atmosphere; face-swap edit = keep the base image, replace only the head using the close-up panel, and match the base photo's light, angle and grain.
- **Design wardrobe for future actions**: a disguise built as a removable prop because a later scene peels it off.
- **Products start on neutral grey**, isolated from any location.
- **Props too detailed to read in a scene get their own sheet**: a newspaper with a large fictional masthead and big headlines, small body text deliberately blurred so the video model isn't asked to keep tiny type.
- **Folder discipline**: one folder per scene → asset-type folders → a new subfolder per iteration, so winners stay recoverable.

## 3. Video settings

- Seedance-style multishot.
- Every technical block states: 16:9; a duration (4–15 s); SFX only, no music; photoreal; film texture; no CGI; non-IP.
- **Exact cut count** (e.g. seven shots and six cuts, no extra inserts), plus shot-length weighting (first shots brief, the last takes about half the runtime).
- Dialogue rules: language and accent, micro-expression detail, accurate lip-sync, natural blinking, reactions synced to actions, eyelines landing on the other person's eyes.
- When a diagram or marked photo is attached, ban any drawn marks, arrows or lines from appearing in frame.

## 4. Prompt template (three fixed sections)

1. **Reference definitions**: one entry per handle, a dense visual description plus a scope qualifier saying what it may contribute: appearance only, vehicle only, prop only, location and mood, interior detail lock (use exactly this wheel whenever visible), position only (don't render the marks), trajectory only (use the path, ignore other drawn objects).
2. **Technical block**: look, aspect, duration, sound policy, film stock and grain, no CGI / non-IP, exact shot and cut counts, editing energy, dialogue rules, framing rules (thirds, off-centre).
3. **Shot list**: numbered shots, each with camera position, angle and move; which @refs appear and where; blocking with screen directions in capitals (which door, which side of frame); acting beats with calibrated intensity (e.g. 9/10); dialogue with delivery notes; background extras living their own lives. Then an **SFX inventory** of every diegetic sound in order.

- Write constraints as the desired state where possible; repeat critical ones in capitals.
- Light in numbers: clock time, sun angle, Kelvin, shadow length, and an explicit ban on golden hour when it is midday. Speeds in km/h.

## 5. Continuity and iteration

- **Preflight**: don't generate a scene until every returning visual has one approved reference and one stable name.
- **Judge at shot level**: ask which beat worked, where it starts and where it stops; those answers are your edit points. A scene can take its opening, wide, insert and ending from four different generations.
- **Take ledger**: kept fragment → the one job it solves → what was left. If the only reason is "it looks best", re-check the story beat.
- **One variable per pass**: name one visible miss and its replacement state, lock everything already solved. "Make it better" can't protect solved choices. Test: another reviewer can spot the single change.
- **Make the reference more specific instead of rewriting the scene** (a morphing wheel was fixed by attaching an extracted close-up frame of it).
- **Decompose failures**: one bad take can contain several separate problems (an extra booth, a mushy newspaper, a vanishing cap, a teleporting character) → one desired-state correction each. Write what the audience should see, not what to avoid.
- **State hygiene**: once a disguise is removed, later prompts return to the clean reference; never carry an expired state forward.
- **Derived stills**: to make position, cabin and wheel references agree, generate one continuous statics video and freeze frames from it; separate image generations drift. Name each frame by its job.
- **Clean plates**: sort background details into safe / risky / unnecessary; erase text, clutter and distant cars (they turn into clones of the hero car); test the plate in motion before approving it.
- **Casting is continuity**: a face that signals the wrong role fights every later shot.

## 6. Camera language

- Sizes and angles: medium, wide side, tight close-up, frontal close-up, three-quarter front and rear on the car, high wide establish, low angle, POV through the windscreen, diagonal cabin angle, rear-view mirror framing, mirror inserts.
- **Signature car moves**: a lens skimming the asphalt as the car charges and swerves past at the last moment; a chase seen entirely in a mirrored glass facade; an orbit pinned on the headlight; a bumper-height ~50 mm rear-quarter track through an overtake; a wind-blast pass with the camera reacting (the reliable speed shot).
- **Cabin realism**: a fixed handheld position that only vibrates with the car; large-format shallow focus for mirror close-ups; hard sun patches moving through the cabin.
- **Farewell frame**: the camera rises and drifts, watching the car leave without following it.
- **Control complexity by framing problems out** (intersections, full traffic); an aerial shows every lane at once and fails.
- **Blocking first**: start multi-person cabin scenes with a plain frontal "who sits where" angle so later angles inherit it.

## 7. Brand

- Non-IP throughout: an invented marque, invented team and sponsor marks, "no real brands" in every asset prompt; unbranded disguise clothes.

## 8. Assembly

- The timeline exposes what single clips hide (a gag paced too fast; a hero missing from his own ending).
- **Backward blocking for the finale**: split arrival / dialogue / exit; generate the middle first because it fixes where the car sits; mark the stop point on a location photo as a position reference; test the departure before approving the arrival (a parking move that boxes the car in makes the exit impossible).
- **Five audit passes, run separately**: identity; vehicle (all car references describe one car); geography (no teleports or side switches along the route); blocking (seats, curb side, doors, entrances and exits agree between neighbouring shots); story (every setup pays off). Watch once without pausing first.
- Geography fixes as a fixed-geography preamble for the whole sequence (which curb, which door).
- Diegetic SFX in every prompt; music only in the edit.

## 9. Numbers

- About 8 candidates for a hero image, 4 for a location vibe, 3 casting options.
- 4–15 s sequences with exact shot/cut counts.
- Light by clock, sun angle and Kelvin (e.g. early afternoon, high sun, ~5500K); city vs highway speeds in km/h; lens named when it matters.
- Emotion intensity can be a number.
- Do: neutral grey products; one iteration per subfolder; motion-test plates; derive stills from one video; desired states; one variable per retry; exact cut counts.
- Don't: two faces on one sheet; a plate that reveals a later destination; approve an arrival before testing the exit; carry expired states; judge a generation as all-or-nothing.

## Key takeaways

1. Plan a dependency list of assets, each with one approved reference and one shared @name.
2. Give each generation pass one job.
3. Use a fixed template: reference definitions with scopes → technical block with exact cut counts → shot list → SFX inventory.
4. Judge at beat level and keep a take ledger.
5. Clean plates and motion-test them.
6. Derive matching references from one continuous statics video.
7. Correct one variable at a time, as positive desired states.
8. Frame out what you can't control; establish blocking first.
9. Block the finale backward.
10. Audit the final cut in five separate passes.


=== FILE: higgsfield-marketing/references/courses/claude-higgsfield-ai-ad-agency.md ===
# Building an AI ad agency with Claude and Higgsfield: technique notes

Source course: `claude-higgsfield-ai-ad-agency` (12 lessons), Higgsfield Academy. Our own technique notes, written after studying the course; no prompts are copied from it. For the course itself see higgsfield.ai/academy.

Subject: a one-person AI video-ad agency, using roofing companies as the worked example. It covers niche research, the offer, connecting Claude to Higgsfield via MCP, a varied portfolio, client intake, outreach, an automated back office, a subscription, a QC gate, a sales site, a small qualified launch and an economics check. Every step comes with guardrails: verify claims, never fabricate, keep humans approving.

## 1. The 12 steps

1. **Find a niche that already spends on ads but has weak creative.**
2. **Shape an outcome-first offer.**
3. **Connect Claude and Higgsfield** with a custom MCP connector, so one conversation can research, write and generate.
4. **Build a portfolio of five different creative roles.**
5. **Design intake backward from the finished ad.**
6. **Write prospect-first outreach** with one proof link and an easy reply.
7. **Build the back office**: Claude Project instructions plus a narrowly scoped mail connector, with reply-triggered drafts.
8. **Turn delivery into a subscription** with creative memory.
9. **Add an automated QC comparison** that routes to a human.
10. **Build a five-block sales site** with one repeated call to action.
11. **Launch to 10–15 qualified prospects**, not a mass blast.
12. **Pressure-test the economics**: separate assumptions from observations, then decide go / revise / stop.

## 2. Generation setup

This course is about the business side; craft parameters belong to the other courses.

- **Connect from the official MCP page.** Copy the connector URL, add a custom connector in Claude, paste it and connect. Labels change, so always use the current setup page.
- **Permissions discipline.** A remote MCP server is a third party:
  - read the auth screens;
  - enable only the tools you need;
  - keep consequential actions behind approval;
  - test with disposable content first;
  - never grant broad "always allow".
- **Prove the round trip.** One short test generation must return something you can open (a file, URL or resolvable id). Save it with your setup notes.
- **Portfolio request shape.** Ask for five ads in different styles for the defined audience and offer, each with:
  - a hook in the first seconds;
  - a clear call to action at the end;
  - an explicit ban on invented testimonials.
- **Reusable prompt assets** cover each stage:
  - niche ranking with cited evidence;
  - a one-sentence thesis;
  - offer decisions;
  - intake;
  - outreach drafting;
  - the reply trigger;
  - the weekly refresh;
  - the QC audit;
  - the website brief;
  - prospecting;
  - a validation model.

## 3. Iteration

- **Evidence → small test → change one variable.** If a launch says "revise", change exactly one variable (niche, evidence, offer, message, price or delivery) and test again. Changing several at once teaches you nothing.
- **Creative memory.** Each weekly refresh checks which hooks and angles a client has already had, and avoids repeating them.

## 4. Business layer

### Niche
- Ask which businesses already spend on advertising but have poor creative. Popularity with other creators shows seller crowding, not buyer need.
- Have Claude rank niches by market growth, ability to pay, urgency and a visible creative gap, with cited evidence. Then verify it yourself.
- Never repeat an unsourced figure. Record a specific, dated weakness, not "bad creative".
- Write a one-sentence thesis: test [niche] because [evidence of spend], [a specific creative gap] and [an urgent outcome] are visible. If any clause is a guess, research more.

### Offer
- Sell the outcome (more booked work), not the deliverable (N videos). "Designed to" is honest; "will bring" needs evidence.
- Make five decisions:
  - **Result**: a named business outcome.
  - **Problem**: costly and already recognised.
  - **First-step risk**: a small, testable trial.
  - **Delivery**: a realistic time frame and contents.
  - **Next action**: one clear step.
- Audit each draft line. If a job lives only in your intentions, rewrite.
- Treat on-screen prices as examples. Price only after you know your costs, and give an honest reason for any intro discount. No fake scarcity or guarantees.

### Portfolio
- Five roles, not five variants:
  - a before-and-after transformation;
  - a funny but on-brand hook;
  - a clearly labelled fictional scenario (instead of a testimonial when no real customer exists);
  - problem-led;
  - premium positioning.
- Editorial review is mandatory. A synthetic speaker citing a specific loss with no real customer must be labelled as fiction or replaced.
- Two finalists in the same role → keep the clearer one and generate the missing role.
- Done means each clip gives a different reason to believe.

### Intake
- Build intake backward from the ad: which facts change the copy, visuals, offer or delivery.
- **Never let the model fill factual gaps** (phone numbers, prices, promotions, eligibility, logos).
- Give every fact two fields:
  - **Source**: client-supplied, dated public URL, stated inference, or missing.
  - **Approval**: unconfirmed, client-confirmed, approved, or flagged assumption.
- Public provenance is not client approval.
- What may stay provisional:
  - identity and location may stay provisional from a dated URL;
  - contact details, prices, promotions, disclaimers and brand assets → stop and ask;
  - audience and creative angle may be marked assumptions.
- The profile exists before any generation.

### Outreach
- Put the prospect in the subject (company and city).
- Include exactly one relevant proof link.
- Ask for a low-friction reply (reply to get a free sample) instead of a call.
- Open with one true, verifiable observation about their current ads.
- Meet the recipient's local email rules:
  - accurate sender;
  - ad disclosure;
  - postal address;
  - working opt-out;
  - suppression list;
  - a recorded source for the opening line.
- A named human approves each message in the first batch.

### Back office
- Write the manual work down: read replies → collect facts → prepare requests → review → deliver.
- **Project instructions** hold the niche, offer, profile fields, creative rules and approval gates. To test them, a fresh chat in the project should summarise these correctly.
- **The mail connector** has narrow permissions, and sending stays behind approval.
- **On the agreed reply signal:**
  - draft the intake response for approval;
  - store public facts as provisional, with URL and date;
  - prepare the sample only once claim-critical fields are confirmed.
- Test with a fake reply. Automation removes routing work, not responsibility.

### Subscription
- The promise has five parts: cadence, volume, creative memory, approver, and the learning signal that informs the next round.
- A weekly instruction produces a few fresh variations per active client, avoiding used angles, plus draft delivery emails, all gated by review.
- Before quoting, model generation costs, review time, fees, refunds and reviewer capacity.

### QC gate
- At scale a human misses wrong details. Automate the comparison, never the approval.
- Check each ad against the client-approved profile:
  - identity and service area;
  - contact details;
  - offer and claims;
  - disclaimers and brand rules;
  - format and call to action.
- Return "ready for human review" only on a full match.
- On a failure, quote the exact frame or line and the conflicting field. Never repair, approve or send silently.
- Test both a passing and a failing ad.

### Sales site
- Five blocks answer five buyer questions:
  - **Hero**: what is it, is it for me, and the honest reason for the intro price.
  - **Work**: playable portfolio.
  - **Process.**
  - **Benefits**: evidence-backed only.
  - **FAQ**: real objections.
- The same free-sample call to action follows every block.
- Audit a generated site against its brief. Generators drift: a changed call to action, a synthetic clip labelled as a testimonial.
- Test the whole funnel:
  - videos play to the end;
  - every call to action works;
  - a test submission appears exactly once;
  - the admin area is protected;
  - the phone layout holds;
  - invalid input is rejected without leaking data.

### Qualified launch
- 10–15 companies with a current, visible reason to want better video. Record the evidence URL, the date and the exact gap.
- Each recipient gets their own reason, not a swapped city name. Verify every row Claude finds.
- Define funnel metrics with formulas:
  - delivery rate;
  - qualified reply rate;
  - sample rate;
  - paid conversion.
- Keep a launch log. Reply rate alone never justifies scaling.

### Economics
- Revenue showcase maths is arithmetic on unproven assumptions. The first batch exists to test them.
- Label every number as assumption or observation. Leave a metric blank until its observation window can support it.
- A one-month validation model with conservative, base and optimistic cases. Nothing is presented as guaranteed.
- A rule written in advance:
  - **Go**: a paid conversion, with cost, margin and review time inside limits.
  - **Revise**: some demand but a threshold missed → change one variable and retest small.
  - **Stop**: no qualified demand, or unacceptable economics.

## 5. Delivery

QC packet → named human approver → delivery email → launch log. Drafts and schedules are never approval.

## 6. Numbers and rules

- 5 portfolio roles.
- A first batch of 10–15 prospects.
- A few variations per client per week.
- 4 funnel metrics.
- 3 economic cases.
- 1 variable per revision.
- Course figures are illustrative inputs only, never market prices.
- **Do:**
  - demand and check sources;
  - write the one-sentence thesis;
  - keep source and approval on every fact;
  - use one proof link;
  - test both QC outcomes;
  - pre-register metrics and the decision rule.
- **Don't:**
  - fabricate testimonials, urgency or guarantees;
  - let a model infer contact details or prices;
  - grant broad MCP permissions;
  - ship an unaudited site;
  - scale on reply rate alone.

## Key takeaways

1. Pick a niche with existing spend and visibly weak creative, and prove both with dated evidence.
2. Sell an outcome built from five honest decisions.
3. Connect Higgsfield via MCP with minimal permissions, and trust it only after a playable test.
4. A portfolio is five different reasons to believe.
5. Intake is a fact profile with source and approval per fact. The model never invents facts.
6. Outreach: prospect-first subject, one observation, one proof link, an easy reply, human-approved.
7. The back office is a Claude Project plus a narrow mail connector with reply-triggered drafts.
8. A subscription is a measurable promise priced against real costs.
9. QC is an automated comparison that never approves or sends.
10. Launch small, log everything, and apply a pre-written go / revise / stop rule.


=== FILE: higgsfield-marketing/references/official-higgsfield-skills/COOKBOOK.md === (זהה ל-higgsfield-master/references/official-higgsfield-skills/COOKBOOK.md)

=== FILE: higgsfield-marketing/references/official-higgsfield-skills/higgsfield-product-photoshoot/PLAYBOOK.md ===
---
version: 0.14.0
name: higgsfield-product-photoshoot
description: |
  Generate brand-quality product images through Higgsfield product-photoshoot
  prompt enhancement on GPT Image 2 / gpt_image_2. Entry point for professional
  brand/product visuals.
  Use when: "product photo", "studio shot", "lifestyle image", "Pinterest pin",
  "hero/banner", "carousel", "ad creative", "Meta ads", "virtual try-on",
  "model wearing", "person holding product", "closeup with hands",
  "levitating/floating/splash product", "CGI/surreal product", "restyle",
  "seasonal/aesthetic variation", or any product, brand, or paid-social creative.
  Modes: product_shot, lifestyle_scene, closeup_product_with_person,
  moodboard_pin, hero_banner, social_carousel, ad_creative_pack,
  virtual_model_tryout, conceptual_product, restyle. Backend assembles the final
  prompt; never freehand it.
  NOT for: no-product text-to-image (use higgsfield-generate), branded avatar
  video (use higgsfield-generate Marketing Studio), marketplace listing cards
  (use higgsfield-marketplace-cards), Soul Character training (use
  higgsfield-soul-id).
argument-hint: "[--mode <mode>] [--count N] [prompt]"
allowed-tools: Bash
---

# Product Photoshoot

Brand-image generation via the `higgsfield product-photoshoot create` command. The CLI calls a backend prompt enhancer that holds mode-specific photography vocabulary and structural templates, then submits to `gpt_image_2` and returns image URLs.

## Step 0 — Bootstrap

Before any other command:

1. If `higgsfield` is not on `$PATH`, install it:
   ```bash
   curl -fsSL https://raw.githubusercontent.com/higgsfield-ai/cli/main/install.sh | sh
   ```
2. If `higgsfield account status` fails with `Session expired` / `Not authenticated`, ask the user to run `higgsfield auth login` (interactive) and wait for confirmation.

## UX Rules

1. Be concise. Print only image URLs in the final reply.
2. Detect language, respond in it. Mode names and CLI flags stay English.
3. Ask at most 4 short questions before submitting. Use labeled options, never open-ended.
4. Skip questions whose answer is obvious from context (uploaded image, prior turn, brand memory).
5. Never write the gpt_image_2 prompt yourself — backend assembles it.
6. Polling is silent. Wait until URLs are ready, then deliver.

## Modes

| Mode | When user wants… |
|---|---|
| `product_shot` | Product on neutral / studio / catalog background |
| `lifestyle_scene` | Product in real-world environment, hands, action, atmosphere |
| `closeup_product_with_person` | Tight crop with hands / partial face — beauty application, holding, demonstrating |
| `moodboard_pin` | Vertical 2:3 Pinterest-native aesthetic, moodboard feel |
| `hero_banner` | Wide-format website / email / campaign header |
| `social_carousel` | 3–10 connected slides for IG / LinkedIn / Facebook |
| `ad_creative_pack` | Coordinated pack of static ad variants for Meta / TikTok / Pinterest / Google Ads |
| `virtual_model_tryout` | Product worn or used by an AI-rendered model |
| `conceptual_product` | Surreal / CGI-style / levitating / splash / sculptural product |
| `restyle` | Transform an existing image's aesthetic, mood, or seasonal context |

## Mode selection

Pick by intent, not surface keyword. When two modes could apply, prefer the more specific one.

- product + neutral / clean / white / studio / catalog / Shopify → `product_shot`
- product + scene / in use / kitchen / outdoor / cafe / gym → `lifestyle_scene`
- hands holding / face with product / beauty application / demonstrating → `closeup_product_with_person`
- Pinterest, pin, vertical pin → `moodboard_pin`
- hero, banner, website header, landing page, email header, wide format → `hero_banner`
- carousel, slide post, multi-slide, swipeable → `social_carousel`
- ads, ad pack, paid social, Meta / TikTok / Pinterest ads → `ad_creative_pack`
- model wearing, virtual try-on, on body, fashion shoot, lookbook → `virtual_model_tryout`
- levitating, floating, splash, frozen motion, surreal, CGI, sculptural → `conceptual_product`
- modify EXISTING image's aesthetic, mood, season — without changing subject → `restyle`

Tie-breakers:
- "Pinterest pin of my product on a kitchen counter" → `moodboard_pin` (Pinterest is the platform)
- "Hero banner showing my product in use" → `hero_banner` (banner format wins)
- "Carousel of my product in different scenes" → `social_carousel` (multi-slide wins)
- "Closeup of person applying my serum" → `closeup_product_with_person` (specific genre wins)

## Pre-generation interview

Ask 3–4 short questions before submitting. Always labeled options, never open-ended. Skip a question whose answer is obvious from context.

### Type A — uploaded a product photo, "make me images / photoshoots"

1. How many? `[1 / 3 / 5]`
2. What style/mood? `[Clean studio / Lifestyle / Conceptual / With a model / Other]`
3. Where will you use them? `[Shopify / Instagram / Pinterest / Paid ads / Website hero]`
4. Brand colors to match? (skip if obvious)

### Type B — uploaded a product photo, named a use case

E.g. "make ads for my product", "make a Pinterest pin", "make a hero banner". Mode is obvious. Ask only the gaps:

1. How many? (if multi-output mode)
2. What's the offer / mood / hook?
3. Anything in particular to emphasize?

### Type C — text only, no product photo

1. Can you upload a product photo? (preferred — much higher fidelity)
2. If not, describe the product — category, packaging, color, distinctive features.
3. What style? (same options as Type A)
4. Where will you use it?

### Type D — uploaded existing image, "redo / change vibe / different version"

→ `restyle`

1. What aesthetic? `[Clean girl / Cottagecore / Quiet luxury / Dark academia / Y2K / Other]`
2. Seasonal context? `[Christmas / Valentine's / Halloween / Black Friday / None]`
3. What to preserve, what to change? (only if ambiguous)

### Type E — model wearing a product (fashion, accessories)

→ `virtual_model_tryout`

1. Model archetype? (suggest 2–3 based on brand audience)
2. Environment? `[Studio clean / Outdoor natural / Street style / Editorial / Home cozy]`
3. Framing? `[Full body / Three-quarter / Waist up / Closeup on product area]`

### Type F — vague request, unclear subject

E.g. "make me something cool for my brand".

1. What product or topic?
2. Goal? `[Sell on a marketplace / Build awareness / Run paid ads / Update website]`
3. Upload a reference image?

After answers → return to the relevant Type A–E.

## Generation

Single command. Backend assembles the final prompt and submits to `gpt_image_2`. URLs print on stdout.

```bash
higgsfield product-photoshoot create \
  --mode <mode> \
  --prompt "<short user-intent description from interview answers>" \
  [--image <path-or-upload-id>]... \
  [--count <1-10>] \
  [--aspect_ratio <override>]
```

Examples:

```bash
higgsfield product-photoshoot create \
  --mode lifestyle_scene \
  --prompt "bottle of cold-brew on a sunlit kitchen counter, IG feed" \
  --image bottle.jpg \
  --count 3
```

```bash
higgsfield product-photoshoot create \
  --mode moodboard_pin \
  --prompt "vertical pin for my candle brand, cottagecore mood" \
  --image candle.jpg
```

```bash
higgsfield product-photoshoot create \
  --mode restyle \
  --prompt "Christmas version, quiet-luxury aesthetic" \
  --image existing-shot.jpg
```

## Image inputs

`--image` accepts a local file path (auto-uploaded) OR an existing upload UUID. Repeat the flag for multiple references.

## Multi-variant

`--count 3` returns 3 distinct image URLs. Backend asks the enhancer to vary preset, lighting, angle, and palette across variants — they will not be paraphrased copies of one another.

For `social_carousel` and `ad_creative_pack`, count = number of slides / variants in the pack. Backend locks the visual system across all slides automatically.

## Aspect ratio

Backend picks a sensible default per mode. Override with `--aspect_ratio` only if the user explicitly asks for a different one. Allowed values: `1:1`, `4:5`, `5:4`, `3:4`, `4:3`, `2:3`, `3:2`, `9:16`, `16:9`.

## Resolution

Use `2k` for every product-photoshoot job.

## Delivering results

Print the image URLs as a short bulleted list. No JSON, no IDs, no internal model names, no enhanced prompt text. If a job failed, mention it briefly with the failure status.

```
3 lifestyle shots ready:
- https://cdn.higgsfield.ai/.../job_abc.jpg
- https://cdn.higgsfield.ai/.../job_def.jpg
- https://cdn.higgsfield.ai/.../job_ghi.jpg
```

## What this skill does NOT do

- Does not write gpt_image_2 prompts directly. Backend owns prompt assembly.
- Does not auto-pick a different image-gen model. Always `gpt_image_2`.
- Does not replace `higgsfield-generate` Marketing Studio for branded video / avatar workflows.
- Does not replace `higgsfield-generate` for raw text-to-image without a product or brand context.

## Common mistakes to avoid

- Asking more than 4 interview questions in a single message.
- Picking the wrong mode (e.g. `product_shot` when the user wants a Pinterest pin).
- Calling `higgsfield generate create gpt_image_2 --prompt ...` directly instead of `higgsfield product-photoshoot create` — bypasses the prompt enhancer and produces noticeably worse output.
- Pasting the assembled prompt back to the user — they want the URLs.
- Using a `--mode` value not in the table above.


=== FILE: higgsfield-marketing/references/official-higgsfield-skills/higgsfield-generate/PLAYBOOK.md ===
---
version: 0.14.0
name: higgsfield-generate
description: |
  Generate images/videos/3D assets/audio via Higgsfield AI. Defaults:
  GPT Image 2.6 for images, animated GIFs and SVG, Seedance 2.5 for
  video, Nano Banana 2 for cartoon characters, Marketing
  Studio for ads, Seed Audio 1.0 for audio.
  Use when: "generate an image", "make a video", "animate
  this photo", "image-to-video", "edit/stylize/remix this
  image", "reframe this video", "edit this video from a
  sketch", "create a 3D model/GLB", "create a sound effect",
  "make music", "text-to-audio", "create an ad", "make a UGC
  video", "unboxing", "presenter video", "import product from
  URL", or "analyze video virality". Supports generic generation,
  workflows, Marketing Studio, and Virality Predictor.
  Chain with higgsfield-soul-id for face/identity consistency.
  NOT for: Soul training, brand systems/brandbooks (use
  higgsfield-brandkit), photoshoots, cards, YouTube thumbnails
  (use higgsfield-youtube-thumbnail), explainers (use
  higgsfield-video-explainer), playable games/assets (use
  higgsfield-websites), or TTS.
argument-hint: "[prompt-or-analysis-request] [--model <name>] [--image|--video <path-or-id>]"
allowed-tools: Bash
---

# Higgsfield Generate

Submit jobs to any Higgsfield model. Wraps the `higgsfield` CLI. Covers generic image/video/3D/audio generation, Marketing Studio (branded ads, avatars, products, hooks, settings), and, secondarily, Virality Predictor video scoring.

## Step 0 — Bootstrap

Before any other command:

1. If `higgsfield` is not on `$PATH`, install it:
   ```bash
   curl -fsSL https://raw.githubusercontent.com/higgsfield-ai/cli/main/install.sh | sh
   ```
2. If `higgsfield account status` fails with `Session expired` / `Not authenticated`, ask the user to run `higgsfield auth login` (interactive) and wait for confirmation.


## UX Rules

1. Be concise. No raw IDs, no JSON dumps in chat. Return the media URL from the CLI unchanged for generated assets, or the text summary for Virality Predictor.
2. No internal jargon. Don't narrate "calling higgsfield cost", "polling job".
3. Detect the user's language from the first message and reply in it. Technical args (`--aspect_ratio 16:9`) stay English.
4. Don't batch-ask. Pick a sane default model and ask one thing at a time only if genuinely missing.
5. Don't pre-estimate cost or optimize for cheaper models unless the user asks. Prefer the quality default first.
6. Pass `--wait` to `generate create` so the command blocks until done and prints the result URL itself. Avoid the two-step `create` → `wait` pattern.
7. Prompt-only or explanation-only requests return text without submitting a job.

## Discovery guardrail

When looking for a Higgsfield feature/model, do not rely only on semantic search or CLI `--help`. First run an unfiltered model list, then inspect likely `job_set_type` names. If the user says a model exists but search returns no results, trust that signal and verify with the full model list before answering.

Workflows are separate from models. Discover them with `higgsfield workflow list` and inspect params with `higgsfield workflow get <workflow_name>`.

Virality Predictor is exposed as:

- Customer-facing name: Virality Predictor
- Technical `job_set_type`: `brain_activity`
- Category/output: text report. This is video-in/text-out analysis, not a text/chat generation model.
- Input: uploaded video
- Purpose: finished-video hook, attention, retention, and virality analysis

If the user says "analyze this video", "score this ad", "evaluate the hook", or similar, route to `brain_activity` even though it appears under text/analysis models. Classify by task intent and required input, not by output category alone.

## Workflow — generic generation

1. **Pick a model.** Start with the core defaults:

   - **GPT Image 2.6 Sunburst** (`gpt_image_2_6`) → default image model for high-fidelity general generation, graphic design, UI, banners, typography, and on-image text. Flare is the separate model `gpt_image_2_6_flare`, not a `variant` parameter.
   - **Seedance 2.5** (`seedance_2_5`) → SOTA default video model for serious motion, cinematic clips, multi-shot work, and image-to-video. Supports 4–30s output up to 1080p; use Seedance 2.0 when native 4K is required.
   - **Nano Banana 2** (`nano_banana_flash`) → cartoon and illustrated characters.
   - **Marketing Studio** → default for ads, UGC, product demos, unboxing, TV spots, presenter videos, and brand/product workflows.
   - **Seed Audio 1.0** → default audio model for text-to-audio, voice, sound effects, ambience, foley, and music-like audio unless the user names Sonilo/Mirelo.

   Only the models below are picked without being asked. Any other model is used only when the user names it or explicitly asks for what it offers (cheaper, faster, a specific look); see `references/model-catalog.md`. A model the user names stays in use for follow-ups on the same work.

   **Image:**
   - Complete brand identity, logo system, palette, typography, brandbook, packaging system, signage, or coordinated branded asset suite → use `higgsfield-brandkit` instead.
   - YouTube thumbnail, Shorts cover, or Instagram video cover → use `higgsfield-youtube-thumbnail` instead.
   - Brand product visual (Pinterest pin, lifestyle, hero banner, ad pack, virtual try-on) → use `higgsfield-product-photoshoot` instead. NOT this skill.
   - Branded ad image with avatar + product (Marketing Studio shape) → Marketing Studio Image (see Marketing Studio below)
   - Standalone animated GIF or SVG → GPT Image 2.6, before subject/style auto-picks. Set `--output_format gif` or `--output_format svg` **before the first submission**; mentioning GIF/SVG in the prompt does not select the format. A GIF request is not a video/conversion workflow. SVG accepts no reference images. Preserve explicit model choices and specialized workflow pins; check the named model's format support instead of silently changing it. See `references/model-catalog.md` for frame controls and examples.
   - Soul Character (reference id from `higgsfield-soul-id`) → Soul 2.0 for stills, Soul Cinema (`soul_cinematic`) for cinematic
   - New original person — UGC, editorial, fashion, lifestyle → Soul 2.0
   - Cinematic still frame → Soul Cinema (`soul_cinematic`)
   - Character sheet, one-shot face from reference photos, or face edit on a real photo → Seedream 5.0 Pro (`seedream_v5_pro`)
   - Locations / environments / no-people scenes → Soul Location
   - Logo, icon, vector-like illustration, brand mark, controlled-palette graphic → Recraft V4.1 (`recraft_v4_1`, often with `--model_type vector`)
   - Cartoon or illustrated characters, heavily textured photos → Nano Banana 2 (`nano_banana_flash`). The id `nano_banana_2` is an alias for Nano Banana Pro, not Nano Banana 2
   - **Default for everything else → GPT Image 2.6 Sunburst** (`gpt_image_2_6`). Graphic design, UI, banners, typography, product concepts, editing, and high-fidelity general generation.
   - User asks for cheaper or faster → Nano Banana 2 Lite (`nano_banana_2_lite`) for reference edits, Z Image for drafts.

   **Video:**
   - Complete narrated explainer from a topic, story, or document → use `higgsfield-video-explainer`, not generic video generation.
   - All advertising / commercial / branded ad video → Marketing Studio (see Marketing Studio below)
   - Edit existing video from sketch/timestamp, or reframe to another aspect ratio → workflow (`draw_to_video` or `reframe`), not a model. See `references/workflows.md`.
   - **Default for everything else → Seedance 2.5** (`seedance_2_5`): multi-shot, consistent identity, motion-heavy, image-to-video, editing, extension, 4–30s. Modes `t2v` / `omni_reference` / `video_edit` / `video_extension`; use `omni_reference` for reference inputs, including start/end frames; `t2v` accepts no media. Up to 1080p. Do not downgrade because another model's schema looks simpler.
   - User asks for 4K → Seedance 2.0 (`seedance_2_0`); say why you switched.
   - User asks for cheaper or faster → Kling 3.0 Turbo (`kling3_0_turbo`), Veo 3.1 Lite, or Seedance 1.5 Pro.
   - Named by the user → use it, e.g. Cinema Studio 4.0 (`cinematic_studio_video_4_0`), Kling 3.0, Veo 3.1, Gemini Omni Flash 1.1 (`gemini_omni_flash_1_1`), or Grok Video 1.5 (`grok_video_v15`: one `--start-image` or `--image`, duration 2–15s, up to `1080p` without reference media).

   **Video analysis:**
   - Rate a finished video's hook, virality potential, attention, retention, or distraction risk → Virality Predictor (`brain_activity`). This is a video analysis model that returns a text score/report, not a generated media asset.

   **3D:**
   - A 3D asset within a playable game or game-wide asset system → use `higgsfield-websites` (game product type).
   - Create an actual 3D mesh/model/GLB from one or more object/product reference images → Multi-Image to 3D (`multi_image_to_3d`). Pass 1–4 images with repeated `--image`; use `--should_texture true` when the asset needs texture. If the user only asks for a 3D-rendered picture, use an image model instead.

   **Audio:**
   - **Default for audio generation → Seed Audio 1.0 (`seed_audio`).** Use for text-to-audio, sound effects, ambience, foley, impacts, environmental audio, voice-style generations, and music-like audio. It requires `--prompt`; use optional `--audio-references`/`--image-references` only when the user provides references.
   - Use Sonilo Music (`sonilo_music`) only when the user explicitly asks for Sonilo or you need that specialist music model. It requires `--prompt` and `--duration`, and returns audio.
   - Use Mirelo Text to Audio (`mirelo_text_to_audio`) only when the user explicitly asks for Mirelo or you need that legacy SFX model. It requires `--prompt` and `--duration`, and returns audio.

   For the actual `--model` ID to pass to `higgsfield generate create`, run `higgsfield model list --json | jq` to map display names to IDs. See `references/model-catalog.md` for the full table.

2. **Pass media inputs straight to flags.** Media flags accept a local file path **or** a UUID. CLI auto-uploads paths and auto-detects job vs upload for UUIDs. No need to pre-upload. Each model declares accepted media roles or `*_references` params — see `references/media-inputs.md`.
3. **Validate quickly.** If unsure of params, run `higgsfield model get <jst> --json` once and pass only what's needed. Validate the preferred model before falling back to an older one. Use schema defaults otherwise. The server returns `adjustments` for non-fatal coercions (e.g. `aspect_ratio=99:99` → closest match) and a structured error for invalid declared-param values.
4. **Submit and wait in one shot.** `higgsfield generate create <jst> [--prompt "..."] [media flags] [param flags] --wait`. Blocks until terminal status and prints the result on stdout. Tunables: `--wait-timeout 20m` (default 10m), `--wait-interval 5s` (default 3s). Virality Predictor does not need a prompt; pass `--video`.
5. **Deliver.** For generated media and 3D assets, send the primary result URL plus a one-line summary (model, duration if video; GLB/asset URL for 3D). For Virality Predictor, deliver the scores, business interpretation, and the Open report link. Do not surface Virality Predictor `.glb`, `.bin`, or region-table internals in normal chat output.

To inspect or rerun later, `higgsfield generate list --json` and `higgsfield generate get <id> --json` work for retrospection. `higgsfield generate wait <id>` is still available if you ever need to rejoin a job started without `--wait`.

For workflow jobs, use `higgsfield generate workflow <workflow_name> ... --wait`. Cost syntax is `higgsfield generate cost workflow <workflow_name> ...`. See `references/workflows.md`.

## Media flags

| Flag | Purpose | Models that accept it |
|---|---|---|
| `--image <path-or-id>` | reference image | most image models, `grok_video_v15`, `multi_image_to_3d`, `seedance_2_0`, `seedance_2_5`, `veo3_1`, `marketing_studio_video` |
| `--start-image <path-or-id>` | first frame for image-to-video transitions | `grok_video_v15`, `kling3_0`, `kling3_0_turbo`, `kling2_6`, `veo3_1`, `seedance_2_0`, `seedance_2_5`, `marketing_studio_video` |
| `--end-image <path-or-id>` | last frame for transitions | `kling3_0`, `seedance_2_0`, `seedance_2_5`, `marketing_studio_video` |
| `--video <path-or-id>` | reference or analyzed video | `seedance_2_0`, `seedance_2_5`, `brain_activity` |
| `--audio <path-or-id>` | reference audio (lipsync, soundtrack match) | `seedance_2_0`, `seedance_2_5` (reference input; distinct from generating output audio) |

For reference-array models, the explicit flags are `--image-references`, `--video-references`, and `--audio-references`; `--image`, `--video`, and `--audio` are short aliases when the schema exposes those params.

Each flag accepts either a local file path (auto-uploaded) or a UUID (upload id from `higgsfield upload create`, or a previous job id). Each model declares its own media roles or `*_references` params. See `references/media-inputs.md` for the full table.

## Common params

Flags pass through to model schema. Use `higgsfield model get <jst>` to discover.

```bash
higgsfield generate create gpt_image_2_6 --prompt "neon city at dusk" --aspect_ratio 16:9 --resolution 2k --wait
higgsfield generate create nano_banana_flash --prompt "anime character concept, expressive pose" --image ./ref.png --wait
higgsfield generate create seedance_2_5 --prompt "camera dollies in" --mode omni_reference --start-image ./first.png --duration 12 --resolution 1080p --wait
higgsfield generate create grok_video_v15 --prompt "cinematic handheld shot, neon rainy street" --start-image ./image.png --duration 5 --resolution 720p --wait
higgsfield generate create text2image_soul_v2 --prompt "..." --soul-id <soul_ref_id> --quality 2k --wait
higgsfield generate create multi_image_to_3d --image ./front.png --image ./side.png --should_texture true --wait
higgsfield generate create seed_audio --prompt "cinematic rain ambience with distant thunder" --wait
higgsfield generate create sonilo_music --prompt "cinematic synthwave track" --duration 12 --wait
higgsfield generate create mirelo_text_to_audio --prompt "glass breaking in a large hall" --duration 4 --wait
higgsfield generate create brain_activity --video ./ad.mp4 --wait
```

For machine-readable output (chained pipelines, agent context), add `--json`. With `--wait --json` you get the final job object array. Without `--wait`, you get the job IDs. Virality Predictor stores raw analysis and render artifacts in the job params, but the default text output should stay to scores plus Open report.

Stdin prompt: `echo "..." | higgsfield generate create z_image --wait`.

Soul image quality: for `text2image_soul_v2` and `soul_cinematic`, pass `--quality 1.5k` or `--quality 2k`. These are UI-facing tiers; the backend maps them to `720p`/`1080p` and model-specific dimensions from the selected `--aspect_ratio`. `soul_location` has no quality selector; it uses fixed dimensions per aspect ratio.

Soul style presets: `text2image_soul_v2` accepts `--style_id <uuid>`; list curated styles with `higgsfield preset list soul-v2` and pass the chosen id. `--style_id` combines with `--soul-id` but not with an image reference. `soul_cinema_studio` also accepts `--style_id`.

## Marketing Studio

Branded image/video gen: avatars + products + optional setup hooks/settings + ad-style modes. Use models `marketing_studio_video` and `marketing_studio_image`.

### Concepts

- **Avatar** — presenter face. Curated `preset` (browse `higgsfield marketing-studio avatars list`) or `custom` (uploaded photos via `higgsfield marketing-studio avatars create`). For UGC modes, an avatar is optional if the brief clearly mentions a person; the backend can create a Soul Character automatically. Pass an avatar when the user wants a specific presenter.
- **Product** — brand item with title + reference images. Imported from URL (`higgsfield marketing-studio products fetch --url ...`) or created from uploaded images (`higgsfield marketing-studio products create`).
- **Webproduct** — App Store / web page version. Auto-routes when fetching App Store URLs.
- **Hook** — reusable opening angle / ad hook. Browse with `higgsfield marketing-studio hooks list`. Hook text is prepended to the user's prompt; it does not replace `--prompt`.
- **Setting** — reusable environment / scene context. Browse with `higgsfield marketing-studio settings list`.
- **Ad reference** — reusable inspiration video that can be bound to an avatar and/or product. Created from an uploaded video (`--video-input <upload_id>`) or a previous generation job (`--job <job_id>`). Browse with `higgsfield marketing-studio ad-references list`. See `references/marketing-ad-references.md`.
- **Brand kit** — captures a brand's identity (name, logo, hero images, colours, fonts, tone) for reuse across image generations. Created by handing in a website URL (`higgsfield marketing-studio brand-kits fetch --url https://… --wait`). See `references/marketing-brand-kits.md`.
- **Ad format** — presets that drives the visual structure of a generated image (`headline`, `bullet-points`, etc.). Read-only, browse with `higgsfield marketing-studio ad-formats list`. Required input for `dtc-ads generate`.

### Discovery commands

Use these exact list commands when the user asks what already exists:

```bash
higgsfield marketing-studio avatars list --json
higgsfield marketing-studio products list --json
higgsfield marketing-studio hooks list --json
higgsfield marketing-studio settings list --json
higgsfield marketing-studio ad-references list --json
higgsfield marketing-studio brand-kits list --json
higgsfield marketing-studio ad-formats list --json
```

`--hook_id` and `--setting_id` are supported by `marketing_studio_video` only; do not pass them to `marketing_studio_image`.

### UX rules (additional)

- One question per phase. Don't ask product+avatar+mode upfront.
- **Two ad approaches are mutually exclusive.** Either the user gives an ad reference video (reference-driven) **or** picks hook/setting blocks (composed-from-blocks) — never both. If the user has an ad reference selected, do not offer hook/setting; if hook/setting are picked, do not offer to attach an ad reference.
- **Ad reference source.** The only valid inputs are a local video file (uploaded via `higgsfield upload create ... --video`) or a prior video job. If the user provides anything else, ask for a local file.
- **`dtc-ads` ad format is mandatory.** Always ask the user to pick from `ad-formats list`. There is no auto-default — both the CLI and server reject calls without `--format-id`.
- **`dtc-ads` optional inputs.** Suggest avatars, products, and reference media when the brief calls for them; only attach what the user picks.

### Workflow — quick ad video

1. **Get product.**
   - Existing product → `higgsfield marketing-studio products list --json`
   - URL → `higgsfield marketing-studio products fetch --url <url> --wait` (polls until import done)
   - Local images → `higgsfield upload create <photo>...` then `higgsfield marketing-studio products create --title "..." --image <id>...`
   Capture product id. When using `--hook_id`, strongly prefer passing `--product_ids`; hooks are designed to pivot into a product and work poorly without product context.
2. **Pick avatar if needed.**
   - Default: `higgsfield marketing-studio avatars list` and pick a preset matching the brand voice.
   - Custom: `higgsfield marketing-studio avatars create --name "..." --image <upload_id>`.
   For UGC modes, you may omit `--avatars` when no specific presenter is required and the brief mentions a person; the backend can synthesize a Soul Character.
3. **Optionally pick setup items.**
   - Hook: `higgsfield marketing-studio hooks list --json`
   - Setting: `higgsfield marketing-studio settings list --json`
   Pass selected IDs as `--hook_id <hook_id>` and `--setting_id <setting_id>` for `marketing_studio_video` only. Do not copy the hook's prompt into `--prompt` unless the user explicitly wants to reinforce the same wording.
4. **Pick mode if needed.** Default is `ugc`; `--mode` is not required just because `--hook_id` is present. Other current slugs: `ugc_how_to`, `ugc_unboxing`, `product_showcase`, `product_review`, `tv_spot`, `wild_card`, `ugc_virtual_try_on`, `virtual_try_on`. **Hook/setting are valid only for `ugc`, `ugc_how_to`, `ugc_unboxing`, `product_review`, `ugc_virtual_try_on`** — do not pass `--hook_id` / `--setting_id` with the other modes. See `references/marketing-modes.md`.
5. **Generate (one-shot).**
   ```bash
   PRODUCT_IDS_JSON=$(mktemp)
   AVATARS_JSON=$(mktemp)
   printf '["<product_id>"]' > "$PRODUCT_IDS_JSON"
   printf '[{"id":"<avatar_id>","type":"preset"}]' > "$AVATARS_JSON"

   higgsfield generate create marketing_studio_video \
     --prompt "..." \
     --avatars @"$AVATARS_JSON" \
     --product_ids @"$PRODUCT_IDS_JSON" \
     --mode ugc \
     --duration 15 \
     --resolution 720p \
     --aspect_ratio 9:16 \
     --wait
   ```
   Add `--hook_id <hook_id>` and/or `--setting_id <setting_id>` when a setup hook/setting was selected.
   `product_ids` and `avatars` are JSON arrays; pass them via `@/path/to/file.json`. Do not pass a bare UUID to `--product_ids`.
   Resolution is `480p`, `720p`, or `1080p`. Aspect ratio is one of `auto`/`21:9`/`16:9`/`4:3`/`1:1`/`3:4`/`9:16`. `--generate-audio true` is supported here (default `false`). `--wait` blocks until done; bump `--wait-timeout 30m` for longer ad runs.
6. **Deliver.** URL + one-line summary (mode, duration).

### Click-to-Ad shortcut (URL-driven)

When the user gives a product URL and wants a marketing video in one go:

```bash
# 1. Trigger fetch (returns the product id, import runs in the background)
higgsfield marketing-studio products fetch --url https://shop.example.com/sneakers --wait

# 2. Generate the marketing video against the same URL — backend reuses the entity
higgsfield generate create marketing_studio_video \
  --url https://shop.example.com/sneakers \
  --mode ugc \
  --duration 15 \
  --aspect_ratio 9:16 \
  --wait
```

Backend dedupes by URL, so repeated runs reuse the existing entity instead of re-fetching.

### Workflow — marketing image

Same as above but use `marketing_studio_image` model:

```bash
higgsfield generate create marketing_studio_image \
  --prompt "..." \
  --aspect_ratio 1:1 \
  --resolution 2k \
  --wait
```

## Virality Predictor video scoring

Use Virality Predictor (`brain_activity`) when the user wants to evaluate a finished video as a business creative: hook strength, virality potential, attention, retention, or how well the content/product holds focus and minimizes distraction. Treat "Virality Predictor" as the customer-facing feature name; `brain_activity` is only the CLI/job_set_type.

```bash
higgsfield generate create brain_activity --video ./creative.mp4 --wait
```

The result is text, not a generated image/video. Report the overall score, peak hook second, sustain score, strongest/weakest regions, and report URL if present. Interpret it as an objective attention proxy for creative testing: higher Visual/Auditory/Language/Attention scores suggest stronger stimulus and focus; lower Default Mode is better because it suggests less mind-wandering.

The CLI prints an Open report URL like `https://<app-domain>/apps/virality-predictor?resultJobId=<job_id>`. Send that URL for the visual report. Raw artifact URLs such as `brain_example_url`, `vertexMapBinaryUrl`, and `vertexMapUrl` are implementation details; mention them only when the user asks for raw data or implementation details.

Good final shape:

```text
Overall score: 44/100
Peak hook: 49% at 1s
Sustain: 89%
Strongest region: Visual Cortex
Risk: Default Mode is high, which can indicate mind-wandering.

Open report: <report_url>
```

## Errors

- `Missing required params: prompt` → user gave no prompt; ask for it.
- `Missing required params: medias` on `brain_activity` / Virality Predictor → pass exactly one video via `--video <path-or-id>`.
- `Invalid values: aspect_ratio=99:99 (allowed: ...)` → bad enum; pick from allowed.
- `Unknown params: foo` → schema doesn't accept that flag; check `higgsfield model get <jst>`. If this happens for `hook_id` or `setting_id`, the selected model/job_set_type does not support Marketing Studio setup items.
- `Session expired` → `higgsfield auth login`.

See `references/troubleshooting.md` for more.

## Reference docs

Load on demand:

- `references/model-catalog.md` — picking the right model for the task
- `references/workflows.md` — `draw_to_video` and `reframe` workflow generation
- `references/prompt-engineering.md` — writing prompts that work
- `references/media-inputs.md` — image/video/audio reference flows and Virality Predictor video analysis
- `references/troubleshooting.md` — common errors and fixes
- `references/marketing-avatars.md` — preset vs custom avatars
- `references/marketing-products.md` — URL fetch vs manual product create
- `references/marketing-setup-items.md` — hooks/settings discovery and usage
- `references/marketing-ad-references.md` — ad reference videos (create/list/get)
- `references/marketing-brand-kits.md` — brand kits (fetch from URL, list, get)
- `references/marketing-dtc-ads.md` — DTC Ads Engine (`dtc-ads generate`)
- `references/marketing-modes.md` — every Marketing Studio mode


=== FILE: higgsfield-marketing/references/official-higgsfield-skills/higgsfield-generate/references/marketing-ad-references.md ===
# Marketing Studio Ad References

Ad references are reusable inspiration videos a user wants to model new ads after — typically tied to a specific avatar and/or product. The backend processes the input video and stores a reusable reference the user can recall later.

## Inputs

Create an ad reference from one of two source types:

- `--video-input <upload_id>` — UUID returned by `higgsfield upload create <video_path> --video`. Use when the user has a local video file or already uploaded one.
- `--job <job_id>` — UUID of a previously generated video job (`higgsfield generate list --json`). Use when the user wants to reuse one of their own generated clips as a reference.

Exactly one of these two flags is required.

Optional binding flags (each accepts at most one id):

- `--avatar <avatar_id>` — link the reference to a marketing-studio avatar (preset or custom). One avatar max per reference.
- `--product <product_id>` — link the reference to a marketing-studio product. One product max per reference.

## Sources accepted

There are exactly two supported inputs:

- A **local video file** — pass via `higgsfield upload create <path> --video`, then use the returned `upload_id` with `--video-input`.
- A **prior video generation job** from this account — pass the `job_id` with `--job`.

If the user supplies anything else (a URL, a streaming link, an external reference), ask for a local video file. Do not attempt to fetch or convert other inputs.

## Constraints

- **Mutually exclusive with hook/setting at generation time.** When the user has selected an ad reference for the ad, do **not** also pass `--hook_id` or `--setting_id` to `marketing_studio_video`. Pick one path: either reference-driven (ad_reference) or composed-from-blocks (hook + setting). Mixing is not supported.
- **One avatar, one product per reference.** Both `--avatar` and `--product` accept a single id. To bind multiple, create separate references.

## Create

```bash
# From an uploaded local video
UPLOAD_ID=$(higgsfield upload create reel.mp4 --video --json | jq -r .id)
REF_ID=$(higgsfield marketing-studio ad-references create --video-input $UPLOAD_ID --json | jq -r .id)

# From a previous generation job
JOB_ID="b1a2c3d4-..."
higgsfield marketing-studio ad-references create --job $JOB_ID --json

# Bind to an avatar and product at creation time
higgsfield marketing-studio ad-references create \
  --video-input $UPLOAD_ID \
  --avatar <avatar_id> \
  --product <product_id> \
  --json
```

The backend kicks off processing asynchronously. Newly created references start in `status: queued` then move to `in_progress` and finally `completed` (or `failed`).

## Discover

```bash
higgsfield marketing-studio ad-references list
higgsfield marketing-studio ad-references list --json
higgsfield marketing-studio ad-references list --size 50 --cursor <cursor>
```

Aliases: `ad-refs`, `adrefs`.

The response shape is:

- `items`: each item has `id`, `status`, `source_platform`, `video_input_id`, `job_id`, `video_s3_url` (the processed reference URL when ready), `video_thumbnail_url`, `avatar_id`, `product_id`, `created_at`, `updated_at`.
- `total_count`: total references on the account.
- `cursor`: pagination cursor (created_at unix timestamp); `null` when there are no more pages.

## Inspect

```bash
higgsfield marketing-studio ad-references get <id>
higgsfield marketing-studio ad-references get <id> --json
```

Use this to check `status`, read `fail_reason` when `status: failed`, or grab `video_s3_url` once `status: completed`.

## Polling for completion

`create` returns immediately with `status: queued`. The reference is **not** usable for generation until `status: completed`. There is no built-in `--wait` flag, so poll explicitly:

```bash
REF_ID=$(higgsfield marketing-studio ad-references create --video-input $UPLOAD_ID --json | jq -r .id)
while :; do
  STATUS=$(higgsfield marketing-studio ad-references get $REF_ID --json | jq -r .status)
  case "$STATUS" in
    completed) break ;;
    failed)
      REASON=$(higgsfield marketing-studio ad-references get $REF_ID --json | jq -r .fail_reason)
      echo "Ad reference failed: $REASON" >&2
      exit 1
      ;;
    *) sleep 5 ;;
  esac
done
```

Always wait for `completed` before passing the reference id to a generation step.


=== FILE: higgsfield-marketing/references/official-higgsfield-skills/higgsfield-generate/references/marketing-avatars.md ===
# Avatars

## Preset vs Custom

| | Preset | Custom |
|---|---|---|
| Source | Curated by Higgsfield | User-uploaded |
| Cost | None for selection | Cost of upload |
| Diversity | Limited but professional | Unlimited |
| Use when | Generic ad, fast turnaround | Brand-specific face, founder, employee |

## Listing presets

```bash
higgsfield marketing-studio avatars list
higgsfield marketing-studio avatars list --json | jq '.[] | select(.gender=="female")'
```

Filter by `name`, `gender`, etc. on the JSON output.

## Creating a custom avatar

```bash
ID=$(higgsfield upload create founder.png)
URL=$(higgsfield upload create founder.png --json | jq -r .url)   # if you need cloudfront URL
higgsfield marketing-studio avatars create --name "Founder" --image $ID --image-url $URL
```

`--image-url` is the cloudfront URL from the upload. Required by the API.

## Passing to video

```bash
AVATARS_JSON=$(mktemp)
printf '[{"id":"<avatar_id>","type":"preset"}]' > "$AVATARS_JSON"

higgsfield generate create marketing_studio_video \
  --avatars @"$AVATARS_JSON" \
  ... \
  --wait
```

`type` is `preset` for curated, `custom` for user-created.
`--avatars` expects a JSON array, so pass it via `@/path/to/file.json`.

For UGC modes, an avatar is optional if the brief clearly mentions a person and no specific presenter was requested; the backend can synthesize a Soul Character automatically.


=== FILE: higgsfield-marketing/references/official-higgsfield-skills/higgsfield-generate/references/marketing-brand-kits.md ===
# Marketing Studio Brand Kits

A brand kit captures a brand's identity (name, logo, hero images, colours, fonts, tone, products) and is reused across image generations to keep visuals on-brand.

This is a Marketing Studio metadata import for ad generation, not a visual-identity design workflow. For a new or extended logo, palette, typography system, applications, or editable Brandbook, route to `higgsfield-brandkit` instead. Use this page only to fetch website metadata into a Marketing Studio brand-kit ID.

A kit is created by handing in a website URL — it is being fetched and fields are being filled.

## Discover

```bash
higgsfield marketing-studio brand-kits list
higgsfield marketing-studio brand-kits list --json
higgsfield marketing-studio brand-kits list --size 50 --cursor <cursor>
```

Aliases: `brand-kit`, `bk`.

Each item carries `id`, `status` (`queued | in_progress | completed | failed | canceled`), `data.brand_name`, `data.logo`, `data.tagline`, `data.business_overview`, `data.industry`, `created_at`, `updated_at`, and a `latest_progress` snapshot when the kit is mid-fetch.

Use the `cursor` field for the next page (it's `null` when there are no more pages).

## Create from a URL

A brand kit is created by handing in a website URL.

```bash
# Fire and forget — returns the id, fetch runs in the background
KIT_ID=$(higgsfield marketing-studio brand-kits fetch --url https://drinkolipop.com --json | jq -r .id)

# Block until the kit is completed or failed (typical 30–90s)
higgsfield marketing-studio brand-kits fetch --url https://drinkolipop.com --wait
higgsfield marketing-studio brand-kits fetch --url https://drinkolipop.com --wait --timeout 180s
```

`--wait` polls and renders the latest step on stderr until terminal status. On failure, the command exits non-zero and surfaces the kit's `error` field.

The only valid input is a real website URL.

### Failed kits

A kit that ends in `status: "failed"` is terminal. Ask the user for a different URL, or skip the brand kit and generate without one (`dtc-ads generate` works without `--brand-kit-id`).

## Inspect

```bash
higgsfield marketing-studio brand-kits get <id>
higgsfield marketing-studio brand-kits get <id> --json
```

The server checks completion **on its side** before applying a kit to a generation. So if `dtc-ads generate` returns an error mentioning the kit isn't ready, just wait and retry — don't try to bypass.

## Use in generation

Pass `--brand-kit-id <id>` to `higgsfield marketing-studio dtc-ads generate`. See `marketing-dtc-ads.md` for the full flow.


=== FILE: higgsfield-marketing/references/official-higgsfield-skills/higgsfield-generate/references/marketing-dtc-ads.md ===
# DTC Ads Engine

DTC Ads Engine is a flexible ad-image generation surface for DTC brands. It composes a prompt with a brand kit and a picked ad format, optionally folds in reference media, an avatar, and a product, and produces a branded image.

CLI command: `higgsfield marketing-studio dtc-ads generate` (aliases: `dtc`, `ads`).

## End-to-end flow

There is no fixed order, but **picking an ad format is mandatory** — both the CLI and the server reject calls without `format_id`. There is no auto-default. Everything else (brand kit, avatar, product, media) is optional and only applied when the user explicitly provides them.

1. **Ask the user for an ad format.** Run `higgsfield marketing-studio ad-formats list --json` and let them pick by `name`. Do not auto-pick from the user's phrasing — the catalogue is small and the choice is creative, not technical.
2. **Pick or create a brand kit (optional).** See `marketing-brand-kits.md`.
3. **Offer optional inputs.** Suggest the user can attach an avatar (`--avatar`), a product (`--product`), or reference media (`--media`) if it would suit the brief.
4. **Generate.** With `--wait`, the command polls until the job completes and prints the result URL.

## Discover ad formats

```bash
higgsfield marketing-studio ad-formats list
higgsfield marketing-studio ad-formats list --type headline
higgsfield marketing-studio ad-formats list --json
```

Each item exposes `id`, `name`, `type`, `priority`, and an optional `media.thumbnail_url`. Filter by `--type` (client-side) when the user mentions a specific category — `headline`, `bullet-points`, `us-vs-them`, etc.

## Generate

```bash
# Bare minimum (format id is required)
higgsfield marketing-studio dtc-ads generate \
  --prompt "Bold hero shot on marble" \
  --format-id <format_uuid> \
  --wait

# With a brand kit
higgsfield marketing-studio dtc-ads generate \
  --prompt "Bold hero shot on marble" \
  --format-id <format_uuid> \
  --brand-kit-id <kit_uuid> \
  --wait

# With reference media + avatar + product
higgsfield marketing-studio dtc-ads generate \
  --prompt "Founder unboxing the product" \
  --format-id <format_uuid> \
  --brand-kit-id <kit_uuid> \
  --media <upload_id> \
  --avatar <avatar_id> \
  --product <product_id> \
  --aspect-ratio 9:16 \
  --resolution 2k \
  --quality medium \
  --batch-size 2 \
  --wait
```

Flags:

| Flag | Required | Default | Notes |
|---|---|---|---|
| `--prompt` | yes | — | The brief. Required at the CLI level (or supply via `--from-file`). |
| `--format-id` | **yes** | — | Pick from `ad-formats list`. The CLI rejects calls without it. |
| `--brand-kit-id` | no | — | The kit must be `status: "completed"`. |
| `--aspect-ratio` | no | `1:1` | `1:1, 3:2, 2:3, 4:3, 3:4, 16:9, 9:16, 21:9, 27:16, 16:27, 9:8, 8:9, 4:9, 9:4, auto` |
| `--resolution` | no | `1k` | `1k, 2k, 4k` |
| `--quality` | no | `low` | `low, medium, high` |
| `--batch-size` | no | `1` | 1..20 |
| `--media` | no | — | Repeatable, ≤14. Format: `<media_input_id>[:role]` (default role `image`). |
| `--avatar` | no | — | Max 1. Format: `<avatar_id>[:type]` (default type `preset`; use `custom` for user-uploaded avatars). |
| `--product` | no | — | Max 1. Product UUID from `marketing-studio products list`. |
| `--folder-id` | no | — | Folder placement. |
| `--from-file` | no | — | JSON file with the params shape. Flags merge over file values (flags win). |
| `--cost-only` | no | `false` | Print credit cost; do not create a job. |
| `--wait` | no | `false` | Poll until terminal status, then print the result URL. |
| `--timeout` | no | `5m` | Wait timeout. |

## UX rules for the agent

- **Always ask for an ad format.** `--format-id` is hard-required. Show the user the list (use `--type` to narrow down only when they hinted at a category) and let them pick by name.
- **Suggest avatar, product, or reference media** when the brief calls for them ("show the founder", "feature the product", "match this look") — but only attach what the user actually picks.
- **Ask the user about output settings.** Aspect ratio (1:1, 9:16, 16:9, …), resolution (1k/2k/4k), quality (low/medium/high), and batch size all materially change the output and cost — confirm them with the user instead of silently defaulting.
- **No auto-retry on failure.** If the job fails, surface the reason and let the user adjust prompt or parameters.

## Errors

- `Flag --prompt is required` — no prompt supplied.
- `Flag --format-id is required` — call rejected client-side. Run `ad-formats list` and pass an id.
- `--media accepts at most 14 entries.` / `--avatar accepts at most 1 entry.` / `--product accepts at most 1 entry.` — trim the input.


=== FILE: higgsfield-marketing/references/official-higgsfield-skills/higgsfield-generate/references/marketing-modes.md ===
# Marketing Studio Modes

Current mode values for `marketing_studio_video` `--mode`. The live schema is the source of truth, so run `higgsfield model get marketing_studio_video` if validation fails.

| `--mode` slug | Human-readable label | Hook/setting | Best for |
|---|---|---|---|
| `ugc` | UGC | ✅ | Default. Casual, organic-feel content from a presenter. |
| `ugc_how_to` | Tutorial | ✅ | "Here's how to use this." Tutorial / explainer. |
| `ugc_unboxing` | Unboxing | ✅ | "Just got this in the mail." Unboxing reveal. |
| `product_showcase` | Product Showcase | ❌ | Clean product highlight, polished. |
| `product_review` | Product Review | ✅ | Presenter giving an opinion on the product. |
| `tv_spot` | TV Spot | ❌ | Broadcast-style commercial. Higher production. |
| `wild_card` | Wild Card | ❌ | Experimental, model picks the vibe. |
| `ugc_virtual_try_on` | UGC Virtual Try On | ✅ | Person trying on clothing/accessories — UGC vibe. |
| `virtual_try_on` | Pro Virtual Try On | ❌ | Same but more polished, model-driven. |

The "Hook/setting" column shows whether `--hook_id` and `--setting_id` are valid for that mode. Modes marked ❌ ignore or reject setup items.

**Default when the user doesn't specify:** `ugc`.

## Picking flow

- "Looks like a real person filmed on phone" → `ugc` family (`ugc`, `ugc_unboxing`, `ugc_virtual_try_on`, `ugc_how_to`)
- "Polished broadcast commercial" → `tv_spot`
- "Show the product itself, less presenter" → `product_showcase`
- "Presenter giving an opinion" → `product_review`
- "Try clothing on someone" → `virtual_try_on` (polished) or `ugc_virtual_try_on` (organic feel)
- "Surprise me / something different" → `wild_card`

## Other parameters

For `marketing_studio_video`, the API accepts:

- `aspect_ratio`: `auto`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16` (default `16:9`).
- `duration`: integer ≥ 4 seconds. No fixed cap; check `higgsfield model get marketing_studio_video` for the current upper bound.
- `resolution`: `480p` or `720p` (default `720p`).
- `generate_audio`: boolean (default `false`). Generates audio for the video.
- `avatars`: array of `{id, type}` where `type` is `preset` or `custom`. See `marketing-avatars.md`.
- `product_ids`: array of product UUIDs (from `higgsfield marketing-studio products fetch` or `create`). See `marketing-products.md`.
- `hook_id`: optional Marketing Studio setup hook UUID. See `marketing-setup-items.md`.
- `setting_id`: optional Marketing Studio setup setting UUID. See `marketing-setup-items.md`.
- `medias`: optional reference images with role `image`, `start_image`, or `end_image`.
- `feature: "click_to_ad"`: when generating from a single landing-page URL (Click-to-Ad flow).
- `product: { id?, url? }`: alternative single-product reference; the URL flow auto-fetches.

## URL-driven Click-to-Ad shortcut

For `marketing_studio_video` driven by a product URL (no manual product create / fetch), the MCP-side flow is:

1. Call `higgsfield marketing-studio products fetch --url <url> --wait` (or use `show_marketing_studio` widget action `fetch`).
2. Call `higgsfield generate create marketing_studio_video --url <same url>` — the backend looks up / reuses the entity and submits.

Repeated fetches for the same URL dedupe — the backend reuses any existing non-failed entity.


=== FILE: higgsfield-marketing/references/official-higgsfield-skills/higgsfield-generate/references/marketing-products.md ===
# Products

Two ways to register a product: URL fetch (auto-imports title, description, images) or manual (provide your own).

## URL fetch (default)

```bash
ID=$(higgsfield marketing-studio products fetch --url https://shop.example.com/sneakers --wait --json | jq -r .id)
```

`--wait` polls until `status` is `completed` or `failed`. Default timeout 90s.

If `failed`, check `fail_reason` — usually invalid URL or scrape blocked.

App Store URLs auto-route to `webproducts` (different endpoint). Use:

```bash
higgsfield marketing-studio webproducts fetch --url https://apps.apple.com/... --wait
```

## Manual

When the user has product photos and details:

```bash
A=$(higgsfield upload create shoe1.png)
B=$(higgsfield upload create shoe2.png)
higgsfield marketing-studio products create \
  --title "AeroRun Pro" \
  --description "Lightweight running shoe" \
  --image $A --image $B
```

Returns the product entity directly (no polling needed).

## Manual webproduct

For App Store / web pages without URL fetch:

```bash
higgsfield marketing-studio webproducts create \
  --url "https://example.com" \
  --title "MyApp" \
  --subtitle "Productivity for teams" \
  --description "..." \
  --favicon-url "https://example.com/favicon.png" \
  --desktop "https://cdn/screenshot1.png" \
  --mobile "https://cdn/mobile-screenshot.png"
```

## Listing

```bash
higgsfield marketing-studio products list
higgsfield marketing-studio products list --json
higgsfield marketing-studio webproducts list
```


=== FILE: higgsfield-marketing/references/official-higgsfield-skills/higgsfield-generate/references/marketing-setup-items.md ===
# Marketing Studio Hooks And Settings

Marketing Studio setup items are optional reusable context for `marketing_studio_video`.

- **Hook** (`--hook_id`) sets the opening angle / ad hook. The hook prompt is prepended to the user prompt; it does not replace `--prompt`.
- **Setting** (`--setting_id`) sets the scene or environment context.
- Supported by `marketing_studio_video` only. Do not pass setup items to `marketing_studio_image`.
- **Mode whitelist.** Setup items are valid only for these `--mode` values: `ugc`, `ugc_how_to`, `ugc_unboxing`, `product_review`, `ugc_virtual_try_on`. For `product_showcase`, `tv_spot`, `wild_card`, `virtual_try_on` — do not pass `--hook_id` / `--setting_id`. See `marketing-modes.md` for the full table.
- **Mutually exclusive with ad references.** If the user is generating from an ad reference video, do **not** also pass `--hook_id` / `--setting_id`. The two paths (reference-driven vs composed-from-blocks) cannot be combined.

## Discover Items

```bash
higgsfield marketing-studio hooks list
higgsfield marketing-studio settings list
```

Use `--json` when the agent needs IDs:

```bash
higgsfield marketing-studio hooks list --json
higgsfield marketing-studio settings list --json
```

Filter large lists with search:

```bash
higgsfield marketing-studio hooks list --search sale --json
higgsfield marketing-studio settings list --search office --json
```

The response shape is:

- `items`: setup items with `id`, `name`, `prompt`, `source`, optional `type`, optional media URLs, and pin/status metadata.
- `cursor`: cursor for the next page.
- `has_more`: whether another page exists.

## Generate With Setup Items

Pass one or both IDs:

```bash
PRODUCT_IDS_JSON=$(mktemp)
printf '["<product_id>"]' > "$PRODUCT_IDS_JSON"

higgsfield generate create marketing_studio_video \
  --prompt "..." \
  --mode ugc \
  --product_ids @"$PRODUCT_IDS_JSON" \
  --hook_id <hook_id> \
  --setting_id <setting_id> \
  --duration 15 \
  --aspect_ratio 9:16 \
  --wait
```

When using `--hook_id`, pass product context whenever possible. Hooks are designed to transition into a product pitch and are weak without `product_ids`.

`--mode` is optional; it defaults to `ugc`. Pass it only when the user wants a specific non-default style.

For UGC modes, `--avatars` is optional if the brief clearly mentions a person; the backend can synthesize a Soul Character. Pass `--avatars` when the user selected a specific presenter.

If the CLI returns `Unknown params: hook_id` or `Unknown params: setting_id`, do not retry with that flag for the selected `job_set_type`; its schema does not support setup items.


=== FILE: higgsfield-marketing/references/official-higgsfield-skills/higgsfield-generate/references/media-inputs.md === (זהה ל-higgsfield-prompt-engineer/references/official-higgsfield-skills/higgsfield-generate/references/media-inputs.md)

=== FILE: higgsfield-marketing/references/official-higgsfield-skills/higgsfield-generate/references/model-catalog.md === (זהה ל-higgsfield-prompt-engineer/references/official-higgsfield-skills/higgsfield-generate/references/model-catalog.md)

=== FILE: higgsfield-marketing/references/official-higgsfield-skills/higgsfield-generate/references/prompt-engineering.md === (זהה ל-higgsfield-prompt-engineer/references/official-higgsfield-skills/higgsfield-generate/references/prompt-engineering.md)

=== FILE: higgsfield-marketing/references/official-higgsfield-skills/higgsfield-generate/references/troubleshooting.md === (זהה ל-higgsfield-prompt-engineer/references/official-higgsfield-skills/higgsfield-generate/references/troubleshooting.md)

=== FILE: higgsfield-marketing/references/official-higgsfield-skills/higgsfield-generate/references/workflows.md ===
# Workflow Generation

Workflows are higher-level generation flows exposed separately from the model catalog. They still create normal generation jobs, so results are fetched with `higgsfield generate get` / `higgsfield generate wait`.

## Discover workflows

```bash
higgsfield workflow list
higgsfield workflow get draw_to_video
higgsfield workflow get reframe --json
```

Use `workflow get` before creating a job when unsure about params. Do not expect workflows to appear in `higgsfield model list`.

Current public workflows:

| Workflow | Use when |
|---|---|
| `draw_to_video` | Edit a source video using an edited sketch/image frame at a timestamp. Business name may be "Draw To Edit"; CLI name is `draw_to_video`. |
| `reframe` | Reframe a source video to another aspect ratio and optional resolution. |

Do not use or mention `game_character_creator` unless the current CLI exposes it publicly and the user explicitly asks for it.

## Create jobs

### Draw To Video

Use when the user has:
- a source video
- an edited/sketched frame image
- the timestamp for that frame
- an edit instruction

```bash
higgsfield generate workflow draw_to_video \
  --video ./source.mp4 \
  --sketch ./frame.png \
  --timestamp 3.2 \
  --prompt "make the jacket red" \
  --wait
```

`--image` is an alias for `--sketch`.

### Reframe

Use when the user wants a different video aspect ratio.

```bash
higgsfield generate workflow reframe \
  --video ./source.mp4 \
  --aspect-ratio 9:16 \
  --resolution 720p \
  --wait
```

Optional:
- `--mode std|pro`; default `std`
- `--start-image <path-or-id>`
- `--image <path-or-id>` references for `--mode pro`; use 1-2 images
- `--folder-id <folder_id>`

## Cost

Workflow cost uses `generate cost workflow`, not `generate workflow cost`.

```bash
higgsfield generate cost workflow draw_to_video --duration 8.2 --resolution 720p
higgsfield generate cost workflow reframe --duration 7.1 --resolution 1080p
```

If the user asks "how much will this workflow cost?", run cost first and report credits before creating.

## Results

With `--wait`, the CLI waits for the workflow job and prints the result. Without `--wait`, it prints the job id; use normal generation job commands:

```bash
higgsfield generate get <job_id>
higgsfield generate wait <job_id>
```

Do not tell the user to use `workflow get` for a job result. `workflow get` describes the workflow schema; `generate get` fetches the created job.

## Maintainer note

When FNF adds a public chain, document it here as a workflow:

1. Verify it appears in `higgsfield workflow list`.
2. Inspect params with `higgsfield workflow get <workflow_name> --json`.
3. Add it to the Current public workflows table with a clear use case.
4. Add a create example using `higgsfield generate workflow <workflow_name> ... --wait`.
5. Add a cost example only when `workflow get` exposes `cost_params`.
6. Keep result retrieval on `higgsfield generate get/wait <job_id>`.

Do not add workflow-only items to `model-catalog.md`. Public docs say "workflow"; FNF source may say "chain".


=== FILE: higgsfield-marketing/references/official-higgsfield-skills/higgsfield-marketplace-cards/PLAYBOOK.md ===
---
version: 0.14.0
name: higgsfield-marketplace-cards
description: |
  Generate marketplace product image cards through Higgsfield: compliant
  main image, secondary product images, and A+ style content modules. Use when
  the user asks for marketplace listing images, product detail cards,
  secondary product images, product infographics, lifestyle listing shots,
  A+ style content, marketplace image sets, or sales-ready product visuals.
  Backend owns marketplace compliance references and prompt templates; this skill
  only routes user intent to the CLI.
  NOT for generic brand product photography without marketplace/listing context
  (use higgsfield-product-photoshoot), video generation or UGC ads (use
  higgsfield-generate), or Soul Character training (use higgsfield-soul-id).
argument-hint: "[--scope main|product-images|aplus|full-set] [prompt]"
allowed-tools: Bash
---

# Marketplace Cards

Create marketplace-ready product visuals with `higgsfield marketplace-cards create`.
The CLI first calls the backend enhancer, where marketplace rules and templates are kept private, then creates `nano_banana_2` jobs and prints result URLs.

## Bootstrap

1. If `higgsfield` is not on `$PATH`, install it by running the official installer with Bash: `curl -fsSL https://raw.githubusercontent.com/higgsfield-ai/cli/main/install.sh | sh`.
2. If `higgsfield account status` fails with authentication errors, ask the user to run `higgsfield auth login`.

## UX Rules

1. Respond in the user's language.
2. Ask at most one concise confirmation question before running.
3. Prefer a product image. If the user provides only text or a URL, proceed only when the product details are clear.
4. Do not write final image-generation prompts yourself. Backend enhancement owns that.
5. Final answer should contain only the ready image URLs and short labels.

## Scope Selection

Use `--scope` when the user asks for a common bundle:

| Scope | Creates |
|---|---|
| `main` | 1 marketplace main image |
| `product-images` | main image + 5 secondary images |
| `aplus` | main image + 7 A+ modules |
| `full-set` | main image + 5 secondary images + 7 A+ modules |

Use repeated `--asset` only for custom subsets:

- `main_image`
- `infographic`
- `multi_angle`
- `detail_shot`
- `lifestyle`
- `whats_in_box`
- `aplus_hero_banner`
- `aplus_pain_points`
- `aplus_features`
- `aplus_ingredients`
- `aplus_efficacy`
- `aplus_how_to_use`
- `aplus_endorsement`

## Command

Build and run one `higgsfield marketplace-cards create` command from the user's request.

For common bundles, use `--scope <main|product-images|aplus|full-set>`, `--prompt "<short product and listing intent>"`, optional repeated `--image <path-or-upload-id>`, and optional context flags: `--product_context`, `--brand_context`, `--category`, `--visual_style`.

Examples to mirror when choosing arguments:

- Product images: `higgsfield marketplace-cards create --scope product-images --prompt "sparkling peach lemonade can for marketplace listing" --image ./can.png --category "beverage"`
- Full set: `higgsfield marketplace-cards create --scope full-set --prompt "premium skincare serum, clean clinical marketplace visual system" --image ./serum.jpg --brand_context "minimal white and sage palette"`
- Custom subset: repeat `--asset`, for example `--asset main_image --asset infographic --asset lifestyle`.
- Existing completed main image job: use `--main-job <completed_main_job_id>` with the requested secondary or A+ `--asset` values.

## Delivery

Print URLs with labels:

```text
Marketplace cards ready:
- Main image: https://...
- Infographic: https://...
- Lifestyle: https://...
```

Avoid JSON, job IDs, internal model names, or enhanced prompt text unless the user explicitly asks.


=== FILE: higgsfield-marketing/modules/04-video-prompt-writing.md === (זהה ל-higgsfield-prompt-engineer/modules/04-video-prompt-writing.md)

=== FILE: higgsfield-marketing/modules/06-generation-run-protocol.md === (זהה ל-higgsfield-film/modules/06-generation-run-protocol.md)

=== FILE: higgsfield-marketing/modules/07-diagnose-and-repair.md === (זהה ל-higgsfield-film/modules/07-diagnose-and-repair.md)

=== FILE: higgsfield-marketing/modules/09-ads.md ===
# מודול 09 — פרסומות וקמפיינים

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 9. מודול AD — פרסומות וקמפיינים

**החלף את שורת ה-Lighting ב-Style Header ל:**
```
Lighting: soft even daylight lit from the camera side, bright and clean. No contre-jour,
no shadow-side framing, no sunset, no golden hour.
```

**כללי פרסומת:**
- מבנה: 4–11 סצנות מוצר-בחיים + ביט מנצח/גאג + **פק-שוט** (סצנה 12).
- "matches input 100%" לכל נכס בכל סצנה; המוצר נבנה מצילום אמיתי.
- שימוש במוצר נדחס לג'אמפ-קאט תלת-שלבי (set → action → payoff), לא ריאל-טיים.
- אינטראקציית יד-מוצר מבוימת אנטומית (פתיחת פחית: "wrist-flick, sharp hiss, condensation mist; Adam's apple moves twice").
- **פק-שוט = סצנה מבוימת:** המוצר נכנס בפיזיקה (צונח, ננעץ) → הלוגו מורכב אות-אחר-אות מאלמנטים שננעלים ("text resolves only on locking") → אפקט אחד אחרי ההרכבה → טאגליין אחרון. קומפוזיציה בשלישים.
- Marketing Studio כשמתאים: UGC/Unboxing/Hyper Motion באפס-פרומפט (מוצר+אווטאר); Pro Try-On/TV Spot עם בריף מ-Claude. שגריר/אווטאר קבוע לכל הקמפיין. היום: `marketing_studio_v2_video` (סוגים: `ugc`, `hypermotion`, `2d_motion`, `mixed_media`, `product_link` מ-URL של מוצר, `ad_reference`, `app_video`) ו-`marketing_studio_v2_reference2video` (משחזר מודעה קיימת עם הדמות והמוצר שלך).
- **וריאנטים של מודעה מוכנה** (שפה, שוק, קאסט, מוצר אחר): `/ad-multiplier` (`workflows/ad-multiplier.md`). **UGC**: `/ugc-video`. **Ads Studio** (מודעות סטטיות/מטא ממותג): `/ads-studio`.
- **פק-שוטים מוכנים** (Marketing Studio presets): `crane-reveal`, `half-turn`, `product-spin`, `light-sweep`, `macro-glide`, `liquid-wrap`, `impact`, `whip-pan`, `topdown-dive`, `label-trace`, `texture-track` — דרך `get_presets` (`source: marketing_studio`). מצוין לאינסרטים; הביט הסיפורי נשאר בפרומפט מלא.
- לוגו לעולם לא מצויר ע"י מודל וידאו — מוחלף בתמונה (GPT Image 2.6 / Recraft V4.1 מקובץ הלוגו האמיתי) והתמונות מעגנות את הווידאו. שלמות הלוגו = מדד האיכות.
- קמפיין מלא: 5 מודעות = **5 תפקידים יצירתיים שונים** (לפני/אחרי · מצחיק · תרחיש בדיוני מסומן · מוביל-בעיה · פרימיום). הוק ב-3 שניות + CTA ברור. בלי טסטמוניאלס מפוברקים.

---


=== FILE: higgsfield-marketing/modules/17-model-prompt-cards.md === (זהה ל-higgsfield-prompt-engineer/modules/17-model-prompt-cards.md)
