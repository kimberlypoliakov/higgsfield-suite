# Higgsfield Community — creators, winning content, trends (snapshot 2026-12-13)

Sources: the SSR data of https://higgsfield.ai/community , https://higgsfield.ai/community/creators and https://higgsfield.ai/community/blogs (saved 2026-12-13 and parsed offline). Counts reflect what the server rendered on those pages (53 featured projects, 46 "shots" with full prompts, 20 top creators, 50 community blog cards); they are not totals for the whole site. The Community launched on 2026-10-15 (https://higgsfield.ai/creator-hub/changelog/2026-10). Rating points and Recreate are explained in https://higgsfield.ai/blog/higgsfield-community .

## 1. What wins: featured projects
- **Format:** almost all are **narrative short films**. Of 53 featured projects, 52 are `film` and 1 is a `carousel`. Median length is about **5.4 min** (range 1:03–22:10). 39 of 53 are Film Festival entries (`ai_film_festival`, Aug–Sep 2026) and 3 are Talent Contest entries. 52 of 53 have "show prompts" switched on, so the full prompts are public and can be recreated.
- **Most-viewed** (views on 2026-12-13; URL pattern `https://higgsfield.ai/@<user>/projects/<slug>`):
  | Project | Creator | Views | Logline (from the description) |
  |---|---|---|---|
  | don-t-poison-ivy | joeysnoisygroup | 103K | hand-made-looking tale of a house full of growth |
  | fallen-leaves | jacob_everett | 102K | war-torn province, a peasant woman before her executioners |
  | detour | aist | 91K | road-movie odd couple |
  | control | pietromalegori | 88K | near-future overpopulation sci-fi |
  | the-tortoise-and-the-hare | benhamin | 84K | rabbit expedition, tomb-raider parody |
  | the-kiss | seifhussam | 74K | brothers, nightmare thriller |
  | charmed | drm1 | 68K | deadpan Cinderella-as-crime-procedural comedy |
  | thread | pandaproduction | 63K | poetic urban grief/joy piece |
  | the-prompter | allan_ripley | 61K | meta AI-researcher thriller |
  | to-live-another-morning | shox_digital | 59K | Cairo morning romance |
  | fukushima | aist | 55K | disaster docudrama |
  | one-day-with-mr-otter-higgsfield-originals | fotachu | 51K | 21-min kids' spy animation (Higgsfield Originals) |
- **Recurring winning patterns** (from these loglines): a high-concept one-line hook; a genre twist on a familiar tale (fairy tale as a crime procedural, fable as a tomb raid); a strong period or place (WWI, Fukushima, Cairo, Korean palace drama *hwando-seol*); a **hand-made or 2D look** standing out among photoreal work (*let-me-grow* "hand-drawn, tender surreal", *don-t-poison-ivy* "hand-made"). The Film Festival gave category awards; "Art Direction" is the only award label in this data.
- **Vertical serial drama is emerging:** bp180theater, "AI 막장드라마 «혈압극장» 연출", makes Korean makjang (melodrama) episodes with Seedance 2.5 (https://higgsfield.ai/community/creators). Compare Short Drama Studio, launched 2026-11-16.

## 2. Top creators (by rating, from /community/creators)
| Creator | Headline (verbatim) | Location | Views | Rating |
|---|---|---|---|---|
| joeysnoisygroup | Skills Creator on YouTube | nyc | 297.6K | 419 |
| allan_ripley | AI-native filmmaker · Midnight Monkeys | France | 93.4K | 388 |
| stadolnikstudio | Director & AI Filmmaker · Animated Shorts & Brand Films | World | 28.2K | 240 |
| jun_pabon | Jun Pabon | Colombia | 22.2K | 210 |
| alpius | Creator | Miami | 23.0K | 156 |
| dwlsdigital | Film director | Indonesia | 16.6K | 97 |
| visuallyxx | VIDEO EDITOR x AI FILMMAKER | RO | 6.5K | 90 |
| code-oneshot | Directing Chaos, One Prompt at a Time | Cyprus | 54.9K | 87 |
| eduinr | AI Creator, Film Director | Poland | 7.6K | 62 |
| deyo | Filmmaker \| Creative Director \| Storyteller | Berlin | 17.5K | 32 |
Profile URL: `https://higgsfield.ai/@<username>`. Most creators call themselves "AI filmmaker" or "director". Their reach is modest (most have under 500 followers), so a few strong films can put a newcomer near the top of the board.

## 3. Shots: which models the community actually uses
46 public "shots" with full prompts (field `job.jobSetType`):
- `seedance_2_5` **19** (+ `seedance_unlimited` 1, `seedance_2_0` 1, not used in this suite). Seedance 2.5 is the default video workhorse.
- `text2image_soul_v2` **8** (Soul 2.0 stills).
- `hf_mult_motion_control` **5** and `hf_mult_replace_object` 1. These are Genjutsu motion transfer and object swap (job-type mapping per the Higgsfield MCP server notes; mapping UNVERIFIED on the website).
- `nano_banana_2` **5**, `nano_banana_2_1` 1.
- `gpt_image_2_6` 2 (+1 Flare).
- `soul_cinematic` 1, `happy_wan` 1.
At this snapshot, Nano Banana 3, HappyWan and MAGI-2 were barely present among shots because they are new. Arena rankings put HappyWan at #1 for video (https://higgsfield.ai/arena).

## 4. Prompt house style seen in top shots (quoted from the prompts)
- **Reference tagging with roles:** `<<<image_1>>> — reference for the woman, white-gloved usher, collection tray, congregation and church interior.` (@deyo, seedance_2_5). An "ACTIVE REFERENCES" block lists each image, video or audio reference and its job (`<<<video_1>>> – Original soundtrack and master reference for all vocal synchronization and editing`).
- **Format line first:** `Exactly 4 seconds, 16:9. ONE CONTINUOUS HANDHELD SHOT. Fixed 35mm lens, no zoom.` or `FORMAT MODE: 10 seconds, 16:9 widescreen, 24fps, cinematic multi-shot editing with five distinct camera setups.`
- **Timecoded beats to two decimals:** `0.00–0.80 — … 0.80–2.00 — … 2.00–3.30 — …`, with continuity rules inside each beat ("Keep the tray continuously in view").
- **Labelled sections:** SCENE CONTEXT (place, year, genre reference such as "late-1980s Hollywood love story"), CHARACTER AND WARDROBE, weather lock, light and colour.
- **Chinese-language Seedance prompts** are common among top creators (@code-oneshot, @alpius). They use section headers 「参考说明」 (reference notes), 「天气锁定｜风沙」 (weather lock: wind and sand, with a fixed wind direction "从画面右边吹向左边", right to left, for the whole clip), and 「光线/色彩」 (light/colour, "only two accent colours"). The audio rule goes first: `无 bgm，只生成环境音和动作音、指定英文对白` ("no BGM; only ambience and action sounds; specified English dialogue").
- **Negative camera rules for creature shots:** "绝不随机摇晃，绝不突然绕到正面，绝不进行脸部特写、英雄低角度…" ("never random shake, never suddenly circle to the front, no face close-ups or hero low angles"). The camera is justified physically ("shot by another real aerial camera vehicle in strong wind") (@alpius; shot on seedance_2_0, which is not used in this suite: apply the technique in Seedance 2.5).
- **Anatomy locks against model clichés:** "must not become an ordinary lion, goat, minotaur, wolf, bear or dragon" (@alpius).
- **Genjutsu swaps in plain language** (Korean): `<<<video_1>>>속 춤추는 고양이를 <<<image_1>>>고양이로 교체해줘` ("replace the dancing cat in video_1 with the cat from image_1"), plus a short body-shape note (@eduinr, hf_mult_motion_control).
- **Nano Banana edit prompts:** `Use the first image as the exact base` … `CHANGE ONLY …`.
- **Looks that recur:** 1980s/90s cel-anime, 16mm/VHS/DV textures, 1990s hip-hop music-video pastiche (@deyo), deadpan "16mm" comedy, mech battles (@code-oneshot "MK vs PR").
Full raw prompts: /tmp/claude-0/s/462902011653/scratchpad/web/shots_readable.txt (offline copy; not part of the skill).

## 5. Community blogs (creator-written guides, Dec 4–12 2026)
The titles and view counts come from https://higgsfield.ai/community/blogs . The article bodies are on a host the proxy blocked, so **the contents are UNVERIFIED and only the titles are known.**
| Date | Views | Title | URL |
|---|---|---|---|
| 12-07 | 10,980 | How to Make Better AI Videos Without Wasting Your Credits | https://higgsfield.ai/@youtubeteam/blogs/how-to-make-better-ai-videos-without-wasting-your-credits |
| 12-05 | 9,272 | Make Your First AI Video with Higgsfield | https://higgsfield.ai/@adilinthewildtempo/blogs/make-your-first-ai-commercial-with-higgsfield |
| 12-07 | 6,498 | How to Make a Full AI Video in One Claude Chat | https://higgsfield.ai/@flow_creative_123/blogs/how-to-make-better-ai-videos-without-wasting-your-credits-mcp |
| 12-07 | 4,836 | How to Make 45-Second AI Videos: 21 HappyWan Prompts | https://higgsfield.ai/@adilinthewildtempo/blogs/happywan-prompts |
| 12-10 | 4,543 | Build a Roblox Game in 2 Hours With Claude: Every Prompt + Both Skills | https://higgsfield.ai/@sanjii/blogs/build-a-roblox-game-in-2-hours-with-claude-every-prompt-both-skills |
| 12-04 | 3,221 | How to Create Consistent AI Animated Characters | https://higgsfield.ai/@higgsfield.studio/blogs/how-to-create-consistent-ai-animated-characters |
| 12-05 | 2,876 | CONTROL THE SCENE! | https://higgsfield.ai/@kentdhani/blogs/control-the-scene |
| 12-07 | 2,814 | How to Make Realistic AI Films: Dinosaurs in New York | https://higgsfield.ai/@kaye_creatives/blogs/how-to-make-realistic-ai-films-dinosaurs-in-new-york |
| 12-08 | 2,730 | HappyWan Build a Brand Marketing Package: From Logo to Product Ads | https://higgsfield.ai/@adilinthewildtempo/blogs/build-a-brand-marketing-package-with-ai-from-logo-to-product-ads |
| 12-07 | 2,351 | HappyWan For Animation | https://higgsfield.ai/@higgsfield.studio/blogs/happywan-for-animation |
| 12-07 | 2,110 | How to Make AI Video Ads a Business Will Pay For | https://higgsfield.ai/@creator_toolkit/blogs/how-to-make-better-ai-videos-without-wasting-your-credits-make |
| 12-06 | 2,021 | How to Turn Any Recipe Into an Anime Cooking Video with Seedance 2.5 | https://higgsfield.ai/@s_wommack/blogs/how-to-turn-any-recipe-into-an-anime-cooking-video-with-seedance-2-5 |
| 12-09 | 1,556 | Forget Blender. ThreeJS + Claude Is The New AI Video Meta. | https://higgsfield.ai/@chaseai/blogs/forget-blender-threejs-claude-is-the-new-ai-video-meta |
| 12-07 | 1,322 | How I Made a 45-Second AI Commercial With WAN 4.0 (Full Prompts) | https://higgsfield.ai/@sanjii/blogs/how-i-made-a-45-second-ai-commercial-with-wan-4-0-full-prompts |
| 12-08 | 1,213 | Happy Wan first look: a VR glasses commercial through five worlds, every prompt | https://higgsfield.ai/@thomas_lundstrom/blogs/happy-wan-first-look-a-vr-glasses-commercial-through-five-worlds-every-prompt |
| 12-12 | 1,071 | How To Make an Insane AI Short Drama in 30 Minutes | https://higgsfield.ai/@adilinthewildtempo/blogs/how-to-make-an-insane-ai-short-drama-in-30-minutes |
Note: one creator calls the 45-s model "WAN 4.0". Whether HappyWan is marketed elsewhere as Wan 4.0 is **UNVERIFIED**; Higgsfield itself only says "HappyWan / Happy Wan" from Alibaba (https://higgsfield.ai/blog/happy-wan-on-higgsfield).

## 6. Trends (December 2026), with evidence
1. **HappyWan 45-second single-takes and commercials** dominate the new guides (5 of the top 16 community blogs), and HappyWan leads the Arena video board at 1198 (https://higgsfield.ai/arena).
2. **Claude + Higgsfield MCP as the production pipeline:** full video in one chat, Roblox/ThreeJS games, ad campaigns. Supported by official posts (https://higgsfield.ai/blog/full-ad-campaign-inside-claude) and the new Academy course build-3d-games-mcp.
3. **Credit efficiency:** the most-read community guide is about not wasting credits. The official advice is to draft at 480p and then upscale (https://higgsfield.ai/creator-hub/changelog , Dec 11).
4. **Narrative short films and contests drive the views:** Film Festival, Talent Contest ($1M), the $2M AI Film Workshop, Prompt Battle ($500K) and the weekly challenges (https://higgsfield.ai/community/contests).
5. **Monetisation content:** "4 Ways to Make \$10K a Month With AI", "AI video ads a business will pay for", and the official Affiliate and Talent programs.
6. **Stylised animation is growing next to photoreal:** anime cooking, manga to anime (Kling 4.0 frames), Isekai personal cartoons, hand-drawn festival winners.
