# Higgsfield Academy — full catalog vs. our course notes (snapshot 2026-12-13)

Sources: academy sitemap https://higgsfield.ai/academy/sitemap.xml (17 course pages + 178 lesson URLs), catalog payload of https://higgsfield.ai/academy/courses, landing page https://higgsfield.ai/academy, lesson pages under https://higgsfield.ai/academy/courses/<course>/<lesson>.

**Result:** 17 courses are live. 15 match our `references/courses/*.md`. **2 courses are NEW to us: `ai-creation` (8 lessons) and `build-3d-games-mcp` (10 lessons).** No new lessons were added to the 15 courses we already have.

Limits of this snapshot:
- Lesson pages server-render only metadata + a short summary (`mdxTree`). The full transcripts are WebVTT files and the PDFs/skills are on `d2245ubjcvacnx.cloudfront.net`, which this session's proxy blocks. So the NEW-course digests below come from the lesson-page text, homework definitions and the blog post https://higgsfield.ai/blog/higgsfield-academy. The PDF/skill contents are **UNVERIFIED**.
- The `ai-creation` lessons 6–7 are locked for logged-out visitors and returned no body text.

## Catalog

| # | Course (slug) | Title | Lessons | Min | Level | Category | Published / updated | We have it? |
|---|---|---|---|---|---|---|---|---|
| 1 | [`blockbuster-4k`](https://higgsfield.ai/academy/courses/blockbuster-4k) | Blockbuster 4K: The AI Filmmaking Pipeline | 10 | 40 | Intermediate | movie-making | 2026-07-18 / 2026-10-16 | yes (`courses/blockbuster-4k.md`) |
| 2 | [`santiago-cinematic`](https://higgsfield.ai/academy/courses/santiago-cinematic) | Build an Ultra-Realistic Short Film in 4K | 19 | 33 | Intermediate | movie-making | 2026-07-21 / 2026-10-07 | yes (`courses/santiago-cinematic.md`) |
| 3 | [`ai-vfx-real-footage`](https://higgsfield.ai/academy/courses/ai-vfx-real-footage) | Add AI VFX to Real Footage | 11 | 12 | Advanced | movie-making | 2026-07-25 / 2026-10-07 | yes (`courses/ai-vfx-real-footage.md`) |
| 4 | [`ai-animated-short`](https://higgsfield.ai/academy/courses/ai-animated-short) | Make an AI Animated Short | 11 | 17 | Intermediate | movie-making | 2026-07-25 / 2026-10-07 | yes (`courses/ai-animated-short.md`) |
| 5 | [`seedance-25-ai-filmmaking`](https://higgsfield.ai/academy/courses/seedance-25-ai-filmmaking) | How to evaluate AI filmmaking demos | 11 | 20 | Beginner | movie-making | 2026-08-07 / 2026-08-10 | yes (`courses/seedance-25-ai-filmmaking.md`) |
| 6 | [`ai-ad-3-step`](https://higgsfield.ai/academy/courses/ai-ad-3-step) | The 3-Step Realistic AI Ad Workflow | 16 | 36 | Intermediate | ugc-social-content | 2026-07-25 / 2026-10-07 | yes (`courses/ai-ad-3-step.md`) |
| 7 | [`claude-higgsfield-ai-ad-agency`](https://higgsfield.ai/academy/courses/claude-higgsfield-ai-ad-agency) | Build an AI Ad Agency with Claude + Higgsfield | 12 | 22 | Beginner | ugc-social-content | 2026-08-07 / 2026-08-10 | yes (`courses/claude-higgsfield-ai-ad-agency.md`) |
| 8 | [`cinematic-realism-4k`](https://higgsfield.ai/academy/courses/cinematic-realism-4k) | Seedance 4K: Cinematic Realism | 8 | 14 | Intermediate | movie-making | 2026-07-25 / 2026-10-07 | yes (`courses/cinematic-realism-4k.md`) |
| 9 | [`brand-visuals-ai`](https://higgsfield.ai/academy/courses/brand-visuals-ai) | Build a Brand's Visuals with AI | 9 | 26 | Intermediate | ugc-social-content | 2026-07-25 / 2026-10-07 | yes (`courses/brand-visuals-ai.md`) |
| 10 | [`cinematic-ad-e2e`](https://higgsfield.ai/academy/courses/cinematic-ad-e2e) | Make a Cinematic Ad End-to-End | 10 | 46 | Intermediate | ugc-social-content | 2026-07-25 / 2026-10-07 | yes (`courses/cinematic-ad-e2e.md`) |
| 11 | [`automate-faceless-niche`](https://higgsfield.ai/academy/courses/automate-faceless-niche) | Automate a Faceless Niche Channel | 11 | 10 | Intermediate | automate-agents | 2026-07-25 / 2026-10-07 | yes (`courses/automate-faceless-niche.md`) |
| 12 | [`faceless-channel`](https://higgsfield.ai/academy/courses/faceless-channel) | Build a Faceless Channel | 7 | 14 | Beginner | ugc-social-content | 2026-07-25 / 2026-10-07 | yes (`courses/faceless-channel.md`) |
| 13 | [`mix-ai-real-footage`](https://higgsfield.ai/academy/courses/mix-ai-real-footage) | Mix AI with Real Footage | 10 | 5 | Intermediate | ugc-social-content | 2026-07-25 / 2026-10-07 | yes (`courses/mix-ai-real-footage.md`) |
| 14 | [`build-3d-games-mcp`](https://higgsfield.ai/academy/courses/build-3d-games-mcp) | Build 3D Games with MCP | 10 | 12 | Beginner | automate-agents | 2026-07-25 / 2026-10-07 | **NEW** |
| 15 | [`cinematic-car-commercial`](https://higgsfield.ai/academy/courses/cinematic-car-commercial) | Direct a cinematic AI car commercial | 11 | 35 | Intermediate | ugc-social-content | 2026-08-09 / 2026-08-10 | yes (`courses/cinematic-car-commercial.md`) |
| 16 | [`direct-ai-fight-scenes`](https://higgsfield.ai/academy/courses/direct-ai-fight-scenes) | Direct AI fight scenes through controlled iteration | 5 | 16 | Intermediate | movie-making | 2026-08-09 / 2026-08-10 | yes (`courses/direct-ai-fight-scenes.md`) |
| 17 | [`ai-creation`](https://higgsfield.ai/academy/courses/ai-creation) | AI Creation: First Steps | 8 | 102 | Beginner | movie-making | 2026-10-16 / 2026-12-02 | **NEW** |
The order is the catalog order on https://higgsfield.ai/academy/courses. The landing page's ItemList features only #1–#4. The /academy hero ("Learn AI video from zero. 7 lessons. 90 minutes", certificate, "Start for free") points to `ai-creation`.

Note: The catalog says `santiago-cinematic` has 19 lessons. The sitemap lists 19 lesson URLs, and we have all of them.

Other Academy-adjacent items from the academy sitemap and landing page:
- **Filmmaker Grant** https://higgsfield.ai/filmmaker-grant: up to 200K generation credits. There is no application: the team reviews published Open Projects every week. Criteria: "Idea. Taste. Craft." Craft means consistent characters, clean cuts, sound that fits, and a finished project.
- **AI Filmmaking Workshop** https://higgsfield.ai/ai-filmmaking-workshop: live on YouTube, Wed **Dec 16, 2026, 10 AM PT** (18:00 UTC per the changelog). Topics: character consistency (face, body, voice), production problems, workflow and QC, and a live build of a cinematic scene. 500,000 credits are given away during the stream. The changelog calls it "The $2M AI Film Workshop" (~5 h, built on what the team learned making *Arena Zero 2*): https://higgsfield.ai/creator-hub/changelog
- The "Want more?" YouTube extras on /academy are titled: "Claude Opus 5.5 + Higgsfield Make Insane Motion Graphics! (Claude Motion)", "Claude Opus 5.5 Made Aura Farming Clipping Faster than Ever!", "How To Prompt Like a Director Using Opus 5.5 + Seedance 2.5 (Full Workflow)", "Can AI Beat VFX? (feat. ErikDoesVFX)", "GPT-6 Astra Changed Meta Ads Forever!", "Did AI Change Editing Forever? (GPT-6 Astra + DaVinci Resolve)". Only the titles were seen; the content is UNVERIFIED.
- Changelog 2026-08-10: "Academy was redesigned around interactive video lessons. The old courses are retired." Changelog 2026-10-16: the Academy added AI Creation: First Steps. https://higgsfield.ai/creator-hub/changelog/2026-08 , https://higgsfield.ai/creator-hub/changelog/2026-10
- The Community rating gives **+15 rating points** for completing the Academy beginner course: https://higgsfield.ai/blog/higgsfield-community

---

## NEW course 1 — `ai-creation` · "AI Creation: First Steps"
URL: https://higgsfield.ai/academy/courses/ai-creation · Beginner · 8 parts (intro + 7 lessons) · 1 h 42 min (102 min) · certificate. Published 2026-10-16, updated 2026-12-02. "Created by Higgsfield Academy". The course payload lists David Matamoros as author (UNVERIFIED whether he is the presenter).

Objectives, verbatim from the course payload:
1. "Develop a clear scene brief and video prompt before generating"
2. "Create and edit character, product, and location assets"
3. "Direct framing, movement, timing, and sound with references"
4. "Review generated takes and make focused revisions"

| # | Lesson | URL | What it teaches (page summary) | Homework (verbatim; required to unlock) | Downloads listed (content UNVERIFIED) |
|---|---|---|---|---|---|
| 0 | Welcome to AI Creation | https://higgsfield.ai/academy/courses/ai-creation/introduction | "Start with the course introduction, then follow the seven lessons in order." | — | — |
| 1 | Your First Video | https://higgsfield.ai/academy/courses/ai-creation/your-first-video | "Describe a scene and generate a short video. Use the visual companion to review prompt structure, generation settings, and ways to develop your scene." | "Create three videos: one with a simple prompt, one with SuperComputer, and one using a preset." / "Use the same idea for the first two videos and your own photo for the preset." | Your First Video — Visual Companion.pdf |
| 2 | Second Brain | https://higgsfield.ai/academy/courses/ai-creation/second-brain | "Give the assistant a job and develop an idea through conversation… briefing, research, scene development, and revisions." | "Turn your own idea into a 15-second video with SuperComputer." / "Answer its questions and review the prompt before generating." | Second Brain — Visual Companion.pdf |
| 3 | Product Images and Ads | https://higgsfield.ai/academy/courses/ai-creation/product-images-and-ads | "Prepare references, make useful product photos, and choose a video format." | "Create three campaign photos and one vertical ad for a product of your choice, using one location." / "Use your original product photo as a reference. A creator is optional." | Visual Companion.pdf; **Lesson3-ugc-video-creator.md** (a UGC video creator skill); Lesson-3-Final-Assets.zip |
| 4 | Create and Edit Assets | https://higgsfield.ai/academy/courses/ai-creation/create-and-edit-assets | "Create and edit locations and characters for your scene." | "Create one character sheet, then generate and edit a location." / "Add the character sheet and the location before and after your edit." | Visual Companion.pdf; Image and Prompt Library.pdf; **CINEIMAGE skill.zip** |
| 5 | Shot Sizes and Prompting | https://higgsfield.ai/academy/courses/ai-creation/shot-sizes-and-prompting | "Plan the frame, write the action, and refine a take… references, shot timing, and revision." | "Create a scene, change one thing in the prompt, and generate it again." / "Add both videos: before and after the change." | Shot Sizes and Prompting.pdf (9 pp); Camera — Shot Sizes, Angles and Movement.pdf |
| 6 | Direct Your Own Scene | https://higgsfield.ai/academy/courses/ai-creation/direct-your-own-scene | Locked when logged out. Blog: "Staging a scene from start to finish". | UNVERIFIED | UNVERIFIED |
| 7 | Course Field Guide | https://higgsfield.ai/academy/courses/ai-creation/course-field-guide | Locked when logged out. Blog: "Reference material for the whole course". | UNVERIFIED | UNVERIFIED |

Key techniques this course teaches (from the pages above and https://higgsfield.ai/blog/higgsfield-academy):
- **Three entry routes to a first video:** a plain prompt, **Supercomputer** (the agent asks questions and writes the prompt; you review it before generating), and a **preset** with your own photo. Learners compare the same idea made the plain-prompt way and the Supercomputer way.
- **"Second Brain":** give the AI assistant a *job* and develop the idea through conversation (brief → research → scene development → revisions) before generating.
- **Product workflow:** use the original product photo as the reference, make 3 campaign stills plus 1 vertical ad, and keep **one location** for consistency. A "creator" (presenter) is optional.
- **Assets first:** make a character sheet, then generate a location and edit it. Keep the before and after versions.
- **One-variable iteration:** "change one thing in the prompt, and generate it again", then compare before and after. This is the same discipline as the blog's "Common mistakes" lists.
- Access rules: homework accepts only generations from the last 3 days, and each generation can be submitted once. Homework is not graded and only unlocks lessons. Submitting the lesson 3 assignment opens lesson 4. Rewards: Certificate of Completion, "Foundation" achievement, and a "Creator Drop". Source: https://higgsfield.ai/blog/higgsfield-academy
- No prompts are shown verbatim on the pages; they are inside the PDFs, which this session could not fetch (UNVERIFIED).

## NEW course 2 — `build-3d-games-mcp` · "Build 3D Games with MCP"
URL: https://higgsfield.ai/academy/courses/build-3d-games-mcp · Beginner · 10 lessons · 12 min · category automate-agents · published 2026-07-25. Presenter: "Adil", who says he is a computer-science graduate.

Objectives, verbatim: "Connect the MCP workflow and build three distinct game prototypes" · "Publish a prototype to the marketplace with the required presentation assets" · "Compare MCP-assisted work with Claude alone, then evaluate cost, early results, and studio feedback".

| # | Lesson | URL | Key points |
|---|---|---|---|
| 1 | Intro: Three Real Games, Zero Code | https://higgsfield.ai/academy/courses/build-3d-games-mcp/intro-three-games-no-code | 3 multiplayer games in one afternoon → ~4,000 players and 120 remixes overnight. Problem: games from Claude alone "work mechanically but look unfinished" (capsule characters, grey boxes, one flat texture). Fix: **Claude Fable 5 for game logic + Higgsfield MCP for assets** (skins, textures, environments). |
| 2 | Setup: MCP Connector and Skill | https://higgsfield.ai/academy/courses/build-3d-games-mcp/setup-mcp-and-skill | Takes ~30 s. Two pieces: (1) paste the Higgsfield MCP connector into Claude and sign in, (2) a **custom game skill** that plans the game before any code is written. The skill and prompts are "in the description" (the YouTube description; not fetched, UNVERIFIED). |
| 3 | Scene 1: The Pirate Game | https://higgsfield.ai/academy/courses/build-3d-games-mcp/scene-1-the-pirate-game | A **one-sentence prompt** builds a first-person galleon game: steering, cannons, boarding, a sword fight. Every texture and sound is generated (wood grain, pirates and navy sailors). |
| 4 | With MCP vs. Claude Alone | https://higgsfield.ai/academy/courses/build-3d-games-mcp/mcp-vs-claude-alone | The same sentence and model run without the MCP and skill → the same logic but grey shapes. The MCP also **hosts multiplayer and syncs players**: a friend joins by link, with no backend developer or servers. |
| 5 | Scene 2: Blockfield Shooter | https://higgsfield.ai/academy/courses/build-3d-games-mcp/scene-2-blockfield-shooter | The skill **interviews you first, like a studio scoping a client**, then writes a full design document (mechanics, art direction, level structure, sound). That document, not the one-liner, builds the game. Auto-deploys to a live link. Weapons differ (a slow zooming sniper; a bazooka that destroys blocks). |
| 6 | Scene 3: NeonSlice Fruit Slicer | https://higgsfield.ai/academy/courses/build-3d-games-mcp/scene-3-neonslice-fruit-slicer | Webcam hand-tracking: your fingertip is the blade. Hand tracking, velocity prediction and physics combined in the browser from one prompt. |
| 7 | Publishing to the Marketplace | https://higgsfield.ai/academy/courses/build-3d-games-mcp/publishing-to-the-marketplace | After building, the skill asks whether to **publish to the Higgsfield marketplace**: the game gets discovered, played and **remixed** by strangers. The marketplace was "only launched this week", so there is an early-mover advantage. |
| 8 | The Results I Woke Up To | https://higgsfield.ai/academy/courses/build-3d-games-mcp/the-results-i-woke-up-to | Blockfield: ~4,000 players overnight with no promotion, up to 22 concurrent in one arena, **121 remixes**. |
| 9 | What Three Games Actually Cost | https://higgsfield.ai/academy/courses/build-3d-games-mcp/what-three-games-cost | **$68 total** for all 3 games, failed generations included. The credit breakdown came from asking Claude. Funnel: marketplace = free hosting and validation → you own the code → take winners to digital distribution platforms. |
| 10 | Studio Reaction and Wrap-Up | https://higgsfield.ai/academy/courses/build-3d-games-mcp/studio-reaction-and-wrap-up | The games were sent to Smilegate (the CrossFire studio, 670M+ players) for an unscripted CEO reaction. All 3 games are published with remix enabled. |

Techniques to adopt: (1) Pair an LLM for logic with Higgsfield MCP for assets. (2) Use a skill that **interviews and then writes a design doc** before building. This brief-first pattern matches "Second Brain" above and Supercomputer. (3) Deploy and publish so the remix count gives you free signal. Related: the Higgsfield Playable / Games product (changelog 2026-10-26, https://higgsfield.ai/blog/higgsfield-playable-ads-and-games) and the community blog "Build a Roblox Game in 2 Hours With Claude: Every Prompt + Both Skills" (https://higgsfield.ai/@sanjii/blogs/build-a-roblox-game-in-2-hours-with-claude-every-prompt-both-skills; content not fetchable, UNVERIFIED). No prompts are shown verbatim on the lesson pages.
