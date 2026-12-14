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
