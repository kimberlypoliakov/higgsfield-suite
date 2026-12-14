# What https://higgsfield.ai/generate exposes (snapshot 2026-12-13)

`/generate` serves **Cinema Studio** (the "Studios" item in the top nav). The page is mostly client-rendered, so this file records what the server-side HTML exposes: page title, UI strings, nav, footer and the embedded route list. Anything behind sign-in (exact model pickers, per-setting menus) was **not** seen and is taken from the official blog where noted.

## Page identity (verbatim)
- Title: **"Cinema Studio 4.0 — Direct Every Detail | Higgsfield"**
- Meta description: "Control the camera, lighting, color, and acting in every shot with 30+ camera movement presets and 50+ color palettes. Edit each scene independently and extend your story in any direction."
- Image model string shown: **"Higgsfield Soul Cinema 1.5"**, "Next-generation cinema-grade image creation" (`/soul-cinema`).
- Hero: "BRING YOUR STORIES TO LIFE".
- Sidebar: Home · My generations · My elements · My favorites · Community · Projects (Find project.., sort First created / Last created / Last changed / Name A-Z / Name Z-A) · New project · Explore · Collapse sidebar · Resize split view · Download.
- Featured example projects: **The Cully Hill Boys** (https://higgsfield.ai/@higgsfield.studio/projects/cully-hill-boys), **Zephyr Special**, **Hell Grind**.

## Cinema Studio 4.0 controls (not visible in SSR; from https://higgsfield.ai/blog/cinema-studio-4-0-complete-guide , 2026-10-27)
Genre (General, Action, Epic, Drama, Comedy, Horror, Noir) · Era (1960s, 1980s, 1990s, 2000s, 2020s) · Tempo (Auto, Chaotic, Dynamic, Calm, Single shot) · Camera body (Modern, 35mm Film, 8mm Film, DV Camcorder) · Lens (Clean Sharp, Anamorphic, Vintage Anamorphic, Warm Vintage, Halation Vintage) · Aperture (f/1.4, f/4, f/11) · 30+ camera movements · Emotion wheel (8 emotions, tagged to @character) · 50+ colour palettes · Lighting presets (Silhouette, Practicals, Window, Overhead fall, Contre jour, Soft cross) or manual · up to 50 references, up to 30 s, up to 1080p · AI Cast · Elements (@tags; Auto / Character / Location / Prop). Cost: 10 s = 30 / 70 / 160 credits at 480p / 720p / 1080p. The changelog for Dec 11 2026 says the Seedance 2.5 draft is now a "480p Draft" Quality option that can be upscaled to 1080p (https://higgsfield.ai/creator-hub/changelog).

## Global header nav (verbatim labels → target)
Home `/` · Image `/ai/image` · Video `/ai/video` · Audio `/audio` · MCP `/mcp` · **Agentic** `/supercomputer` · Studios `/generate` · Community `/community` · Contests `/community/contests` · Arena `/arena` · Learn `/academy` · More · Enterprise · Pricing.

## Footer "AI-native creative suite" (verbatim; also on every intro page)
- **Create:** AI Video · AI Video Effects · AI Image to Video · AI Text to Video · AI Video Editor · Shorts Studio · Faceless Studio · AI Explainer · AI Image · Edit Image · Inpaint · AI Image Upscaler · AI Video Upscaler · Mixed Media · AI Face Swap · AI Influencer · Apps
- **Video Models:** Seedance 2.5 · Seedance 2.0 (not used in this suite) · Kling 4.0 · HappyWan · Veo 3.1 · MAGI-2 · Wan 3.0 · Grok Imagine 1.5 · Gemini Omni Flash · MiniMax H3
- **Image Models:** Nano Banana 3 · GPT Image 2.6 · Seedream 5.5 · Flux 3.1 Image · Kling Image 4.0 · Ideogram 4.6
- **Studios:** Cinema Studio · Short Drama · Ads Studio · Marketing Studio · Lipsync Studio · Higgsfield Popcorn · Higgsfield Canvas · Higgsfield Mangaka · Higgsfield Genjutsu · Higgsfield Isekai
- **Soul:** Soul 2.0 · Soul ID Character · Soul Cinema
- **Platform:** Supercomputer · AI Motion Designer · MCP/CLI · API · Collab · Games · Reference Extension
- **Resources:** Blog · Help Center · Academy · Prompt Guide
- Footer link targets seen: /seedance/2.5, /kling-4-0-intro, /happy-wan, /magi-2-intro, /nano-banana/3, /chatgpt-image-2-6, /blog/seedream-5-5-higgsfield, /cinematic-video-generator, /short-drama, /canvas-intro, /mangaka-intro, /genjutsu, /isekai-intro, /soul-intro, /character, /soul-cinema, /supercomputer-intro, /ai-motion-designer, /chat-intro, /games-intro, /nano-banana-pro-prompt-guide, /shorts-studio-intro, /faceless-studio-intro, /explainer-intro.
- Supercomputer sidebar (https://higgsfield.ai/supercomputer SSR): Workspaces · New chat · Projects · Skills · Tools · Faceless Studio · Games · Apps · Connectors · Deploy GPU (New).
- Note: there is **no "Agentic Canvas"** label anywhere. "Agentic" is the nav label for Supercomputer, and "Higgsfield Canvas" (`/canvas-intro`) is a separate Studio. The combination is UNVERIFIED.

## Embedded route list (345 paths in the /generate bundle) — notable ones
The page's HTML contains the site's full route list (saved offline: /tmp/claude-0/s/462902011653/scratchpad/web/raw/route_manifest.txt). Paths that point to products not covered in the skill (checked 2026-12-13):
| Route | What it is (verified by fetching the page) |
|---|---|
| `/higgsfield-miracle` | **Higgsfield Miracle — "Real-Time AI Video Editing, Coming Soon"**: "Edit any clip while it plays. Type the change, watch it land." Recolour an object (typed hex), move or remove an object, live text that holds frame to frame, layers, relight ("same take, any light"), texture slider; face, light and camera "stay exactly as shot". FAQ: not a generation model; "in early testing with selected partners"; waitlist; reached via the MCP or the ChatGPT plugin. |
| `/higgsfield-instant` | **Higgsfield Instant for Chrome**: hover "Recreate" on FILMGRAB, Pinterest, Adobe Stock, Tumblr, Instagram, Shutterstock, Envato, X, ShotDeck and Cosmos (right-click elsewhere); modes **Soul** (your Soul character in the reference's style) or **Face Swap**. On YouTube videos that have a Higgsfield guide, a side panel shows timestamped steps, prompts and files; Recreate opens Higgsfield with the prompt and model preselected. This is probably the footer "Reference Extension" (UNVERIFIED mapping). |
| `/app-builder-intro` | **Higgsfield App Builder** (Supercomputer): full-stack apps from one sentence (design, code, database, sign-in, Higgsfield models wired in). Users sign in with their own Higgsfield account and **spend their own credits**. Up to 20 sites a day. Publishes: 25 Starter / 250 Plus / 500 Ultra / 1,000 per seat Business. Custom domain and badge removal from Plus; default host `name.higgsfield.app`. Can list on the marketplace for remix. Also usable via MCP from Claude or Cursor. |
| `/reality-manipulation` | Genjutsu landing page ("Reality Manipulation for Video"): Object Swap / Motion transfer, use cases "Music videos", "Change the details", "One ad, every market". |
| `/taijutsu-intro`, `/tsukuyomi-intro`, `/kaigen-intro` | All three serve the **Isekai** page ("Higgsfield Isekai: Free AI Cartoon Video Generator"). They look like internal code names or aliases; no separate product. |
| `/whats-new` | Same feed as the Creator Hub changelog, with month filters going back to **January 2026** and type filters (Announcement / Release / Feature / Improvement / Fix). |
| Not fetched (names only, UNVERIFIED) | `/higgsfield-assembly`, `/factor-one`, `/factor-two`, `/ooak`, `/reels-studio-intro`, `/drama-ads-intro`, `/url-to-video`, `/script-to-video`, `/holiday-gift`, `/community/rooms`, `/community/originals`, `/community/feed`, `/plugins/{after-effects,blender,davinci,figma,minecraft,photoshop,premiere-pro}`, `/connectors/slack`, `/skills/{ad-multiplier,editorial-motion-graphics,faceless,stickman-cartoon,ugc,website}`, `/nano-banana-2-lite`, `/steal-chrome-extension`, `/manus`, `/cursor`, `/gpt-astra`, `/gpt-skills`, `/cpp-talents`, `/grants`, `/higgsfield-for-good`. |

## Model availability notes (from the changelog and blog)
- Seedream 5.5 and Seedance 2.5 Flash: **not available in the US** (https://higgsfield.ai/creator-hub/changelog/2026-11).
- Nano Banana 3 is "rolling out gradually" (https://higgsfield.ai/blog/nano-banana-3-on-higgsfield).
- Unlimited and free generations apply on the website only, not via MCP or CLI (https://higgsfield.ai/blog/ai-video-generation-claude-agent-pipeline).
