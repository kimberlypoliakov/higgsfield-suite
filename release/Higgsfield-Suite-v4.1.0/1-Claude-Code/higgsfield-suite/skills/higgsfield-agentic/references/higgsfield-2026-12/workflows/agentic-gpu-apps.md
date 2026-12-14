# Agentic: GPU, Agentic Apps, Websites/Games/Playables, Higgsfield Canvas, Supercomputer

Covers the "Agentic" menu. All facts come from the Higgsfield MCP server (get_preset_instructions `/gpu`,
`/website-builder-flow`; gpu_list_gpus, gpu_list_models, apps_search, apps_describe, list_website_categories;
tool descriptions). Checked 2026-12-13.

---

## 1. Higgsfield GPU (`/gpu`, alias `/use-gpu`)

**What it is:** rent a GPU box (billed per second in credits) to run open models with LoRAs, your own code or training, or a desktop app (Blender Studio, Artcraft, Unreal, Nuke, DaVinci Resolve, Houdini, any Linux GUI app).

**Entry:** `get_preset_instructions {preset:"/gpu"}`. Bare `/gpu` -> `gpu_explore` (the Rent GPU picker; the user rents there). Without a picker -> `gpu_list_gpus`.

**Regions:** not offered in Belarus, China (incl. Hong Kong), Cuba, Iran, Macau, North Korea, Russia, Venezuela. Do not suggest workarounds.

**GPU prices (gpu_list_gpus, credits per GPU-hour, max 8 GPUs per box):**

| GPU | cr/GPU-hr | Notes |
|---|---|---|
| L40S | 71 | default for desktop apps (has NVENC, RT cores) |
| RTX-PRO-6000 | 98 | reference apps tested here; faster renders |
| H100 | 120 | no NVENC, no RT cores |
| H200 | 134 | no NVENC, no RT cores |
| B200 | 176 | no NVENC, no RT cores |
| B300 | 197 | no NVENC, no RT cores |
| RUBIN | contact_sales | not selectable |

Availability was reported as medium/low; `high_demand` means a start may wait or fail. About 4 CPU cores by default. Extra cores go through the `cpu` param of `gpu_rent` and add to the hourly price.

**Catalog models (gpu_list_models):** minimax-h3 (video, 34 cr/gen, needs >=80 GiB, up to 9 images or 3 videos), wan-2-2-t2v-a14b (34), z-image-base (image, 0), z-image-turbo (0), ltx-video (34, 1 image), qwen-image (34, 48 GiB), wan-2-1-i2v-14b-480p (0, needs 1 image). The model listing also states: "Running one bills the rented GPU's hourly price."

**Paths:**
- One-off generation: `gpu_generate` (rents, loads and generates in one call; up to 4 LoRAs, strength 0–2; `max_credits_per_hour` and a new `idempotency_key` are required; repeat the call after `retry_after_s`; then `jobs_wait`, then offer `gpu_rental_stop`).
- Many generations: `gpu_rent` -> poll `gpu_rental` -> `gpu_rental_prepare {model_id}` -> `gpu_rental_generate` -> `jobs_wait` -> `gpu_rental_stop`.
- Own commands: `gpu_rental_exec` (one bash command per call, `timeout_s` max 90; use `nohup … &` for long jobs). `/workspace` persists across boxes. `/root`, `/tmp`, `/cache`, `/models` and `/outputs` are wiped on stop.
- File transfer: `media_upload` -> curl PUT with its Content-Type (without it you get 403) -> `media_confirm`.
- LoRA from HF/Civitai: `gpu_lora_import` (free). Private HF models: `gpu_private_models` (free; they run in a Supercomputer chat, not on a rented box).
- Library: `gpu_my` (check it before any rental: shows live boxes and slots; the limit is per member). `gpu_show_computer {session_id}` opens the Computer widget for Blender Studio, Artcraft or Desktop boxes.
- One-shot job (only if `gpu_job_quote` is present; it is staff-only): `gpu_job_quote` -> user approves -> `gpu_job_start {job_id, quote_id, max_credits}` -> `gpu_job_status` about every 30 s. Known job kinds: editor_render (higgsedit@1.0.1), gpu_smoke.

**`gpu_rent` kinds:** `compute`, `blender_studio`, `artcraft`, `desktop`. `auto_pause_minutes` defaults to 10 (range 5–1440; `null` = never; 24 h cap). A box counts as idle after two checks in a row with the GPUs free.

**App references:** `/gpu/references/{unreal,nuke,davinci-resolve,houdini,blender-presets,artcraft-presets,procedural-film}`. After Effects presets run in EffectCraft on an Artcraft box (the result is an EffectCraft project, not .aep, unless you ask for an export). Hosted 3D Jutsu is free (see 3d-jutsu.md). Blender Studio is the paid, prosumer option.

**Approval/cost:** nothing starts without an explicit yes on the GPU, the count and the hourly price (cr/GPU-hr × count, plus extra cores). After every result, remind the user that the box is still billing.

**Pitfalls:** never run GPU work locally or in `sandbox_exec`. Run one app per box. H100/H200/B200/B300 have no NVENC, so never use them for Unreal, and OptiX is slower on them. Render one test frame before a long render. Never start your own Xvfb/noVNC/tunnel on a Desktop box.

---

## 2. Agentic Apps (Marketplace)

**Entry:** `apps_search` -> `apps_describe {app_id}` (both free) -> `apps_invoke` (runs an action and may spend credits).

**Catalog found (1 app):** "Match Cut + Tracelab", app_id `3a69aa1d-8456-4705-92b5-b0616b03e642`, manifest v3, 28 actions:
list_render_modes, create_render (3-s word reel), create_tracelab, create_facecut, create_searchcut, create_logocut, create_notebook, create_notereel, create_productcut, create_stickercut, create_spherecut, create_lenscut, create_scrapboard, create_wordstack, create_typewriter, create_commentcut, create_crt, create_retropop, create_nightvision, create_crtglitch, create_thermal, create_black_hot, create_white_hot, create_rainbow_thermal, create_glitch, create_vhs, create_nokia, get_render.

**Prices per action:** NOT FOUND (no free quote tool for apps).

---

## 3. Websites, Apps, Games (`/website-builder-flow`)

**Entry:** `get_preset_instructions {preset:"/website-builder-flow"}` (version 2026-07-25-cover-compose-v3-no-model-text). The server instructions route every website/app/game request here.

**Types:**
- **website**: no AI generation, uses your own brand. You must ask whether to use the Animated (scroll-scrub) template, which is recommended, or the non-animated one.
- **app**: "Sign in with Higgsfield" + fnf SDK, Quanta UI, template `studio|preset|app-detail`. Build a custom app only when the user explicitly asks.
- **game**: realtime multiplayer, six pure functions in `app/src/logic.js`, genre category. Set `minPlayers` to 1 for single-player.

**Stack:** React 19 + TanStack Start SSR on a Cloudflare Worker in `app/`. The subdomain must be longer than 4 characters. A cover image and metadata (`app-meta.json`, og_title etc.) are mandatory. Ask up front whether to publish to the community.

**Tools:** `create_website`, `website_repo_access` (direct or brokered: 15-min lease, 400 MiB repo, 25 MiB per file), `deploy_website`, `website_db`, `website_secrets`, `website_status`, `list_websites`, `rename_website`, `publish_website`.

**Community categories (list_website_categories):** viral-trends, ads-marketing, ugc-social, cinematic, characters-avatars, product-ecommerce, portrait-lifestyle, other.

**Playables:** `publish_playable_game` publishes to the "Higgsfield Supercomputer community". Pass either `playable_id` (Playable Ads) or `file_id` (a single .html file of at most 32 MiB) plus `name` and `cover_url`. Then call `get_playable_game_publication` and `publish_website {app_id}`.

**Cost:** hosting/deploy prices NOT FOUND.

---

## 4. Higgsfield Canvas

(There is no product named "Agentic Canvas"; the "Agentic" menu label opens Supercomputer. Higgsfield Canvas is the separate studio at `/canvas-intro`.)

**Entry:** `canvas_create` (returns room_id, canvas_url) or `open_canvas`.
**Nodes (`canvas_add`):** sticky, text, shape, image (from a Higgsfield URL), and generation nodes `kind: image|video` with model/prompt/settings. Connections are data links (e.g. input `start_image`). Add at most about 5 items per call. Use the `final` flag on output nodes.
**Run:** `canvas_run confirm=false` returns the price of the board nodes; get prices here, not from estimate_*. Use `confirm=true` only after the user agrees.
**Other:** `canvas_read {include_results}`, `canvas_update`, `canvas_remove`.

---

## 5. Supercomputer / Skills

- `/supercomputer`: NOT FOUND as a preset (it returns the generic fallback). "Higgsfield Supercomputer" appears only as the name of the community/chat surface: private HF models "run in a Higgsfield Supercomputer chat" and playables publish to the "Higgsfield Supercomputer community".
- Skills: no Higgsfield "skills" catalog tool found. Workflows are served as presets through `get_preset_instructions` (e.g. `/gpu`, `/website-builder-flow`, `/shorts`). A dedicated skills browser is NOT FOUND.

Source: Higgsfield MCP, 2026-12-13 (free read-only calls only).
