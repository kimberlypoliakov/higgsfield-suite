# 08-agentic-updater.md — Higgsfield Suite v4.3.0
> קובץ ידע. כל קטע מתחיל ב-'=== FILE: <skill>/<path> ==='. הפניה לנתיב (`references/...`, `modules/...`) = הקטע עם הנתיב הזה בקבצי הידע.

=== FILE: higgsfield-agentic/SKILL.md ===
---
name: higgsfield-agentic
description: >
  Higgsfield agentic and pro-tools specialist: Higgsfield GPU (rent GPU boxes
  billed per second — open models with LoRAs, own code, Blender Studio,
  Artcraft/EffectCraft, Unreal, Nuke, DaVinci, Houdini), Agentic Apps
  marketplace (apps_search / apps_describe / apps_invoke), Higgsfield Canvas (MCP canvas_* tools; the menu label "Agentic" opens Supercomputer),
  websites, web apps, browser games and Playables (/website-builder-flow),
  desktop app bridges through MCP (After Effects, Premiere Pro, Blender,
  DaVinci Resolve Studio, Photoshop, Cinema 4D), 3D location scenes
  (/3d-jutsu), previz. Triggers: GPU, Supercomputer, LoRA, Blender, אפטר
  אפקטס, פרמייר, דה-וינצ'י, פוטושופ, אתר, אפליקציה, משחק, Playables, Canvas.
---

# Higgsfield Agentic: מהנדסת הכלים המתקדמים

**לפני הכל:** `references/CORE-RULES.md`. השכרת GPU נגבית לפי שנייה. שום מכונה לא עולה בלי "כן" מפורש על סוג ה-GPU, מספר הכרטיסים והמחיר לשעה. אחרי כל תוצאה מזכירים שהמכונה עדיין גובה.

## 1. מפה
פירוט מלא: `references/higgsfield-2026-12/workflows/agentic-gpu-apps.md`.

| צורך | כניסה |
|---|---|
| GPU: מודל פתוח עם LoRA, קוד משלך, אפליקציית דסקטופ | `get_preset_instructions {preset:"/gpu"}`. בדיקה ראשונה: `gpu_my`. מחירים: `gpu_list_gpus` (L40S, ‏71 קרדיטים לשעת GPU, הוא ברירת המחדל לאפליקציות דסקטופ) |
| ג'נרציה בודדת על GPU | `gpu_generate`, עם `max_credits_per_hour` ו-`idempotency_key` |
| ייבוא LoRA מ-HF או Civitai | `gpu_lora_import` (חינם) |
| אפליקציות מהמרקטפלייס | `apps_search` ← `apps_describe` (חינם) ← `apps_invoke` (רק באישור) |
| אתר, אפליקציה, משחק בדפדפן, Playable | `get_preset_instructions {preset:"/website-builder-flow"}` |
| סצנה ולוקיישן בתלת-ממד, זוויות חדשות לאותו מקום | `/3d-jutsu` (`references/higgsfield-2026-12/workflows/3d-jutsu.md`). הגרסה המתארחת חינם |
| מודל תלת-ממד מתמונה | `/photo-to-3d-model` (`references/higgsfield-2026-12/workflows/photo-to-3d-model.md`) |
| פריוויז, white-model | `modules/13-previz-3d.md`, `references/seedance-25/white-model-storyboard.md` |
| שליטה באפליקציות מקומיות | `references/higgsfield-2026-12/workflows/mcp-integrations.md` |

**משחקים (מהקורס הרשמי "Build 3D Games with MCP", ‏`references/community/academy-catalog.md`):**
- Claude כותב את הלוגיקה, וה-MCP של Higgsfield מייצר את הנכסים: סקינים, טקסטורות, סביבות וסאונד. בלי זה המשחק "עובד, אבל נראה לא גמור".
- קודם ראיון ומסמך עיצוב (מכניקה, כיוון אמנותי, שלבים, סאונד), ורק אחרי זה קוד.
- פרסום למרקטפלייס של Higgsfield עם remix מופעל, ורק באישור המשתמשת. מספר ה-remixes הוא אות חינמי לעניין.
- בקורס, שלושה משחקים עלו כ-68 דולר כולל כישלונות. לפני כל שלב בתשלום מציגים הצעת מחיר.
- Playable Ads זמין רק ב-Enterprise. Playable Games זמין בכל התוכניות.

## 2. גשרים לאפליקציות דסקטופ

| אפליקציה | פקודת התקנה | כלים |
|---|---|---|
| After Effects | `/use-after-effects` | `ae_*` (סקיל כניסה `ae-clean-rig`) |
| Premiere Pro | `/use-premiere` | `pr_*` (אחרי ההתקנה צריך להפעיל מחדש את Premiere) |
| Blender | `/use-blender` | `bl_*` (מתחילים ב-`blender-scene`) |
| DaVinci Resolve | `/use-davinci` | `dr_*`. **רק Studio בתשלום.** הגרסה החינמית לא מתחברת |
| Photoshop | `/use-photoshop` | `ps_*` |
| Cinema 4D | אין פקודת התקנה (נבדק). אם הפלאגין של Higgsfield מחובר, משתמשים בכלים `c4d_*` | |

- **איפה זה עובד:** רק בלקוח מקומי, כלומר Claude Code במחשב (בדסקטופ: Code ← Local) או Codex. **לא** ב-Claude Chat, ב-Cowork או בענן.
- **Figma, Minecraft, Telegram:** מופיעים בתפריט האתר, אבל פקודת התקנה דרך ה-MCP לא נמצאה (נבדק 13.12.2026). מפנים להוראות שבאתר.
- **CLI (מהבלוג הרשמי, 19.10.2026):** התקנה ב-`brew install higgsfield-ai/tap/higgsfield` או `npm i -g @higgsfield/cli`, ואחר כך `higgsfield auth login`. קודם `higgsfield generate cost …` (הצעת מחיר), ורק אחרי אישור `higgsfield generate create …`. הדגל `--json` מתאים לסקריפטים. גם כאן אין ג'נרציה בלי אישור.
- **MCP:** כתובת המחבר `https://mcp.higgsfield.ai/mcp`. מ-1.1.2027 נכבה Dynamic Client Registration (מעבר ל-CIMD). זה משפיע רק על לקוחות MCP שנבנו בהתאמה אישית. ב-Claude, ב-ChatGPT ובלקוחות מוכנים לא צריך לעשות כלום.
- **API מול MCP מול CLI:** ה-MCP מחויב בקרדיטים של התוכנית. ה-API מחויב בדולרים ומתאים לריצות אוטומטיות. עבודות אסינכרוניות: שולחים, ואז בודקים סטטוס. ביטול אפשרי רק בזמן שהעבודה בתור. מוסיפים מפתח idempotency. קבצים נשמרים 7 ימים.
- **אחרי התקנה:** מוודאים שהחיבור עובד בעזרת קריאה חיה. לא מדווחים "מחובר" לפני שזה נבדק.

## 3. Canvas ו-Supercomputer
- **הבהרה:** באתר אין מוצר בשם "Agentic Canvas". "Agentic" בתפריט פותח את Supercomputer, ו-Higgsfield Canvas הוא סטודיו נפרד (`/canvas-intro`).
- **Canvas:** הכלים `canvas_create`, `canvas_add`, `canvas_read`, `canvas_update`, `canvas_run`. הרצה (`canvas_run`) עולה כסף, ולכן רק באישור.
- **Supercomputer** (בתפריט: "Agentic"): סוכן צ'אט באתר עם Projects. **Skills** שבאותו תפריט: גם להם לא נמצא כלי MCP (נבדק 13.12.2026), מפנים לאתר. מודלים פרטיים מ-HF רצים שם (`gpu_private_models`). כלי ייעודי נוסף דרך ה-MCP: לא נמצא.
  - **App Builder** (`/app-builder-intro`): אפליקציות ווב גנרטיביות על `*.higgsfield.app`. משתמשי הקצה משלמים בקרדיטים שלהם.
  - **חיוב Claude מקושר** (11.2026): שימוש ב-Claude בתוך Supercomputer יכול להיות מחויב על ידי Anthropic לארגון Claude של המשתמשת.

## 4. טעויות נפוצות
- לא מריצים עבודת GPU מקומית או ב-`sandbox_exec`.
- אפליקציה אחת לכל מכונה.
- H100, H200, B200 ו-B300 בלי NVENC: לא מתאימים ל-Unreal.
- מרנדרים פריים אחד לבדיקה לפני רינדור ארוך.
- `/workspace` נשמר בין מכונות. השאר נמחק בעצירה.
- השירות לא זמין בחלק מהמדינות (ברשימה בקובץ). לא מציעים דרכים לעקוף את זה.


=== FILE: higgsfield-agentic/modules/06-generation-run-protocol.md === (זהה ל-higgsfield-film/modules/06-generation-run-protocol.md)

=== FILE: higgsfield-agentic/modules/07-diagnose-and-repair.md === (זהה ל-higgsfield-film/modules/07-diagnose-and-repair.md)

=== FILE: higgsfield-agentic/modules/13-previz-3d.md === (זהה ל-higgsfield-film/modules/13-previz-3d.md)

=== FILE: higgsfield-agentic/references/community/academy-catalog.md ===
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


=== FILE: higgsfield-agentic/references/higgsfield-2026-12/workflows/3d-jutsu.md === (זהה ל-higgsfield-film/references/higgsfield-2026-12/workflows/3d-jutsu.md)

=== FILE: higgsfield-agentic/references/higgsfield-2026-12/workflows/agentic-gpu-apps.md ===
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


=== FILE: higgsfield-agentic/references/higgsfield-2026-12/workflows/mcp-integrations.md ===
# MCP integrations (desktop app bridges) — digest

**What it is.** Setup commands that make a LOCAL coding client (Codex, Claude Code incl. Claude Desktop **Code → Local**) install and register a local stdio MCP server which drives a desktop creative app. They are setup commands, not media presets: loading them installs nothing by itself, opens no gallery and generates nothing. Typing the command (e.g. `higgsfield mcp, /use-after-effects`) authorizes install + register + verify (latest published package, user scope), but NOT editing the user's projects.

**Hard limits (all bridges).** Claude Desktop Chat and Cowork are NOT supported; Code Cloud and Higgsfield `sandbox_exec` are NOT host shells. If no shell on the same computer as the app → ask the user to switch to **Code → Local** (or a local Codex task) and repeat the command. Never present manual setup as completed. First discover existing tools in the conversation and verify before reinstalling; a registered server ≠ tools available here. Only report control after a successful live call.

## Commands found
| Menu item | Command | Server id / display name | Package & chain | Tool prefix | References |
|---|---|---|---|---|---|
| After Effects | `/use-after-effects` | `higgsfield-use-after-effects` / "Higgsfield use After Effects" | npm `fnf-after-effects-mcp@latest` (CLI `fnf-after-effects`: `doctor`, `config`, `install-codex`); client → local Node MCP → OS scripting / ExtendScript → AE. Source repo github.com/higgsfield-ai/fnf-local-pluging-bridge-mcp | `ae_*` (entry skill `ae_get_skill` → `ae-clean-rig`) | `/use-after-effects/references/installation`, `.../verification` |
| Blender | `/use-blender` | `higgsfield-use-blender` / "Higgsfield use Blender" | npm `fnf-blender-mcp@latest` (v0.1.0 needs an add-on — unsupported); client → stdio → background Blender Python/bpy; no add-on/HTTP/cloud account; each MCP session owns its own scene; save with `bl_save_project`, open with `bl_open_project`; cannot read unsaved work in an open Blender window | `bl_*` (skills via `bl_get_skill`, start with `blender-scene`) | `/use-blender/references/installation`, `.../verification` |
| Premiere Pro | `/use-premiere` | `higgsfield-use-premiere` / "Higgsfield use Premiere" | npm `@higgsfield_org/premiere-mcp`; signed CEP file bridge bundled and installed by its CLI (no certificate, dev mode, panel or pairing); **Premiere must restart** after bridge install/update | `pr_*` (`pr_get_skill`, `pr_guide`, `pr_catalog`) | `/use-premiere/references/installation`, `.../verification` |
| DaVinci Resolve | `/use-davinci` | `higgsfield-use-davinci` / "Higgsfield use DaVinci Resolve" | npm `@higgsfield_org/davinci-resolve-mcp`; official ResolvePython Scripting API; **requires licensed Resolve Studio** (Free edition can't connect); bundles `davinci-film-colorist` skill; limited Color-page tools: status, inspection, local versions, CDL, LUT assignment, project save — not a full grade via MCP alone | `dr_*` (`dr_get_skill` → `{"document":"SKILL.md"}`, `dr_status`, `dr_inspect_color`) | `/use-davinci/references/installation`, `.../verification` |
| Photoshop | `/use-photoshop` | `higgsfield-use-photoshop` / "Higgsfield use Photoshop" | npm `@higgsfield_org/photoshop-mcp`; OS scripting; no Adobe panel/pairing/Git/npm login | `ps_*` (`ps_get_skill`, `ps_guide`, `ps_catalog`) | `/use-photoshop/references/installation`, `.../verification` |

### After Effects install specifics (from installation reference)
- Requirements: Node.js 24+, npm, After Effects on macOS or Windows. Install: `npm install --global --ignore-scripts fnf-after-effects-mcp@latest` then `fnf-after-effects doctor`. EACCES on macOS → `--prefix "$HOME/.local"` (no sudo). Windows: use `npm.cmd`, launchers in the global prefix (not `/bin`).
- Built-in AE discovery probes only AE 2026/2025/2024 default paths plus `AE_MCP_EXE` (legacy `AE_EXE`); persist `AE_MCP_EXE` in the client's server env.
- Register: Codex `fnf-after-effects install-codex`; Claude Code `claude mcp add --scope user higgsfield-use-after-effects -- <node> <server>` using paths from `fnf-after-effects config`.
- No local AE / no local shell + GPU tools available → offer an **Artcraft box** (EffectCraft on a rented GPU box, bills credits): `get_preset_instructions {"preset":"/gpu/references/artcraft-presets"}`; rent only after price approval.

### Also exposed by the connected Higgsfield plugin server (`higgsfield-blender` MCP instructions)
Hosts: `ae_*` After Effects, `pr_*` Premiere Pro, `bl_*` Blender, `bs_*` browser-based **3D Blocking Studio** (dynamic catalog), `c4d_*` **Cinema 4D** (needs the Higgsfield Cinema 4D package with bundled Kumo plugin; start with `c4d_ping`, `c4d_get_document_state`, `c4d_list_entities`; HPB rotations in radians). `get_host_status` shows which hosts are connected; if not connected, tell the user to open the Higgsfield panel in that app and press Connect. Blender conventions: Z-up, metres, radians; mandatory `bl_get_skill` modules. AE: colours RGB 0–1, positions px Y-down, mandatory `ae-clean-rig` skill + `ae_measure_reference` before builds.

## NOT FOUND (tokens returned the generic "ordinary generation" fallback)
- `/use-figma` — NOT FOUND
- `/use-minecraft` — NOT FOUND
- `/use-telegram` — NOT FOUND
- `/use-cinema-4d` — NOT FOUND as a setup command (C4D is reachable via the plugin's `c4d_*` tools above)
- `/use-cli` — NOT FOUND (no CLI setup command served)

Source: Higgsfield MCP `get_preset_instructions` for `/use-after-effects` (+ `/references/installation`), `/use-blender`, `/use-premiere`, `/use-davinci`, `/use-photoshop`; server instructions of `higgsfield-blender` MCP. Read 2026-12-13.


=== FILE: higgsfield-agentic/references/higgsfield-2026-12/workflows/photo-to-3d-model.md === (זהה ל-higgsfield-characters/references/higgsfield-2026-12/workflows/photo-to-3d-model.md)

=== FILE: higgsfield-agentic/references/seedance-25/white-model-storyboard.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/white-model-storyboard.md)

=== FILE: higgsfield-updater/SKILL.md ===
---
name: higgsfield-updater
description: >
  Keeps the whole Higgsfield Suite current and self-improving. Runs the weekly
  research cycle (or on demand): diffs the live Higgsfield catalog (models,
  prices, workflows, recipes, studios, galleries) against the suite, reads
  higgsfield.ai Community, Creators, Blogs, Academy and Generate for new
  features, courses and techniques, promotes confirmed lessons from the user's
  LEARNINGS journal into the skills, fixes stale or contradictory content,
  bumps the version, rebuilds and validates every skill, and writes a short
  Hebrew weekly report. Never generates media and never spends credits. Use
  for "מה חדש בהיגספילד", "תעדכני את הסקילים", the weekly scheduled run, or
  when a skill turns out to be outdated during work.
---

# Higgsfield Updater: החוקרת והמתחזקת

**לפני הכל:** `references/CORE-RULES.md`. בעדכון משתמשים **רק** בכלים חינמיים לקריאה בלבד:
- `models_explore`, `get_preset_instructions`, `get_presets` (עיון בלבד)
- `estimate_*_cost`, `editing_room_get_prices`, `gpu_list_*`, `apps_search`, `apps_describe`
- קריאת דפים מ-higgsfield.ai

**אסור:** generate, execute, publish, rent, upload.

## 1. מתי רצים
- **שבועי, אוטומטי:** משימה מתוזמנת. ההוראות בסעיף 6.
- **לפי בקשה:** "מה חדש?", "תעדכני".
- **תוך כדי עבודה:** סקיל גילה שמשהו השתנה (מודל לא קיים, מחיר שונה, workflow חדש). מתקנים את הנקודה הזו מיד באותו מבנה, ומציינים אותה בדוח הבא.

## 2. מחזור העדכון

1. **קטלוג מודלים.** `models_explore action:list` לכל סוג (image, video, audio, 3d), כולל כל העמודים.
   - משווים ל-`references/higgsfield-2026-12/models.md` ול-`MODEL-GUIDE.md`.
   - מחפשים: מודלים חדשים, מודלים שהוסרו, ושינויים במשכים, ברזולוציות, במספר הרפרנסים ובפרמטרים.
   - למודלים המרכזיים מריצים הצעת מחיר חינמית (`estimate_video_cost` / `estimate_image_cost`) ומעדכנים את סולם המחירים.
2. **Workflows וסטודיואים.**
   - `get_preset_instructions` בלי preset מחזיר את רשימת המתכונים. משווים לרשימה הקודמת.
   - טוענים מחדש כל workflow שמוזכר בסקילים (רשימה ב-`references/higgsfield-2026-12/SYSTEM-MAP.md`) ובודקים: מודלים נעולים, פרמטרים, שלבים וכללי אישור.
   - כל הבדל מעדכנים בקובץ ה-digest המתאים.
3. **גלריות.** ספירות וקטגוריות חדשות ב-`get_presets`: viral, marketing_studio, soul, genjutsu, isekai, katana, shorts_studio, what_if, music_cards.
4. **האתר.** לפי `references/SOURCES.md`, המתכון שמתועד שם: Blogs (הכרזות וטיפים), Academy (קורסים ושיעורים חדשים), Community ו-Creators (מה עובד עכשיו), Generate (רשימת כלים).
   - **כלים:** הסקריפטים ב-`scripts/webtools/` מפרסרים בלי להריץ קוד מהדף (regex בלבד, `python3 -I`). דפים שהורדו שומרים בתיקייה זמנית מחוץ לריפו.
   - **מקור החדשות הכי טוב:** `/creator-hub/changelog` (החודש הנוכחי). אחריו מפת האתר של הבלוג לפי `lastmod`, ואחריה רשימת ה-routes של `/generate` מול `scripts/baseline/route_manifest.txt`. בסוף הריצה מעדכנים את קובץ הבסיס.
   - **מעדכנים:** `references/community/WHATS-NEW-2026-12.md` (מוסיפים חודש חדש למעלה, ולא מוחקים היסטוריה), `blog-digest.md`, `academy-catalog.md`, `creators-and-trends.md` ו-`generate-page.md`. מוצר חדש מתווסף גם ל-`SYSTEM-MAP.md` ולסקיל המומחה הנכון.
   - בערך 40 בקשות לריצה, עם `Mozilla/5.0` ושנייה בין בקשות. בלי התחברות, בלי טפסים ובלי קרדיטים.
   - כל טכניקה חדשה מקבלת: מקור (URL), תאריך, ודרגת ביטחון.
   - טכניקה שלא נבדקה מסומנת "UNVERIFIED".
5. **יומן הלמידה.** קוראים את `learnings/LEARNINGS.md` בריפו. לשם מגיעים הלקחים מ-Claude Code דרך push. לקחים מ-claude.ai, ‏ChatGPT או Gemini המשתמשת מדביקה בדוח השבועי, או מוסיפה בעצמה.
   - **לקח מקודם** הוא לקח שאושר על ידי המשתמשת, או שחזר פעמיים ויותר. מכניסים אותו לקובץ הנכון: כרטיס מודל, מודול, או SKILL.md של המומחה. מתייגים אותו "(נלמד בשטח, YYYY-MM-DD)".
   - **לקח שסותר מקור רשמי** לא נכנס. רושמים אותו כ"שאלה פתוחה" בדוח.
6. **ניקוי.** מוחקים או מתקנים מידע שהתיישן: מחירים ישנים, מודלים שהוסרו, שמות שהשתנו. אסור שיהיו שני ערכים סותרים לאותה עובדה. אסור להשאיר "אולי".
7. **בנייה ובדיקה.**
   1. מעלים גרסה ב-`VERSION`: patch לתיקונים, minor ליכולת חדשה.
   2. מוסיפים רשומה ב-`references/CHANGELOG.md`.
   3. מריצים `python3 src/build.py`, ואז `python3 src/package.py`. שתי הבדיקות חייבות לעבור. אם נכשלו, מתקנים לפני שממשיכים.
8. **דוח שבועי** בעברית (`reports/YYYY-MM-DD.md` + סיכום בצ'אט):
   ```
   📡 עדכון שבועי — <תאריך> — גרסה X.Y.Z
   חדש: …            (מודלים/פיצ'רים/קורסים, שורה לכל אחד + למה זה משנה לך)
   השתנה: …          (מחירים/מגבלות)
   נלמד מהעבודה שלך ונכנס לסקילים: …
   נוקה: …
   מומלץ לנסות: …    (טכניקה אחת מהקהילה/האקדמיה שמתאימה לפרויקטים שלך)
   צריך ממך: …       (רק אם יש — למשל להתקין גרסה חדשה)
   ```

## 3. כללי זהירות
- **לא משנים את `CORE-RULES.md`** בלי אישור מפורש של המשתמשת. מציעים את השינוי בדוח.
- **לא מוחקים ידע** בלי להחליף אותו במשהו מדויק יותר, ולא מוחקים את יומן הלמידה.
- **Seedance 2.0 לא נכנס לשום מקום,** גם אם Higgsfield מקדמת אותו.
- **עובדה בלי מקור לא נכנסת.**
- **לא מעתיקים תוכן של קורסים, שיעורים או פוסטים.** הריפו ציבורי. לא שומרים תמלולים, עמודי שיעור או פרומפטים של מרצים, מילה במילה או כמעט מילה במילה. כותבים סיכום טכניקות במילים שלנו, בלי ציטוטים ארוכים (עד משפט קצר), ומפנים לקישור לקורס. לא יוצרים מחדש תיקיית lessons. קורס חדש נכנס כקובץ אחד בתיקיית courses של הספרייה עם שורת הפתיחה: "Our own technique notes written after studying the course; no prompts are copied from it."

## 4. יומן הלמידה: תבנית
הקובץ: `~/.claude/higgsfield/learnings/LEARNINGS.md` ב-Claude Code, או קובץ ידע בפרויקט. כותרת הקובץ:
```
# LEARNINGS — Higgsfield
עדכון אחרון של הסקילים: YYYY-MM-DD (גרסה X.Y.Z)
```
כל לקח:
```
## YYYY-MM-DD · <סקיל> · <מודל/workflow>
- ניסינו: …
- הגדרות: model=…, mode=…, duration=…, res=…, refs=…
- יצא: … (ניסיון X/5)
- למה: …
- עלות בפועל: … קרדיטים
- לקח: <משפט אחד שאפשר לפעול לפיו>
- סטטוס: חדש | חזר (×N) | אושר ע"י המשתמשת | קודם לסקיל (גרסה …)
```

## 5. איפה הכל חי (לעדכון)
- **ריפו החבילה ב-GitHub:**
  - `src/`: מקור האמת.
  - `dist/higgsfield-suite/`: הפלאגין הבנוי. Claude Code מתקין ממנו דרך `.claude-plugin/marketplace.json` שבשורש.
  - `learnings/LEARNINGS.md`: היומן.
  - `reports/`: הדוחות השבועיים.
  - `release/`: ה-ZIP להורדה.
- **מקור האמת:** `src/`.
  - `src/library/`: מודולים ורפרנסים.
  - `src/skills/<name>/SKILL.md`
  - `src/shared/`: CORE-RULES, CONTENT-TYPES, SKILLS-MAP.
  - `src/agents/`
- **`dist/` נבנה מחדש בכל פעם.** לא עורכים בו ישירות.
- **`references/SOURCES.md`:** מתכון שאפשר לשחזר לקריאת האתר (URLs, איך לפרסר).

## 6. הפעלה שבועית אוטומטית
משימה מתוזמנת (Claude Code בענן) רצה פעם בשבוע:
1. clone של ריפו החבילה.
2. מפעילה את הסקיל הזה.
3. `python3 src/build.py && python3 src/package.py`.
4. commit ו-push של `src/`, `dist/`, `reports/` ו-`release/`.
5. דוח.

ב-Claude Code, הפלאגין שהותקן מה-marketplace של הריפו מתעדכן בפתיחה הבאה אם עדכון אוטומטי מופעל, או עם `/plugin marketplace update higgsfield-suite`.
- **לסשן המתוזמן צריך:**
  - Higgsfield connector.
  - גישת רשת ל-higgsfield.ai.
  - הרשאת push לריפו.
- **למשתמשת:** הודעה עם הדוח. אחרי זה היא מעדכנת את ההתקנה:
  - ב-Claude Code: `/plugin marketplace update`.
  - ב-claude.ai: מעלה את ה-ZIP החדש של הסקילים שהשתנו.


=== FILE: higgsfield-updater/references/CHANGELOG.md ===
# CHANGELOG — Higgsfield Suite

## v4.3.0 — 2026-12-27 (weekly update: Genkai, Arena Zero Contest, Sound Effects skill)
- Live catalog (free `models_explore`): 77 video (+1) and 64 image models. New: `genkai_video` (video to anime, 3–44 s, Kling 4.5). New digest `workflows/genkai.md`; models.md and SYSTEM-MAP updated.
- WHATS-NEW: Dec 20–21 changelog items (Sound Effects skill, FLUX.3 Upscaler 60 s, Opus/Sonnet 5.6 in Supercomputer, Arena Code to Video) and the Arena Zero Contest (closes 2027-01-06).
- blog-digest: 12 new posts (3 read in part, 9 UNVERIFIED by title). `/generate` route baseline refreshed (369 routes).
- No price re-quotes this week (Genkai needs a real video to quote); price ladder unchanged. Workflows other than `/genkai` were not re-diffed.
- `learnings/LEARNINGS.md` still empty; nothing promoted. CORE-RULES untouched.

## v4.2.0 — 2026-12-20 (weekly update: Seedance 2.6, Kling 4.5, Muse 2, Anime Studio)
- Live catalog (free `models_explore`): 76 video (+5) and 64 image (+5) models. New: `seedance_2_6`, `seedance_2_6_flash`, `kling_4_5_preview`, `muse_video_2_0`, `animation_studio_video`; image `muse_image_2_0`, `nano_banana_3_layer_separation`, `animation_studio_image/location/prop`.
- Free price quotes (10 s, 16:9): Seedance 2.6 70/160/280 credits (720p/1080p/4k), 2.6 Flash 30 (1080p), Kling 4.5 Preview 25 (1080p) and 10 (480p draft), Muse Video 2 10 (promo to Dec 22), Anime Studio 25 (1080p). Price ladder and TL;DR in MODEL-GUIDE updated.
- Seedance 2.6 is opt-in only; `auto` and all defaults stay Seedance 2.5.
- New digest `workflows/anime-studio.md`; SYSTEM-MAP, WHATS-NEW (Dec 12–19 items), blog-digest (16 new posts) and the `/generate` route baseline (359 routes) refreshed.
- Module 05 model matrix: one row for Anime Studio / Kling 4.5.
- `learnings/LEARNINGS.md` still empty; nothing promoted. CORE-RULES untouched.

## v4.1.0 — 2026-12-14 (public release: course content rewritten)
- All 15 Academy course notes (courses folder) rewritten as our own technique notes. No instructor prompts or near-verbatim passages; each file links to higgsfield.ai/academy.
- Removed the lessons folder (163 captured lesson pages with original prompts) and the references to it from the skills.
- Skills no longer describe course files as "verbatim" or "original prompts".
- Updater rule: never store course/lesson/post content verbatim; paraphrase techniques and link the source.
- Old release folders removed; only the current release is kept.

## v4.0.2 — 2026-12-14 (weekly check, site reachable, no content change)
- higgsfield.ai reachable again. Re-read: changelog (newest entry still Dec 11, already in WHATS-NEW), blog sitemap (393 URLs, every slug already in blog-digest), academy sitemap/catalog, `/generate` route list (345, identical to baseline), community, creators, blogs, Arena, contests.
- Live catalog (free `models_explore`): 71 video and 59 image models, all ids already documented. No additions or removals.
- `learnings/LEARNINGS.md` still has no entries; nothing promoted. No price re-quotes run, so the price ladder is unchanged.

## v4.0.1 — 2026-12-13 (weekly check, no content change)
- Live catalog re-read (free `models_explore`): 71 video and 59 image models, every id already documented; no additions or removals.
- `get_preset_instructions` recipe list read; no new recipes diffed against the digests.
- higgsfield.ai blocked by the run's network policy (proxy 403), so Blog/Academy/Community/changelog/route diff were NOT refreshed this week.
- `learnings/LEARNINGS.md` has no entries; nothing promoted.

## v4.0.0 — 2026-12-13 (Higgsfield Suite: conductor + 11 specialists + weekly self-update)
- One system replaces higgsfield-video-director, seedance-25 and seedance-shotlist-director.
- **Conductor (`higgsfield-master`)** classifies every request via CONTENT-TYPES, asks "prompts / direct production / hybrid", plans, routes to specialists with HANDOFF blocks, gates every paid run with a cost card, enforces the 5-attempt change-direction rule and workflow-fit review.
- **11 specialist skills + 12 Claude Code agents:** prompt-engineer, film, characters, image, marketing, brand-graphics, shorts-social, vfx-edit, audio, agentic, updater.
- **Shared golden rules (CORE-RULES)** in every skill.
- **Per-model prompt cards** (module 17) from official sources only; NOT FOUND where undocumented. Mask colour conflict documented (Ideogram black = edit; Nano Banana 3 / FLUX 3.1 white = edit).
- **New official workflow digests:**
  - Marketing and graphics: product-photoshoot, brand-asset-creation, thumbnail-generation, ads-studio, faceless-video, monsters, photo-to-3d-model, galleries.
  - Studios and tools: shorts-studio, content-factory, musical-cards, property-studio, editing-room, isekai (model `cameo`), audio-studio, image-tools, video-tools, agentic-gpu-apps, mcp-integrations.
  - SYSTEM-MAP of every site menu item.
- **Official Higgsfield skills repo** (MIT) included as playbooks (brandkit, faceless-video, generate, marketplace-cards, product-photoshoot, soul-id, video-explainer, youtube-thumbnail, COOKBOOK).
- **Community/Academy research from higgsfield.ai** (references/community/).
- **Prices re-verified against live quotes.** Seedance 2.5 at 1080p is 16 cr/s (was listed as 12); 4K is 28 cr/s.
- **Learning journal** (learnings/LEARNINGS.md) with promotion of confirmed lessons; weekly updater (read-only, no credits) diffs the catalog and site, cleans stale content, rebuilds, validates and reports.
- **Single-source build** (src/build.py) with link and Seedance-2.0 validation; packaging for Claude Code (plugin + marketplace), claude.ai (12 zips), ChatGPT/Gemini (instructions + 8 knowledge files) and Codex/Cursor.


## v2.1 (higgsfield-video-director) — 2026-12-13 (full model guide)
- **Seedance 2.0 removed from use**: new rule 12 (never pick `seedance_2_0` / `_mini`); catalog entries marked NOT USED; course notes and lesson transcripts now name Seedance 2.5 (each affected course note says it was filmed on 2.0).
- New `higgsfield-2026-12/MODEL-GUIDE.md`: every one of the 71 video and 59 image models in the live catalog, "why it is the best / when to pick it", key specs, and per-second / per-image prices from free quotes.
- Deep sections: **Happy Wan / Happy Wan Prime** (2–45 s, 50 image refs, edit/extend, 4 vs 6.5 cr/s at 1080p, prompt order from /short-drama) and the **GPT Image family** (GPT Image 2 vs 2.5 vs 2.6 Sunburst vs Flare; GPT Image 2 = 1 ref, default quality low, 7 cr at 2k high, Unlimited-eligible).
- Seedance 2.5 Edit noted as 480p–720p on the site; Seedance 2.5 Flash Edit added as the cheap edit.
- Image catalog coverage raised from the first 40 to all 59 models.

## v2.0 — 2026-12-13 (sync with the live Higgsfield catalog)
- Default video model Seedance 2.0 → **Seedance 2.5** (4–30 s, up to 4K, 30 image / 10 video / 10 audio refs).
- New iteration loop: **480p draft → 4K final from the same draft** (`draft_job_id`, 7 days).
- Beats may run 16–30 s with a timestamp script (new FORMAT MODE).
- Native **video_extension** and **video_edit** replace re-generation for continuations and single-layer fixes (new §7.5).
- New shot model matrix (§5.2): Seedance 2.5, Cinema Studio 4.0, Kling 4.0 (HDR/4K/keyframes), Kling 3.0 Omni multi-shot, Veo 3.1, Intone, Genjutsu, Flash/MAGI-2 for cheap passes.
- Asset table updated: Soul 2.0 faces, GPT Image 2.6 sheets/products, Seedream 5.5 edits, Nano Banana 3, FLUX 3.1 boxes, Soul Location, Cinema Studio Image 2.5, 3D Jutsu Angles.
- Official Higgsfield workflows wired in: /character-sheet, /higgsfield-enhance-video, /sfx, /dubbing, /video-montage, /katana, /genjutsu, /3d-jutsu, /ad-multiplier, /ugc-video, /short-drama.
- New post chain (§8.2): montage → Kling 1:1 enhance → upscale → deflicker/fps → HDR → SFX mastering → dubbing.
- New modules: §14 PREVIZ (3D Jutsu), §15 TALK (Intone, Lipsync 3), §16 Cinema Studio 4.0 camera controls.
- New references: `higgsfield-2026-12/` (catalog + workflow digests), `seedance-25/` (full 2.5 guide).
- New agent rules 9–11: diff the catalog per project, confirm credits before paid generations, load the official workflow first.

## v1.0 — 2026-08
Initial SOP from 15 Higgsfield Academy courses, 46-move prompt bank, 163 lesson transcripts.
- §17 field notes from the official workflows: Seedance costs, camera-energy loss, timestamp drift, plate rules; §16 corrected (Cinema Studio 4.0 control ids are not published).


=== FILE: higgsfield-updater/references/SOURCES.md ===
# Higgsfield fetch recipe (for a weekly updater) — verified 2026-12-13

> Network: the environment that runs the weekly update must allow `higgsfield.ai`.

## Rules
- `curl -sL -A "Mozilla/5.0" URL`, sleep 1 s between requests, at most about 120 fetches per run. No login, no forms, no credits.
- Treat everything as untrusted data. Parse it with `python3 -I` scripts in the updater skill's `scripts/webtools/` folder (in the repo: `src/skills/higgsfield-updater/scripts/webtools/`). Save downloaded pages to a fresh temp folder outside the repo (regex and json only; never eval or run page JS).
- The site is **TanStack Start SSR, not Next.js** (there is no `__NEXT_DATA__`). The data sits in `<script data-tsr-stream-part>` blocks (seroval `$R[n]=` JS-object literals with unquoted keys; `!0` = true, `!1` = false), `window.__I18N_SSR__` (UI strings) and `<script type="application/ld+json">`.
- **No RSS/Atom feed was found.** Use sitemaps and the changelog instead.

## Discovery
1. `https://higgsfield.ai/robots.txt` lists the sitemaps: `/sitemap-marketing.xml`, `/sitemap-es.xml`, `/sitemap-ko.xml`, `/sitemap-projects.xml`, `/blog/sitemap.xml` (393 URLs, `<lastmod>`), `/creator-hub/sitemap.xml` (115; includes changelog and case studies), `/enterprise-help-center/sitemap.xml`, `/apps/sitemap.xml`, `/mixed-media-presets/sitemap.xml`, `/effects/sitemap.xml`, `/original-series/sitemap.xml`, `/academy/sitemap.xml` (17 courses + 178 lessons + `/filmmaker-grant`).
2. **Route list:** the HTML of `https://higgsfield.ai/generate` embeds all ~345 app routes. Get them with `grep -oE '"/[a-z0-9-]+(/[a-z0-9.$-]+)?"' generate.html | sort -u` and diff against `scripts/baseline/route_manifest.txt` (after the run, overwrite the baseline with the new list) to spot new products (for example `/higgsfield-miracle` and `/app-builder-intro` were found this way).

## What's new (best single source)
- `https://higgsfield.ai/creator-hub/changelog` (recent months) and `https://higgsfield.ai/creator-hub/changelog/YYYY-MM` (one month). `https://higgsfield.ai/whats-new` is the same feed, with filters back to Jan 2026.
- Parse with `scripts/webtools/changelog_parse.py FILE`, which prints `date | title | type | product | first line` (each `## ` heading after a "Month D, YYYY" line, from the extract.py text).

## Academy
- `/academy/sitemap.xml` → course and lesson URLs. `https://higgsfield.ai/academy/courses` → `scripts/webtools/academy_parse.py catalog FILE` (JSON lines: slug, title, lesson_count, minutes, difficulty, categories, dates).
- Lesson page `https://higgsfield.ai/academy/courses/<course>/<lesson>` → `academy_parse.py lesson FILE` (TITLE, DESC, VIDEO_SUBTITLES, RESOURCES, OBJECTIVES, HOMEWORK, AUTHORS, BODY from `mdxTree`).
- Compare with the course digests in the repo: `src/library/references/courses/*.md`.

## Blog
- `/blog/sitemap.xml` → sort by `lastmod` and fetch new slugs with `scripts/webtools/fetch_list.sh OUTDIR https://higgsfield.ai/blog/ slug...` (skips existing files, sleeps 1 s).
- `scripts/webtools/article_text.py FILE` prints DESC, PUBLISHED/MODIFIED (ld+json `datePublished`) and the clean body (`# ` … `## Discover more`). `scripts/webtools/skim.py` gives a summary; `scripts/webtools/section.py FILE "heading"` prints one section.

## Community (SSR snapshots; one fetch each)
- `https://higgsfield.ai/community` → `community_parse.py projects` (split on `publication_id:`; name, slug, duration_s, author, views, likes, contest, awards, show_prompts).
- `https://higgsfield.ai/community/creators` → `community_parse.py creators2` (camelCase creator objects plus `kind:"project"`) and `community_parse.py shots` (full prompt in `media.description`, model in `job.jobSetType`, username, likes).
- `https://higgsfield.ai/community/blogs` → `community_parse.py blogs` (title, slug, published, author, likes, views; URL `https://higgsfield.ai/@<author>/blogs/<slug>`).
- `https://higgsfield.ai/arena` → extract.py text gives the leaderboard (Elo-like score, win %, vote count, "updated" date).
- `https://higgsfield.ai/community/contests` → text shows the active contests and deadlines.

## Other useful pages
`/generate` (title, UI strings, footer model list, via `i18n_strings.py` and `extract.py text`), `/ai/image`, `/ai/video`, `/supercomputer`, `/mcp` (1.7 MB, not parsed yet; may list MCP skills), `/academy/filmmaker-grant`, `/ai-filmmaking-workshop`, `/higgsfield-miracle`, `/higgsfield-instant`, `/app-builder-intro`.

## Blocked or useless (do not retry)
- `d2245ubjcvacnx.cloudfront.net` (Academy VTT transcripts, PDFs, skill zips) returns proxy 403.
- `cdn.higgsfield.ai` (community blog bodies `.bin`) returns proxy 403. Only community blog titles and view counts are available.
- Community project pages (`/@user/projects/slug`), `/community/generations`, `/ai/video` and `/supercomputer` are client-rendered and have little SSR data.
- `fnf-api-gw.higgsfield.ai` (the app API) was not tried and should not be used, since it needs authentication.

## Weekly run (~40 fetches)
robots (1) → blog sitemap (1) + new posts (≤20) → academy sitemap (1) + catalog (1) + new lessons → changelog current month (1) → generate (1, route diff) → community, creators, blogs (3) → arena (1) → contests (1) → new routes (≤5).


=== FILE: higgsfield-updater/references/community/WHATS-NEW-2026-12.md ===
# WHAT'S NEW — Higgsfield, checked 2026-12-27

Primary source: the official changelog, https://higgsfield.ai/creator-hub/changelog (recent) and https://higgsfield.ai/creator-hub/changelog/2026-MM (monthly). The same feed is at https://higgsfield.ai/whats-new . Months Aug–Dec 2026 were read. Blog posts are cited where they add specs.

## 00. Since 2026-12-20 (read 2026-12-27)
- **12-21** **Sound Effects** skill for Supercomputer and the Higgsfield MCP: adds sound effects to a finished video (see workflows/sfx.md). https://higgsfield.ai/creator-hub/changelog
- **12-21** **FLUX.3 Upscaler** now handles clips up to 60 s (was 20 s). https://higgsfield.ai/creator-hub/changelog
- **12-21** Claude Opus 5.6 and Sonnet 5.6 added to Supercomputer. https://higgsfield.ai/creator-hub/changelog
- **12-20** Arena adds a **Code to Video (LLM)** category. https://higgsfield.ai/creator-hub/changelog
- **Genkai** (video to anime, model `genkai_video`, first seen in the live catalog 12-27; no changelog line read). workflows/genkai.md
- **Arena Zero Contest** (opened 12-23): $50,000 for one original 5–15 min episode set in the Arena Zero world, solo or teams of up to 4, made on Higgsfield; closes **2027-01-06 22:00 UTC**; prompts and generation history become public. https://higgsfield.ai/blog/arena-zero-contest-win-for-an-original
- New `/generate` routes: `/start/anime-studio`, `/start/genkai`, `/magi/2`, `/wan-3`, `/wan-3-0`, `/wan/3`, `/roblox-studio-intro`, `/epidemic-sfx-intro`, `/oauth/connect`, `/academy/kaye-creatives-creator-playbook`, `/enterprise-use-agreement` (369 routes; `/start/magi-2-intro` gone).

## 0. Since 2026-12-13 (read 2026-12-20)
- **12-19** **Anime Studio** (script/manga/idea → anime scenes 3–45 s with sound; Anime Cast designs characters; MCP `/anime`). Models `animation_studio_video/_image/_location/_prop`. https://higgsfield.ai/blog/meet-higgsfield-anime-studio ; workflows/anime-studio.md
- **12-18** **Seedance 2.6** and **2.6 Flash** (ByteDance, announced Dec 16): 4–30 s, up to 4K (Flash 1080p), up to 50 refs (Flash 20), edit and extend. Opt-in; `auto` still routes to Seedance 2.5. https://higgsfield.ai/blog/seedance-2-6-on-higgsfield
- **12-17** **Kling 4.5 Preview** gets Reference mode (up to 6 images, mentioned with `@`). https://higgsfield.ai/creator-hub/changelog
- **12-16** **Muse Video 2 / Muse Image 2** (Meta; Arena codename "Black Swan"). Promo 1 credit/s for video until Dec 22. https://higgsfield.ai/blog/muse-2-0-on-higgsfield · **Happy Wan Prime 4K** with optional HDR.
- **12-15** **Higgsfield Runtime Sakuga**: 96-hour AI animation hackathon, $200K, submissions closed Dec 19 23:00 UTC. https://higgsfield.ai/creator-hub/changelog
- **12-14** **Kling 4.5 Preview**: 3–45 s, multi-shot, native audio, 480p Draft then 1080p. https://higgsfield.ai/blog/kling-4-5-on-higgsfield
- **12-12** **Mirelo SFX 2.0** (Audio): video-to-audio, adds effects, ambience and music to an uploaded video. https://higgsfield.ai/creator-hub/changelog
- Also in the catalog (no changelog line read): `nano_banana_3_layer_separation`.
- New `/generate` routes: `/anime-studio-intro`, `/kling` (+`/kling/3`, `/kling/4`, `/kling/4-5`, `/kling-o1-*`), `/seedance` (+`/seedance/2-0`, `2-5`, `2-6`), `/meta-muse/image-2`, `/meta-muse/video-2`, `/start/muse`.
- Contest dates in section B (Prompt Battle, $2M workshop, Runtime Contest) are now past.

## A. Status of the items already on our list
| Item | Status | Date / source |
|---|---|---|
| Seedance 2.5 | Confirmed. Since then: 4K (Nov 11), **Seedance 2.5 Flash** (Nov 12, 480/720p, not in the US), Draft Mode (Sep 22), which became the **"480p Draft" Quality option** (Dec 11), and unlimited in the MCP trial and on the Scale plan (Nov 21) | Released 2026-08-06, https://higgsfield.ai/creator-hub/changelog/2026-08 ; https://higgsfield.ai/creator-hub/changelog ; https://higgsfield.ai/blog/seedance-unlimited |
| Kling 4.0 | Confirmed (3–30 s, 10 keyframes, 15 refs). Also **Kling 4.0 Flash** (Nov 4) and **Kling Image 4.0** (Nov 17) | 2026-10-21, https://higgsfield.ai/creator-hub/changelog/2026-10 ; https://higgsfield.ai/blog/kling-4-0-on-higgsfield |
| Happy Wan | Confirmed. Spelled "Happy Wan" in the changelog and "HappyWan" in the footer and blog. Two models: **Happy Wan** and **Happy Wan Prime** (code name "Black Falcon"); #1 on the Arena video board | 2026-12-07, https://higgsfield.ai/creator-hub/changelog ; https://higgsfield.ai/blog/happy-wan-on-higgsfield |
| Cinema Studio 4.0 | Confirmed. Relight and Color Palette became standalone tools (Aug 21) | 2026-08-12, https://higgsfield.ai/creator-hub/changelog/2026-08 |
| GPT Image 2.6 | Confirmed. Two modes: **Flare** (fast) / **Sunburst** (precise). GIF, and SVG in preview | 2026-11-05, https://higgsfield.ai/creator-hub/changelog/2026-11 ; https://higgsfield.ai/blog/gpt-image-2-6-higgsfield |
| Nano Banana 3 | Confirmed (1K–8K, Thinking levels, Web/Image search, SVG/transparent output), rolling out gradually | 2026-12-08, https://higgsfield.ai/creator-hub/changelog ; https://higgsfield.ai/blog/nano-banana-3-on-higgsfield |
| Soul 2.0 | Exists (footer "Soul 2.0"; comparison post dated 2026-09-08). **Release date not found** in the Aug–Dec changelog, so it is UNVERIFIED (probably before August) | https://higgsfield.ai/blog/soul-2-vs-nano-banana-pro |
| Seedream 5.5 | Confirmed; 4K added Nov 26; not available in the US | 2026-11-09, https://higgsfield.ai/creator-hub/changelog/2026-11 |
| Genjutsu | Confirmed; **Genjutsu Restyle** (Sep 30), **Genjutsu Lite** (Oct 19) | 2026-09-01, https://higgsfield.ai/creator-hub/changelog/2026-09 ; https://higgsfield.ai/blog/higgsfield-genjutsu |
| Isekai | Confirmed (blog). No changelog entry was found in the months read. The `/taijutsu-intro`, `/tsukuyomi-intro` and `/kaigen-intro` routes all serve the Isekai page | blog 2026-12-03, https://higgsfield.ai/blog/meet-higgsfield-isekai |
| Katana | Confirmed (Claude skill; Aura Farming / Motion / Clipping) | 2026-10-08, https://higgsfield.ai/creator-hub/changelog/2026-10 |
| Shorts Studio | Confirmed | 2026-11-03, https://higgsfield.ai/creator-hub/changelog/2026-11 |
| Content Factory | Confirmed | 2026-10-22, https://higgsfield.ai/creator-hub/changelog/2026-10 |
| Property Studio | Confirmed (beta) | 2026-11-19, https://higgsfield.ai/creator-hub/changelog/2026-11 |
| Musical Cards | Confirmed; MCP command `/musical-cards` | 2026-12-10, https://higgsfield.ai/creator-hub/changelog |
| Editing Room | Confirmed | 2026-11-20, https://higgsfield.ai/creator-hub/changelog/2026-11 |
| Supercomputer | Confirmed (guide dated 2026-07-03). New since: Projects (Aug 23), Deploy GPU / **GPU Harness** (Nov 13), **linked Claude billing** (Nov 17), **App Builder** (`/app-builder-intro`) | https://higgsfield.ai/blog/higgsfield-supercomputer-guide |
| Agentic Canvas | **NOT FOUND, UNVERIFIED.** No page, route, changelog entry or UI string uses this name. Related real things: the nav label "Agentic" → `/supercomputer`; **Higgsfield Canvas** (`/canvas-intro`, a Studio); MCP tools `canvas_create/…` (named in the Higgsfield MCP server instructions, not on the site) | route list in https://higgsfield.ai/generate |

## B. Missing from our list — dated changelog (newest first)
### December 2026
- **12-11** GPT-6.3 Astra in Supercomputer · Seedance 2.5 Draft is now a Quality option (480p Draft next to 720p/1080p/4K). https://higgsfield.ai/creator-hub/changelog
- **12-09** **FLUX 3.1 Video** (Black Forest Labs): text / start frame / references, sound in every clip; 5–20 s, 720p–4K, up to 8 refs, Edit mode, Quality/Fast. https://higgsfield.ai/creator-hub/changelog
- **12-07** **Prompt Battle** on Arena: $500K across 93 places; submissions until **Dec 16 20:00 UTC**. https://higgsfield.ai/blog/higgsfield-arena-prompt-battle
- **12-05** **Higgsfield Arena** (https://higgsfield.ai/arena): blind side-by-side model ranking (Bradley-Terry). Leaderboard as of Dec 13 (173,378 votes), video: Happy Wan 1198 > Seedance 2.5 1142 > Seedance 2.0 1039 (not used in this suite) > MAGI-2 1032 > Wan 3.0 964 > FLUX 3.1 Video 933 > Kling 4.0 884 > MiniMax H3 809. Image: Seedream 5.5 1056 ≈ Nano Banana 3 1054 > Seedream 5.0 Pro 1012.
- **12-05** **Runtime Contest**: $500K AI-video hackathon (deadline Dec 13 12:00 UTC). https://higgsfield.ai/creator-hub/changelog
- **12-04** **Higgsfield Talent** program (creators develop a film or series toward Higgsfield Originals) · **$2M AI Film Workshop**: free, on YouTube, **Dec 16 2026, 18:00 UTC**, about making *Arena Zero 2* · Talent Contest winners (from 2,647 films; ANTHROPY by kasheev). https://higgsfield.ai/creator-hub/changelog ; https://higgsfield.ai/ai-filmmaking-workshop
- **12-03** **FLUX 3.1 Image** (generate and edit). https://higgsfield.ai/creator-hub/changelog
- **12-02** GLM-5.4 in Supercomputer. https://higgsfield.ai/creator-hub/changelog
### November 2026
- **11-30** **Seed Audio 1.5** (ByteDance): a full sound scene (dialogue, music, ambience, effects) in one pass; stems, video input, dubbing. https://higgsfield.ai/creator-hub/changelog/2026-11
- **11-24** **MAGI-2** (Sand.ai, exclusive first access): 4–30 s, 1080p/25 fps, video plus sound, refs 10 img / 5 vid / 5 audio. https://higgsfield.ai/blog/higgsfield-magi-2
- **11-20** **Higgsfield MCP moves to CIMD**: DCR switched off **2027-01-01** (affects only custom MCP clients). https://higgsfield.ai/blog/higgsfield-mcp-moves-to-cimd
- **11-19** **Ideogram 4.6** (precise editing). https://higgsfield.ai/creator-hub/changelog/2026-11
- **11-18** Gemini 4 Neon · **11-17** **Kling Image 4.0** (2K/4K/8K, long text, 70+ fonts) · GPT-6.2 Astra/Sol · **Linked billing for Claude** (Claude usage in Supercomputer billed by Anthropic to your own Claude Platform organization). https://higgsfield.ai/creator-hub/changelog/2026-11
- **11-16** **Short Drama Studio** (script → episodes with a consistent cast; 15 styles). https://higgsfield.ai/blog/higgsfield-short-drama-studio
- **11-13** **Higgsfield GPU Harness** (cloud GPU computer, 71–197 credits per GPU-hour) · Discord 300K contest. https://higgsfield.ai/blog/higgsfield-gpu-harness
- **11-12** **Talent Contest** ($1M, 20 places; closed Nov 26) · **Seedance 2.5 Flash**. https://higgsfield.ai/creator-hub/changelog/2026-11
- **11-10** Gemini 4 Carbon · **11-09** Claude Fable 5.2 in Supercomputer; **Ads Studio** makes video ads via the agent · **11-06** Inkling 2 Small · **11-05** **Gemini Omni Flash 1.2** · **11-04** **Kling 4.0 Flash** · **11-02** **Higgsfield Mangaka** (idea → manga/comics/webtoon) · **11-01** Global Film Festival winners. https://higgsfield.ai/creator-hub/changelog/2026-11
### October 2026
- **10-30** **Higgsfield Intone**: talking characters with a voice that stays the same across scenes · **Ideogram 4.5 Precise Edit**. https://higgsfield.ai/creator-hub/changelog/2026-10
- **10-27** GPT-6.1 Terra · **10-26** **Higgsfield Playable** (browser mobile games from a description or gameplay video; Playable Ads for Enterprise). https://higgsfield.ai/blog/higgsfield-playable-ads-and-games
- **10-23** **Ideogram Vector 1.0**; Kimi K3.1 Pro · **10-21** **Weekly Challenge** moved on-platform (current: WCC#8 "Close Enough", open until Dec 16, 300K credits; https://higgsfield.ai/community/contests) · **10-20** Chinese UI.
- **10-19** **Genjutsu Lite**; **3D Angles** ChatGPT plugin · **10-16** Academy course *AI Creation: First Steps* · **10-15** **Higgsfield Community**; FLUX 3 Video Upscaler update · **10-13** Unlimited Wan 3.0 week · **10-06** **Ad Multiplier** UI; **Nano Banana 2.1** · **10-02** **AI Influencer** (19 settings, no prompts); API cashback · **10-01** **Grok Imagine Video 1.5**; **FLUX 3 Image**. https://higgsfield.ai/creator-hub/changelog/2026-10
### September 2026
- **09-30** **Ads Studio** (static ads from a URL); Ideogram 4.5; Genjutsu Restyle; ChatGPT extension · **09-29** OpenAI Dots; GPT-6.1 Sol; credit reset · **09-28** **Eleven v4** · **09-27** Claude Sonnet 5.5 · **09-23** **Production Skills Bundle** (11 workflows for Blender/Adobe/TouchDesigner/DaVinci); **Seedream 5.0 Flash**; Claude Opus 5.5 · **09-22** **GPT Image 2.5**; GPT-6 Sol/Luna · **09-16** **Higgsfield API** · **09-15** After Effects presets · **09-11** **AI Motion Designer** · **09-10** Effects 2.0 in ChatGPT · **09-04** **3D Jutsu**; GPT-6 Astra · **09-03** Claude Fable 5.1. https://higgsfield.ai/creator-hub/changelog/2026-09
### August 2026
- **08-31** **MiniMax H3 Max** (768p; base H3 up to 2K) · **08-28** Korean/Japanese UI; Gemini Omni 1.1 Flash · **08-27** **FLUX 3 Video Upscaler**; Recraft V4 Styles / V4.1 Utility · **08-26** GLM-5.3 Flash · **08-25** Ad Multiplier skill for Claude · **08-24** **Wan 3.0 / Wan 3.0 Prime**; Affiliate program · **08-23** Projects in Supercomputer · **08-22** Grok Bot in MCP · **08-21** **Blender plugin**; Relight and Color Palette standalone · **08-20** **Faceless Studio** standalone · **08-11** **Higgsfield Layers**; Spanish UI · **08-10** Film Festival; new Audio + Qwen; Academy redesign · **08-07** 13 Viral Presets. https://higgsfield.ai/creator-hub/changelog/2026-08

## C. Not in the changelog but live or announced on the site
- **Higgsfield Miracle**: real-time editing of an existing clip (recolour by hex, remove or add objects, live text, relight, texture). **Coming soon, waitlist**, partner testing. https://higgsfield.ai/higgsfield-miracle
- **Higgsfield App Builder** (Supercomputer): generative web apps; end users spend their own credits; `*.higgsfield.app`. https://higgsfield.ai/app-builder-intro
- **Higgsfield Instant** (Chrome): Recreate any web image with Soul or Face Swap; prompt panels on YouTube tutorials. https://higgsfield.ai/higgsfield-instant
- **Higgsfield CLI**: `brew install higgsfield-ai/tap/higgsfield` / `npm i -g @higgsfield/cli`; `higgsfield generate cost|create`; `--json`. https://higgsfield.ai/blog/higgsfield-cli
- **Soul Cinema 1.5** image model (shown on /generate and /ai/image); its release date was not found (UNVERIFIED).
- **Academy:** 2 new courses (*ai-creation*, *build-3d-games-mcp*); see academy-catalog.md.
- **Plus plan price reference changed:** "$49 / 1,000 credits" in Oct–Nov posts, "$59 / 1,200 credits" in Dec posts (https://higgsfield.ai/blog/higgsfield-musical-cards). Check https://higgsfield.ai/pricing before quoting.

## D. Dates to watch
- 2026-12-16 18:00 UTC: $2M AI Film Workshop (YouTube). 2026-12-16 20:00 UTC: Prompt Battle closes. 2026-12-16: WCC#8 closes.
- 2027-01-01: MCP Dynamic Client Registration is switched off (CIMD only).


=== FILE: higgsfield-updater/references/community/academy-catalog.md ===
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


=== FILE: higgsfield-updater/references/community/blog-digest.md ===
# Higgsfield official blog — digest (snapshot 2026-12-27)

Index: https://higgsfield.ai/blog/sitemap.xml lists 409 URLs (posts and category pages). **48 posts were read in full** and are digested below, newest first. They were picked to cover product launches, prompt guides and recent how-tos; the "best X" listicles and "X vs Y" comparisons were skipped. The Appendix lists every other URL with its sitemap date, unread. Prices are as the post states them on its date. The **Plus plan reference rate changed** between posts: Oct–Nov posts use "$49 / 1,000 credits", and Dec posts use "$59 / 1,200 credits" (both from the posts' own footnotes; current pricing is UNVERIFIED).

## Added 2026-12-27 (12 new posts since 2026-12-20; 3 read, own summaries)
- 2026-12-27 https://higgsfield.ai/blog/inside-higgsfield-4-how-we-make-animated-films — how Higgsfield Animation (about 20 animators) mixes drawing, 3D and AI. Useful tip: Soul 2.0 with a Moodboard (reusable style from reference images) was used to get a hand-drawn look from the director's own sketches. Read in part.
- 2026-12-26 https://higgsfield.ai/blog/nano-banana-3-prompt-guide — 10 tested prompts. Cover six parts (subject, scene, light, camera, style, exact on-image text); name every clothing layer and light source; High thinking for text and layout, Medium for photos; a base portrait as reference keeps a character consistent; SVG output at 1K for logos. Prices 1.25/1.75/3.5/11 cr at 1K/2K/4K/8K (blog, checked 12-26; our live quote on 12-13 differed, so use the live quote).
- 2026-12-24 https://higgsfield.ai/blog/arena-zero-contest-win-for-an-original — Arena Zero Contest rules (see WHATS-NEW 00).
- Other new slugs, not read (UNVERIFIED): best-platforms-to-use-gpt-image-2-6, best-platforms-to-use-seedance-2-6, most-realistic-ai-photo-generators, how-to-make-product-photos-with-ai, best-ai-image-background-removers, best-platforms-to-use-nano-banana-3, how-to-generate-videos-meta-muse, best-ai-anime-generators, best-grok-image-alternatives.

## Added 2026-12-20 (16 new posts since the last snapshot; 9 read, own summaries)
- 2026-12-19 https://higgsfield.ai/blog/meet-higgsfield-anime-studio — Anime Studio guide: projects, Anime Cast (style/base/face/hair), 31 styles, genre/palette/tempo/fps/language settings, AI Director chat, consistent cast across episodes. See workflows/anime-studio.md.
- 2026-12-18 https://higgsfield.ai/blog/seedance-2-6-on-higgsfield — Seedance 2.6 / Flash: same length, 4K and 50-ref limits as 2.5; ByteDance claims better multi-action prompt following and steadier fast motion; Flash now 720p/1080p, 20 refs.
- 2026-12-18 https://higgsfield.ai/blog/how-to-make-videos-with-seedance-2-6 — how-to for 2.6 (read only by title; UNVERIFIED content).
- 2026-12-16 https://higgsfield.ai/blog/muse-2-0-on-higgsfield — Muse Image 2 / Video 2 settings, strengths (faithful edits, acting) and weak spots; promo 1 credit/s to Dec 22. https://higgsfield.ai/blog/best-ways-to-access-meta-muse (title only)
- 2026-12-14 https://higgsfield.ai/blog/kling-4-5-on-higgsfield — Kling 4.5 vs 4.0 table, settings, draft workflow and credit examples (45 s draft 45 credits, 1080p 112.5). Also title-only: kling-4-5-multi-shot-video, best-ways-to-use-kling-4-5.
- Other new slugs, not read (UNVERIFIED): how-to-make-anime-videos, how-to-make-an-ai-movie-trailer, how-to-generate-ai-videos-and-images-in-cursor-and-codex, higgsfield-chatgpt-for-marketing, ai-video-prompts, best-ai-photo-editors, best-krea-alternatives, best-openart-alternatives-2027.

## Cross-cutting lessons (the practical know-how)
1. **House prompt format for video** (Seedance 2.5, MAGI-2, HappyWan, Cinema Studio, and the community top shots all converge on it). Labelled blocks in a fixed order: GLOBAL STYLE / SCENE CONTEXT → CHARACTERS / CAST (age, build, wardrobe, one distinguishing detail; "@image1 is …") → LOCATION (MAP) → FIRST FRAME AND (SPATIAL) BLOCKING (who is where; MAGI-2 even uses x-percent positions) → timed shots ("0.0s to 3.6s: …", "Shot 1 … Hard cut") → OPTICS/CAMERA (one move per shot) → PHYSICS → LIGHTING (one named source, direction, colour) → AUDIO (named sounds, quoted dialogue with time ranges, "No music" when stitching) → POSITIVE LOCKS (count lock "exactly four, never five", side-of-frame lock, "never looks into the lens"). Sources: https://higgsfield.ai/blog/seedance-2-5-prompting-guide , https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work , https://higgsfield.ai/blog/happy-wan-prompt-guide , https://higgsfield.ai/blog/ai-video-prompt-mistakes
2. **Exclusions beat adjectives.** "Explicitly excluding what shouldn't appear… prevents more failures than adding more positive description" (https://higgsfield.ai/blog/seedance-2-5-prompting-guide). Fillers like "8k, hyperrealistic, best quality, add more people if it looks better, dynamic cinematic angles" are the *bad-prompt* examples (https://higgsfield.ai/blog/ai-video-prompt-mistakes).
3. **Name visible actions, not moods.** Write "one slow deep breath, turns her head", not "moody". Describe a move by its start and end points ("arcs from rear-three-quarter left… settles dead astern"), not "flies fast". Name every point of contact (hands, fingers) to avoid extra fingers. Name a single sun or source to avoid "two suns". (https://higgsfield.ai/blog/ai-video-prompt-mistakes)
4. **Settings and prompt must agree.** In Cinema Studio 4.0 the settings carry the light, focus and movement, so prompts can be under 90 words. Leaving Tempo on Auto cut 5 of 6 test clips into several shots; choose Single shot for one take. Change one setting at a time and test on a 5-s clip. (https://higgsfield.ai/blog/cinema-studio-4.0-full-tutorial , https://higgsfield.ai/blog/cinema-studio-4-0-complete-guide)
5. **Draft cheap, then finalize.** Seedance 2.5 480p draft for 10 s = 30 credits vs 160 at 1080p (https://higgsfield.ai/blog/why-ai-video-generations-fail). MAGI-2: test 4–6 s first (https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work). HappyWan: test 10 s at 720p (35 cr), then render up to 45 s (https://higgsfield.ai/blog/happy-wan-prompt-guide). Watch the full clip, especially **seconds 5–8** (https://higgsfield.ai/blog/why-ai-video-generations-fail).
6. **Consistency stack.** Soul ID (trained from 20–80 photos, 25–30 cr) → saved as an **Element** (@tag; category Character/Location/Prop; one image is enough) → tag @Character + @Location in every shot prompt with identical Film setup/Camera/Palette/Lighting. Fix a drifting face on a still *before* animating. (https://higgsfield.ai/blog/keep-ai-character-consistent , https://higgsfield.ai/blog/consistent-characters-locations)
7. **Two characters in one scene:** one sheet per character + count lock ("one Jerry and one Lucy"; "sheets carry identity only, not a split-screen layout") + scale lock (163 cm vs 125 cm, "Lucy ≈77% of Jerry's height") + position lock (screen-left/right, which hand holds the prop) + "location image = geography only, create new camera positions". (https://higgsfield.ai/blog/two-characters-one-scene-ai-video)
8. **Fix, don't regenerate:** if 2 or more stability checks fail, regenerate. If only one thing is wrong, use Edit video, Relight, Genjutsu Objects swap or Editing Room. (https://higgsfield.ai/blog/how-to-make-ai-video-look-filmed , https://higgsfield.ai/blog/edit-ai-video-without-regenerating)
9. **Agent pipelines:** MCP for chat use (plan credits), API for unattended use (billed in USD), CLI for Claude Code. Jobs are async: submit, then poll. Send an idempotency key. Outputs expire after **7 days**. Add "NO MUSIC. Natural ambient sound only." to each clip that will be stitched. **Unlimited and free generations apply only on higgsfield.ai, not via MCP or CLI.** (https://higgsfield.ai/blog/ai-video-generation-claude-agent-pipeline)

## Posts (newest first)

| Date | Post | Key takeaways |
|---|---|---|
| 2026-12-12 | [How to Add AI Video Generation to a Claude Agent Pipeline](https://higgsfield.ai/blog/ai-video-generation-claude-agent-pipeline) | 3 entry points (MCP / API wrapped as a tool / CLI from Claude Code). 5-stage pipeline: brief → scenario → generation call → result check → publish. A 10-s 720p Happy Wan clip ≈ $1.00 via API. Async jobs, cancel only while queued (otherwise 400), 429 `account_queue_full`, files kept 7 days (`expires_at`). "Claude can't watch the clip": QC needs extracted frames or a person. |
| 2026-12-12 | [Keep a Character's Face Consistent](https://higgsfield.ai/blog/keep-ai-character-consistent) | Soul ID from 20–80 photos (25–30 cr). An @character reference works within one Seedance generation; an Element works across clips. Face Swap on video opens Genjutsu Objects swap (4–30-s clips, up to 30 refs). Full run (Soul ID + 4 images + two 5-s 1080p Seedance clips) = 185.5 cr. Fix table: a profile-angle drift → add photos from that angle or generate that angle as a still first; new light → approve the face in that light on a still first; wide shots → move closer and add a full-height training photo. |
| 2026-12-11 | [Why AI Video Generations Fail](https://higgsfield.ai/blog/why-ai-video-generations-fail) | Failed (error) generations are refunded; finished-but-flawed clips are charged. A queued job cancelled on Higgsfield is refunded. 7-point pre-flight checklist: literal terms, a sharp front-facing reference, the same reference across related generations, described physics, short shots when consistency matters, a reference that matches the scene, review seconds 5–8. Case: *THE THAW* (Eric Hsiao, Seedance 2.5). |
| 2026-12-11 | [Turn Manga/Webtoon into Anime](https://higgsfield.ai/blog/how-to-turn-manga-into-anime-with-ai) | Clean and colour the panels, remove speech bubbles, upload the panels in reading order as **frames to Kling 4.0** (up to 10 frames). Prompt = opening instruction ("one video, frames as key scenes, in order, real time") + one block per scene with a time range, **one action + one camera move** each, dialogue inside its scene, order cues ("only after the line") + a sound line. Others' manga: personal use only. |
| 2026-12-10 | [Musical Cards](https://higgsfield.ai/blog/higgsfield-musical-cards) | 4-step editor: Style (Fairy tale, Claymation, Pixel art, 3D cartoon…) → Music (13 genres + Surprise me) → Occasion → Character (name/role, photo, "Add fact"). Length 20–120 s in 5-s steps (default 30), 9:16, captions on by default. ≈65 cr/20 s, 95/30 s, 365/120 s; credits are reserved first (105 for 30 s). The song language follows the facts' language. Tone has no setting: write it into the facts (Warm/Funny/Roast/Romantic). MCP: `/musical-cards`. |
| 2026-12-09 | [How to access MiniMax H3](https://higgsfield.ai/blog/how-to-access-minimax-h3) | A multi-platform access comparison (Hailuo, Higgsfield, Runway, Leonardo, Krea, Magnific, OpenArt, PixVerse). Changelog: H3 Max caps at 768p while base H3 reaches 2K (https://higgsfield.ai/creator-hub/changelog/2026-08). |
| 2026-12-08 | [Nano Banana 3 on Higgsfield](https://higgsfield.ai/blog/nano-banana-3-on-higgsfield) | Up to **8K**; Format PNG/JPG/WEBP/**SVG**; Background Auto/Opaque/Transparent (PNG/WEBP only); Thinking Minimal/Medium(default)/High; Web and Image search toggles; 1–4 per run; 11 aspect options incl. 21:9. 1.25/1.75/3.5/11 cr at 1K/2K/4K/8K (blog/website figures; live MCP quote 2026-12-13: 0.75 at 2K, 2 at 4K — use the quote). Edits one object or text line, keeps the rest; give **HEX codes and font names**. Rolling out gradually. "Say in the prompt what each reference is for." |
| 2026-12-08 | [HappyWan Prompt Guide](https://higgsfield.ai/blog/happy-wan-prompt-guide) | Order: subject, setting, action → camera, sound, lighting, style. Concrete nouns; plain film terms; **one camera move per shot**; quote dialogue with a time ("35.8–38.8s") and a voice description; place each person ("runner on the left"). Strong at camera, action, water/fire/weather and long takes; **weak at small details and hands, and at keeping one style across generations**, so pair it with other models. 1.75–6.75 cr/s (Prime 2.25–9.25). |
| 2026-12-07 | [Arena Prompt Battle](https://higgsfield.ai/blog/higgsfield-arena-prompt-battle) | $500K, 93 winners; a prompt plus ≥1 reference, two anonymous models generate, blind votes; ranked by voter agreement. Deadline extended to Dec 16 20:00 UTC. |
| 2026-12-07 | [Meet HappyWan](https://higgsfield.ai/blog/happy-wan-on-higgsfield) | Alibaba; 2–45 s, 480p/720p/1080p, native audio; modes References (50 img / 10 vid / 10 audio) · Frames · **Edit** · **Extend**; 21:9 added. 3.5 cr/s at 720p, 6.75 at 1080p. HappyWan Prime is a separate faster model. **Tip:** give each shot a time range that ends exactly at the chosen duration. If shots end early, the action stretches; if they run past it, actions blend or objects morph. |
| 2026-12-04 | [Video Ads with Claude (Full Workflow + Prompts)](https://higgsfield.ai/blog/full-ad-campaign-inside-claude) | Claude writes the brief, script and hooks; Higgsfield MCP makes the video, voice and captions. First ad = one prompt with a product reference, the benefit and the format. Then **Hook Multiplier** (new spoken openings) and **Ad Multiplier** (swap people/product/outfit/location in a 4–30-s ad, keeping motion, cuts and audio). 10-s 1080p Seedance 2.5 = 160 cr; 3 hooks = 192 cr. |
| 2026-12-03 | [Higgsfield Isekai](https://higgsfield.ai/blog/meet-higgsfield-isekai) | Photos → a personalised cartoon gift. 130+ scenes in the Motion Library (Individual/Couple/Family/Friends) or your own 4–30-s reference animation; up to 10 images (people + places). Prompt switch only with your own reference or a trimmed long scene. 27.5 cr / 10 s. Publish to the Community feed as a reusable scene. Isekai vs Genjutsu table in the post. |
| 2026-11-26 | [MAGI-2 Prompt Guide](https://higgsfield.ai/blog/magi-2-prompt-guide-10-prompts-and-settings-that-work) | 6 parts: subject, scene, action, light, camera, sound. Simple shots need 60–120 words; dialogue scenes need several hundred. End with locks. Quote dialogue; "no music" or Sound off. Over 15 s, use a timed shot list. 2.5 cr/s at 1080p. Mistakes: several unrelated events in one clip; describing dialogue instead of quoting it. |
| 2026-11-25 | [MAGI-2 on Higgsfield](https://higgsfield.ai/blog/higgsfield-magi-2) | Sand AI; 4–30 s, 1080p/25 fps, 6 aspect ratios; refs 10 img / 5 vid / 5 audio + start/end frames; text-instruction edits. Best with 1–2 actions and one camera move per clip. |
| 2026-11-23 | [GPU Harness](https://higgsfield.ai/blog/higgsfield-gpu-harness) | Cloud NVIDIA GPU computers, **71–197 cr per GPU-hour**, Blender/ArtCraft/open models/LoRAs (Hugging Face, Civitai). Driven from Claude, ChatGPT or Supercomputer; the workspace is saved when stopped. |
| 2026-11-21 | [Property Studio](https://higgsfield.ai/blog/higgsfield-property-studio) | Floor plan (PNG/JPEG/WebP/PDF ≤15 MB) → room recognition → 3D layout (walls, then furniture) → room-by-room script plus voice (library, own sample, or ready recording) → tour 45 s–4 min, 720p/1080p/4K. Up to 20 images (Render vs Reference per room, or Global style). **~1,500–2,000 cr per walkthrough.** Check room names before the layout step (it uses most of the credits); describe small changes rather than rebuilding. Beta. |
| 2026-11-21 | [Editing Room](https://higgsfield.ai/blog/higgsfield-editing-room) | Upload ≤10 min; auto shot split. Six tools: Swap person (Genjutsu, multi-shot, 2–30 s), Change angle (in-shot, 2–15 s), Change location (multi-shot, 2–30 s), Move camera (static shot → dolly/pan/orbit, 2–15 s), Relight (presets such as "Golden hard Rembrandt", custom sphere lights, or a prompt; 2–15 s), Edit with prompt (paint a brush area, ≤30 s). Edits stack; Split/Compare/Final views; 480–1080p; batch. Test with batch size 1. |
| 2026-11-20 | [Unlimited Seedance 2.5](https://higgsfield.ai/blog/seedance-unlimited) | As of Nov 21: unlimited Seedance 2.5 in the 3-day MCP free trial and on the Scale business plan (after business verification). All offers are time-limited; check "Active unlimited models". |
| 2026-11-20 | [MCP moves to CIMD](https://higgsfield.ai/blog/higgsfield-mcp-moves-to-cimd) | Dynamic Client Registration is switched off **Jan 1, 2027**; third-party MCP clients must use Client ID Metadata Documents. Users of ready-made clients need to do nothing. |
| 2026-11-18 | [Generate AI Videos in Claude with Higgsfield MCP](https://higgsfield.ai/blog/Generate-AI-Videos-From-Claude-with-Higgsfield-MCP) | Custom connector `https://mcp.higgsfield.ai/mcp`; Claude Code uses the CLI and Skills. 3-day free trial in Claude (card required; say "cancel auto-renewal"). 10-s Seedance 2.5 = 70 cr at 720p, 160 at 1080p. Also images ≤4K, voices and cloned voices, Ads Studio, Short Drama. |
| 2026-11-15 | [Short Drama Studio](https://higgsfield.ai/blog/higgsfield-short-drama-studio) | Script (PDF/DOCX/FDX/TXT/MD ≤10 MB) → Cast & World → Episodes. 15 styles (Higgsfield Cinematic default, K-Drama, 90's, Dark Academia, Anime, 2.5D, Classic/Painterly/Noir 3D, CGI, Classic/Painterly 2D…). Quality 480p draft/720p/1080p; "Attraction" Basic/Medium/High. Free "Generate faces" gives 4 options per character; Add look / Add state. **Tips:** draft at 480p, pick faces manually (cheaper), lock Cast & World before episodes. Desktop only. |
| 2026-11-09 | [Seedream 5.5](https://higgsfield.ai/blog/seedream-5-5-higgsfield) | Native transparent background (RGBA); edits up to 100 rounds keep unedited pixels; dense small text. Put the exact text in quotes and say where it goes. 2.5 cr at 1K/1.5K, 3.5 at 2K (4K added Nov 26 per the changelog). Default aspect 4:3. Not available in the US (changelog). |
| 2026-11-05 | [How to Make Cinematic AI Videos (Cinema Studio 4.0 full guide)](https://higgsfield.ai/blog/cinema-studio-4.0-full-tutorial) | One scene goal → one technique per layer (framing/Aperture = attention, Lighting = mood, Palette = colour, Movement/Tempo = energy). Make prompt and settings agree (Contre jour means light behind the subject). Split multi-shot scenes by timecode; hard rules only for what must not change; test on 5 s. |
| 2026-11-04 | [GPT Image 2.6](https://higgsfield.ai/blog/gpt-image-2-6-higgsfield) | **Flare** (fast drafts) vs **Sunburst** (precise: faces, products, text). PNG / animated **GIF** / **SVG** (preview). Quality Auto…Max, Reasoning effort, Temperature, markup-guided edits, ≤16 refs. GIF: one simple action, fixed camera; frames 3–30 at 512², 20–2000 ms per frame (9 frames × 200 ms = 1.8-s loop). If Flare changes details you need, rerun in Sunburst. |
| 2026-11-04 | [Shorts Studio](https://higgsfield.ai/blog/higgsfield-introduces-shorts-studio) | 9:16 AI-presenter shorts: up to 38 images/videos (characters/products/clothing), script, optional motion reference (10–120 s); 15 s/30 s/1 min/2 min; Basic vs High (90–1,920 cr); 25+ presets; generate on the web or "in Claude". Pre-post check: face stable, product label stable, speech matches script, face and product away from the 9:16 edges (UI zones). |
| 2026-11-04 | [Consistent Characters and Locations](https://higgsfield.ai/blog/consistent-characters-locations) | Location consistency is "the harder half". Make an establishing shot → save it as a Location Element → add a Character Element → generate each angle with **both tags** and identical settings → check each frame against the establishing shot. Elements ≠ Soul ID. |
| 2026-11-03 | [Mangaka](https://higgsfield.ai/blog/higgsfield-introduces-mangaka) | Idea or script → manga/comics/webtoon: story, characters, chapters/pages, page editing, export or publish; Recreate from templates. (Settings and pricing are in the post; only skimmed.) |
| 2026-10-28 | [Beginner's Guide to AI Video](https://higgsfield.ai/blog/how-to-make-ai-videos-beginners-guide) | Mistakes table: vague prompts; text-to-video for a specific person (use image-to-video); starting at 1080p (start at 720p); changing several variables; judging only the first frame; too-short prompts. Tip: have Claude or ChatGPT draft the prompt. |
| 2026-10-28 | [Blender plugin](https://higgsfield.ai/blog/higgsfield-blender-plugin) | A floating bar over the viewport with the full model catalogue; results go into the open scene; Blender Bridge via MCP. |
| 2026-10-27 | [Cinema Studio 4.0 Complete Guide](https://higgsfield.ai/blog/cinema-studio-4-0-complete-guide) | Settings: Genre (General/Action/Epic/Drama/Comedy/Horror/Noir), Era (1960s–2020s), Tempo (Auto/Chaotic/Dynamic/Calm/Single shot), Camera body (Modern/35mm/8mm/DV), 5 lenses, Aperture f/1.4–f/11, 30+ moves, Emotion wheel (8) tagged to @character, 50+ palettes, lighting presets (Silhouette, Practicals, Window, Overhead fall, Contre jour, Soft cross), ≤50 refs, ≤30 s, ≤1080p. Prompt order: subject → setting → action → sequence. 10 s = 30/70/160 cr at 480/720/1080p. Sample MCP request wording is in the post. |
| 2026-10-25 | [Playable Ads and Games](https://higgsfield.ai/blog/higgsfield-playable-ads-and-games) | Playable Ads (Enterprise; export to nine ad networks) and Playable Games (all plans), Manual or Auto mode, also via Claude MCP. |
| 2026-10-25 | [Higgsfield Academy](https://higgsfield.ai/blog/higgsfield-academy) | AI Creation: First Steps details. See academy-catalog.md. |
| 2026-10-24 | [Make AI Video Look Filmed](https://higgsfield.ai/blog/how-to-make-ai-video-look-filmed) | Plan light, one move per shot, focus depth. **Stability check:** full screen; scrub first/middle/last frames; keep the steadiest of a batch; watch with sound on, then off. Product/background/edges → Edit video; light → Relight; camera → Recreate with one move; sound → Recreate with sound described. |
| 2026-10-22 | [Content Factory](https://higgsfield.ai/blog/higgsfield-introduces-content-factory) | "What if…" faceless videos 15 s–5 min, 1–4 episodes, 50+ presets, a TikTok/IG link as format reference (does not copy words or story). Claude: `/content-factory What if …`. Also a Supercomputer skill. 15.75 cr per 15 s episode. Tips: one clear question, escalating consequences, a stated tone, references chosen for a reason, fact-check claims. |
| 2026-10-20 | [Kling 4.0](https://higgsfield.ai/blog/kling-4-0-on-higgsfield) | 3–30 s, 720p/1080p, **up to 10 keyframes**, up to 15 refs (10 img + 5 vid), stereo audio, multilingual voices and on-screen text, prompts ≤8,000 tokens, 21:9. 13.75 cr/5 s at 720p, 120 cr/30 s at 1080p. With keyframes, the prompt describes the action and camera *between* them. Strong at fights and sports. |
| 2026-10-19 | [Higgsfield CLI](https://higgsfield.ai/blog/higgsfield-cli) | Install: `brew install higgsfield-ai/tap/higgsfield` / `npm i -g @higgsfield/cli` / curl install.sh; `higgsfield auth login`; `higgsfield generate cost …` then `generate create <model> --mode omni_reference --start-image <job_id> --prompt …`; `--json`; batch loop over prompts.txt; `model list/get`. Tested on v1.1.26. |
| 2026-10-17 | [Higgsfield Community](https://higgsfield.ai/blog/higgsfield-community) | Open Projects (with or without prompts), Shots with **Recreate**, rating points (+3 profile, +2 first recreate, +15 Academy course, +4 first Open Project, +30 per verified project, +1 per paid recreate up to 15/mo), credit milestones, Grants. Publish modes Feature/Series/Carousel. |
| 2026-10-13 | [Two Characters, One Scene](https://higgsfield.ai/blog/two-characters-one-scene-ai-video) | See cross-cutting #7. The full 18-s two-sibling prompt with @image1…@image10 is in the post (Cinema Studio 4.0). |
| 2026-10-12 | [Katana](https://higgsfield.ai/blog/higgsfield-katana) | A Claude skill: reference edit (your video or a library preset) + up to 5 photos → the edit rebuilt with your assets, matching shot order, timing, cuts on music, and the track. `/katana`, `/katana/<preset>`, or a plain request. Images attached in Claude chat are NOT passed through; use the Higgsfield upload window or a direct media URL (no IG/TikTok profile links). Presets: Personalized edits / Style transfer / Motion transfer; community presets need a 3–30-s video, ≤40 images and an @-prompt. |
| 2026-10-07 | [Why Your AI Video Doesn't Follow the Prompt](https://higgsfield.ai/blog/ai-video-prompt-mistakes) | A 6-step build (lock the cast → block → camera as a physical setup → beat-by-beat actions with contact points → physics and one-source light → audio and finish with exclusions) and 7 bad→good prompt pairs (campfire cast, two suns, mood words, a warping jet, a football play). Pre-generate checklist. Popcorn for storyboarding complex scenes. |
| 2026-10-03 | [New AI Influencer](https://higgsfield.ai/blog/new-ai-influencer) | A character built from **19 menu settings** (no prompts), 3-level intensity scale (Average…Extreme), can carry your own face; the Motion tab animates it via Genjutsu. |
| 2026-09-16 | [Inside Higgsfield #2: How We Built Supercomputer](https://higgsfield.ai/blog/how-we-built-supercomputer) | Origin: creators ran an LLM on one screen and Higgsfield on the other. Supercomputer carries prompts, references, assets and context; "Free Mode" lessons. |
| 2026-09-16 | [Change One Element Without Regenerating](https://higgsfield.ai/blog/edit-ai-video-without-regenerating) | Genjutsu (object or motion), Seedance 2.5 Edit (region), Video Relight compared; when you still must regenerate. |
| 2026-09-08 | [Soul 2.0 vs Nano Banana Pro](https://higgsfield.ai/blog/soul-2-vs-nano-banana-pro) | Soul 2.0 for cinematic/editorial portraits, presets, **Soul HEX** colour control, Soul ID series, Moodboards; NB Pro for one-reference quick shots, packaging text and stylised art. Tips: one Moodboard per series; HEX instead of colour words; train Soul ID before a series. |
| 2026-08-31 (upd. 11-02) | [Genjutsu](https://higgsfield.ai/blog/higgsfield-genjutsu) | Motion Transfer (+20 Styles or a custom style image) and Object Swap; 1 clip of 4–30 s, ≤30 refs, 30+ presets, ≤1080p, the prompt is optional. 15 s: MT 45/105/300 cr, OS 48/112/320 cr (480/720/1080p). **Genjutsu Lite** (Oct 20): ≤10 refs, auto mode, 720p 96 / 1080p 192 cr per 15 s. |
| 2026-08-13 | [Seedance 2.5 Complete Prompting Guide](https://higgsfield.ai/blog/seedance-2-5-prompting-guide) | Block order: GLOBAL STYLE → SCENE → CHARACTERS → LOCATION → FIRST FRAME AND BLOCKING → Shot 1…n ("Hard cut") → OPTICS/CAMERA → PHYSICS → LIGHTING → AUDIO. 10 tested prompts (UGC airplane-selfie ad, K-pop 4-member 24-beat with MEMBER COUNT LOCK and a dual-quality [FILM]/[REPORTER CAM] system, noir, horror, documentary…). Findings: references beat text for identity; **genre and lighting settings do more than prose**; multi-character scenes are hardest; shot-by-shot beats a single paragraph; **don't max out the 50 refs** because clutter reduces coherence. |
| 2026-08-06 (upd. 11-10) | [Seedance 2.5 on Higgsfield](https://higgsfield.ai/blog/seedance-2-5-on-higgsfield-2026) | 30 s, native 4K, audio in the same pass, region edit, 50 refs, ~20% better adherence than 2.0. UI selectors: Era, Genre, Lighting, Camera, Emotional control, Physics (realistic/superhero/hyperbolic), Soul Hex colour transfer, motion control, R2V motion guidance, Draw to Video, Extend/Transition/Reverse, Web 3D scene builder, montage pacing. |
| 2026-07-03 | [Supercomputer Guide](https://higgsfield.ai/blog/higgsfield-supercomputer-guide) | One agent plans the steps, picks the models, **shows the cost before running**, and executes on approval; no re-uploading between tools. |

## Appendix — all other blog URLs in the sitemap (not read; date = sitemap lastmod)
- 2026-12-12 https://higgsfield.ai/blog/how-to-make-real-estate-video-ads-with-ai
- 2026-12-12 https://higgsfield.ai/blog/ai-video-production-workflow-social-media-agencies
- 2026-12-12 https://higgsfield.ai/blog/top-tier-ai-video-plans-filmmakers-2026
- 2026-12-12 https://higgsfield.ai/blog/guides
- 2026-12-12 https://higgsfield.ai/blog/Comparisons
- 2026-12-11 https://higgsfield.ai/blog/soungyun-park-woojin-park-mute
- 2026-12-11 https://higgsfield.ai/blog/best-ai-video-editing-tools-professionals-2026
- 2026-12-11 https://higgsfield.ai/blog/credits-vs-unlimited-ai-video-generation
- 2026-12-11 https://higgsfield.ai/blog/creatorstories
- 2026-12-10 https://higgsfield.ai/blog/best-ai-video-translators
- 2026-12-10 https://higgsfield.ai/blog/best-ai-video-generators-long-videos
- 2026-12-10 https://higgsfield.ai/blog/connect-ai-ad-creatives-to-revenue
- 2026-12-10 https://higgsfield.ai/blog/how-to-upscale-video-with-ai
- 2026-12-10 https://higgsfield.ai/blog/best-all-in-one-subscription-ai-images-video
- 2026-12-10 https://higgsfield.ai/blog/editorials
- 2026-12-09 https://higgsfield.ai/blog/ai-video-platforms-dedicated-support-onboarding
- 2026-12-09 https://higgsfield.ai/blog/best-platforms-happy-wan
- 2026-12-09 https://higgsfield.ai/blog/higgsfield-vs-heygen-2026
- 2026-12-09 https://higgsfield.ai/blog/higgsfield-vs-kling-2026
- 2026-12-08 https://higgsfield.ai/blog/how-to-make-ai-avatar-2026
- 2026-12-08 https://higgsfield.ai/blog/higgsfield-appoints-amy-shapero-cfo
- 2026-12-08 https://higgsfield.ai/blog/higgsfield-vs-adobe-firefly-2026
- 2026-12-08 https://higgsfield.ai/blog/higgsfield-vs-magnific-2026
- 2026-12-08 https://higgsfield.ai/blog/news
- 2026-12-07 https://higgsfield.ai/blog/higgsfield-1-5b-annualized-revenue-run-rate
- 2026-12-06 https://higgsfield.ai/blog/best-ai-tools-for-ad-creative-testing-in-2026
- 2026-12-05 https://higgsfield.ai/blog/best-ai-music-video-generators
- 2026-12-05 https://higgsfield.ai/blog/Best-Enterprise-AI-Video-Platforms-in-2026
- 2026-12-05 https://higgsfield.ai/blog/best-canva-alternatives-for-ai-videos-and-images
- 2026-12-05 https://higgsfield.ai/blog/best-ai-video-ad-tools-for-small-business-in-2026
- 2026-12-05 https://higgsfield.ai/blog/best-ai-meme-generators-in-2026
- 2026-12-05 https://higgsfield.ai/blog/best-cinematic-ai-video-generators
- 2026-12-04 https://higgsfield.ai/blog/best-ai-video-background-removers
- 2026-12-04 https://higgsfield.ai/blog/best-ai-explainer-video-makers
- 2026-12-04 https://higgsfield.ai/blog/best-image-to-video-ai-generators-2026
- 2026-12-04 https://higgsfield.ai/blog/best-ai-video-upscalers-2026
- 2026-12-04 https://higgsfield.ai/blog/best-affordable-ai-video-generators
- 2026-12-03 https://higgsfield.ai/blog/how-to-animate-product-photos-with-ai
- 2026-12-03 https://higgsfield.ai/blog/best-ai-headshot-generators
- 2026-12-03 https://higgsfield.ai/blog/best-ai-tools-restaurant-ads-2026
- 2026-12-03 https://higgsfield.ai/blog/best-artlist-alternatives-ai-video-2026
- 2026-12-03 https://higgsfield.ai/blog/higgsfield-vs-openart-2026
- 2026-12-03 https://higgsfield.ai/blog/best-ai-video-mcp-servers
- 2026-12-02 https://higgsfield.ai/blog/best-ai-platforms-create-ads-from-url
- 2026-12-02 https://higgsfield.ai/blog/best-ai-video-generators-2026
- 2026-12-02 https://higgsfield.ai/blog/how-to-make-marketing-videos-with-ai-for-your-brand
- 2026-12-02 https://higgsfield.ai/blog/enterprise-ai-video-tools-2026
- 2026-12-02 https://higgsfield.ai/blog/best-ai-tools-for-game-trailers
- 2026-12-02 https://higgsfield.ai/blog/best-ai-face-swap-tools-2026
- 2026-12-02 https://higgsfield.ai/blog/best-heygen-alternatives-2026
- 2026-12-01 https://higgsfield.ai/blog/higgsfield-vs-heygen-video-ads
- 2026-12-01 https://higgsfield.ai/blog/best-ai-video-tools-for-brand-marketing-videos-in-2026
- 2026-11-30 https://higgsfield.ai/blog/higgsfield-soul-id-vs-runway-references
- 2026-11-29 https://higgsfield.ai/blog/best-ai-ad-generators
- 2026-11-28 https://higgsfield.ai/blog/best-ai-video-makers-for-youtube
- 2026-11-28 https://higgsfield.ai/blog/best-ai-photography-tools-for-ecommerce-in-2026
- 2026-11-27 https://higgsfield.ai/blog/best-ai-video-platforms-brand-control
- 2026-11-27 https://higgsfield.ai/blog/most-realistic-ai-video-generators
- 2026-11-27 https://higgsfield.ai/blog/best-ai-avatar-generators-talking-videos
- 2026-11-27 https://higgsfield.ai/blog/higgsfield-black-friday-2026
- 2026-11-27 https://higgsfield.ai/blog/higgsfield-black-friday-market
- 2026-11-26 https://higgsfield.ai/blog/ai-video-commercial-use
- 2026-11-26 https://higgsfield.ai/blog/how-to-make-animated-video-with-ai
- 2026-11-26 https://higgsfield.ai/blog/10-best-ai-lip-sync-tools-for-any-language-2026
- 2026-11-26 https://higgsfield.ai/blog/best-free-ai-video-generators
- 2026-11-25 https://higgsfield.ai/blog/best-platforms-to-use-nano-banana-2
- 2026-11-25 https://higgsfield.ai/blog/best-ways-to-access-magi-2
- 2026-11-25 https://higgsfield.ai/blog/best-ways-to-access-gemini-omni-flash-2026
- 2026-11-24 https://higgsfield.ai/blog/best-ai-image-generators-2026
- 2026-11-23 https://higgsfield.ai/blog/best-veo-alternatives-character-consistency
- 2026-11-23 https://higgsfield.ai/blog/how-to-make-beauty-video-ads-with-ai
- 2026-11-23 https://higgsfield.ai/blog/higgsfield-opens-14b-microdrama-market
- 2026-11-21 https://higgsfield.ai/blog/best-text-to-video-ai-generators
- 2026-11-19 https://higgsfield.ai/blog/best-ai-tools-for-beauty-ads
- 2026-11-19 https://higgsfield.ai/blog/how-to-make-restaurant-video-ads-with-ai
- 2026-11-18 https://higgsfield.ai/blog/higgsfield-anthropic-linked-billing
- 2026-11-17 https://higgsfield.ai/blog/a-simple-guide-to-face-swap
- 2026-11-17 https://higgsfield.ai/blog/how-to-make-ai-short-drama-series
- 2026-11-16 https://higgsfield.ai/blog/consistent-brand-mascot-ai
- 2026-11-14 https://higgsfield.ai/blog/higgsfield-most-adopted-image-video-ai-ramp
- 2026-11-14 https://higgsfield.ai/blog/tiktok-shop-product-videos-a
- 2026-11-13 https://higgsfield.ai/blog/generate-ai-videos-chatgpt-2026
- 2026-11-12 https://higgsfield.ai/blog/best-ai-tools-micro-dramas-2026
- 2026-11-12 https://higgsfield.ai/blog/higgsfield-talent-contest
- 2026-11-12 https://higgsfield.ai/blog/scale-ai-video-production-for-clients
- 2026-11-11 https://higgsfield.ai/blog/start-faceless-channel-with-ai
- 2026-11-11 https://higgsfield.ai/blog/higgsfield-11-11-deals
- 2026-11-11 https://higgsfield.ai/blog/higgsfield-soc-2-type-ii-gdpr-assessment
- 2026-11-10 https://higgsfield.ai/blog/best-capcut-alternatives-ai-videos-2026
- 2026-11-10 https://higgsfield.ai/blog/munira-alkharraz-higgsfield
- 2026-11-10 https://higgsfield.ai/blog/seedance-2-5-pricing-2026
- 2026-11-09 https://higgsfield.ai/blog/ai-ecommerce-ads-2026
- 2026-11-09 https://higgsfield.ai/blog/tools-for-consistent-ai-characters
- 2026-11-08 https://higgsfield.ai/blog/inside-higgsfield-3-how-we-built-higgsfield-originals
- 2026-11-08 https://higgsfield.ai/blog/best-ai-video-generators-marketing-ads-2026
- 2026-11-08 https://higgsfield.ai/blog/inside-higgsfield
- 2026-11-07 https://higgsfield.ai/blog/best-ai-animation-platforms-2026
- 2026-11-06 https://higgsfield.ai/blog/how-to-make-youtube-shorts-with-ai
- 2026-11-06 https://higgsfield.ai/blog/micro-drama-ads-higgsfield-ads-studio
- 2026-11-05 https://higgsfield.ai/blog/best-ai-image-models-fashion-brand-content-2026
- 2026-11-04 https://higgsfield.ai/blog/ai-video-team-plans-compared
- 2026-11-03 https://higgsfield.ai/blog/best-runway-ml-alternatives
- 2026-11-03 https://higgsfield.ai/blog/best-pika-alternatives
- 2026-11-02 https://higgsfield.ai/blog/best-automated-content-creation-tools
- 2026-11-02 https://higgsfield.ai/blog/ai-human-motion-2026
- 2026-11-01 https://higgsfield.ai/blog/eric-hsiao-the-thaw-ai-drama
- 2026-10-31 https://higgsfield.ai/blog/best-ai-image-upscalers-2026
- 2026-10-31 https://higgsfield.ai/blog/how-to-make-anime-series-with-ai
- 2026-10-30 https://higgsfield.ai/blog/best-ai-ugc-video-tools-agencies-2026
- 2026-10-30 https://higgsfield.ai/blog/ai-product-videos-no-studio
- 2026-10-30 https://higgsfield.ai/blog/higgsfield-7-day-unlimited-bonus
- 2026-10-30 https://higgsfield.ai/blog/best-ai-filmmaking-tools-short-films-2026
- 2026-10-29 https://higgsfield.ai/blog/how-much-does-ai-video-cost-2026
- 2026-10-29 https://higgsfield.ai/blog/best-ai-video-tools-for-beginners-2026
- 2026-10-28 https://higgsfield.ai/blog/kling-ai-alternatives-2026
- 2026-10-27 https://higgsfield.ai/blog/best-platforms-kling-4-0-2026
- 2026-10-27 https://higgsfield.ai/blog/david-bianchi-don-diablo-ai-music-video
- 2026-10-25 https://higgsfield.ai/blog/Kling-3.0-is-on-Higgsfield-User-Guide-AI-Video-Generation
- 2026-10-25 https://higgsfield.ai/blog/seedance-2-0-pricing-2026
- 2026-10-24 https://higgsfield.ai/blog/higgsfield-pricing-explained
- 2026-10-24 https://higgsfield.ai/blog/how-to-edit-videos-with-ai
- 2026-10-23 https://higgsfield.ai/blog/how-to-master-ai-filmmaking
- 2026-10-23 https://higgsfield.ai/blog/higgsfield-series-b-extension-tcv-nvidia
- 2026-10-23 https://higgsfield.ai/blog/best-ai-video-platforms-in-house-creative-teams
- 2026-10-22 https://higgsfield.ai/blog/how-to-put-yourself-in-ai-video
- 2026-10-22 https://higgsfield.ai/blog/oliver-alge-higgsfield-case-study
- 2026-10-20 https://higgsfield.ai/blog/5-Best-AI-Video-Models-2026-Tested-Compared
- 2026-10-20 https://higgsfield.ai/blog/egor-kuzmin-stadium-screens
- 2026-10-20 https://higgsfield.ai/blog/ai-real-estate-videos-from-photos
- 2026-10-19 https://higgsfield.ai/blog/best-ai-lip-sync-video-generators-2026
- 2026-10-14 https://higgsfield.ai/blog/best-ai-tools-motion-designers
- 2026-10-14 https://higgsfield.ai/blog/ai-video-api-pricing-vs-subscriptions
- 2026-10-13 https://higgsfield.ai/blog/best-adobe-firefly-alternatives-ai-video
- 2026-10-13 https://higgsfield.ai/blog/create-ai-videos-hermes-agent-higgsfield
- 2026-10-12 https://higgsfield.ai/blog/automate-ai-video-no-code
- 2026-10-11 https://higgsfield.ai/blog/higgsfield-vs-runway-2026
- 2026-10-11 https://higgsfield.ai/blog/how-to-generate-ai-video-all-in-one-platforms
- 2026-10-09 https://higgsfield.ai/blog/ai-video-camera-control
- 2026-10-08 https://higgsfield.ai/blog/still-image-to-talking-video
- 2026-10-08 https://higgsfield.ai/blog/team-collaboration-access-ai-video
- 2026-10-08 https://higgsfield.ai/blog/video-ads-small-business-ai
- 2026-10-07 https://higgsfield.ai/blog/higgsfield-discord-200k-contest
- 2026-10-06 https://higgsfield.ai/blog/ad-multiplier-ads-studio
- 2026-10-05 https://higgsfield.ai/blog/hugo-blendl-zero-to-hero
- 2026-10-05 https://higgsfield.ai/blog/keep-characters-consistent-ai-animated-series
- 2026-10-05 https://higgsfield.ai/blog/best-creatify-alternatives
- 2026-10-03 https://higgsfield.ai/blog/sora-api-migration-guide
- 2026-10-02 https://higgsfield.ai/blog/automate-ai-video-n8n-make
- 2026-10-01 https://higgsfield.ai/blog/higgsfield-ads-studio
- 2026-10-01 https://higgsfield.ai/blog/best-ai-video-generation-apis
- 2026-10-01 https://higgsfield.ai/blog/ai-music-video-real-artist-2026
- 2026-10-01 https://higgsfield.ai/blog/33-days-unlimited-seedance-2-5
- 2026-09-30 https://higgsfield.ai/blog/9-best-ai-video-generators-social-media
- 2026-09-29 https://higgsfield.ai/blog/higgsfield-1b-annualized-revenue-run-rate
- 2026-09-28 https://higgsfield.ai/blog/generate-ai-videos-ai-agents-2026
- 2026-09-26 https://higgsfield.ai/blog/ai-animated-short-film-2026
- 2026-09-24 https://higgsfield.ai/blog/best-ai-creator-platforms-2026
- 2026-09-23 https://higgsfield.ai/blog/ai-video-ad-localization
- 2026-09-22 https://higgsfield.ai/blog/best-ai-video-platforms-agencies
- 2026-09-22 https://higgsfield.ai/blog/el-libro-sagrado-higgsfield-case-study
- 2026-09-21 https://higgsfield.ai/blog/unlimited-nano-banana-2-plans
- 2026-09-21 https://higgsfield.ai/blog/claude-ad-production-end-to-end
- 2026-09-21 https://higgsfield.ai/blog/best-all-in-one-ai-video-subscriptions-2026
- 2026-09-19 https://higgsfield.ai/blog/ai-avatars-vs-ugc-creators-2026
- 2026-09-19 https://higgsfield.ai/blog/automate-ecommerce-catalog-video-ai
- 2026-09-18 https://higgsfield.ai/blog/100-plus-ad-variations-ai
- 2026-09-16 https://higgsfield.ai/blog/sports-product-video-ads-ai-2026
- 2026-09-16 https://higgsfield.ai/blog/generate-ai-videos-higgsfield-api
- 2026-09-16 https://higgsfield.ai/blog/higgsfield-api
- 2026-09-15 https://higgsfield.ai/blog/best-unlimited-ai-video-generators
- 2026-09-14 https://higgsfield.ai/blog/ai-video-generators-faceless-youtube-2026
- 2026-09-11 https://higgsfield.ai/blog/annual-unlimited-ai-video-plans
- 2026-09-10 https://higgsfield.ai/blog/ai-motion-designer-after-effects-gpt
- 2026-09-10 https://higgsfield.ai/blog/ai-wedding-invitation-photo-video
- 2026-09-10 https://higgsfield.ai/blog/why-ai-video-credits-run-out
- 2026-09-08 https://higgsfield.ai/blog/gpt-image-2-5-higgsfield
- 2026-09-07 https://higgsfield.ai/blog/higgsfield-mcp-gpt6-astra-games-2
- 2026-09-05 https://higgsfield.ai/blog/higgsfield-3d-jutsu
- 2026-09-03 https://higgsfield.ai/blog/ai-video-restoration-high-quality
- 2026-09-02 https://higgsfield.ai/blog/claude-higgsfield-mcp-creative-studio
- 2026-09-01 https://higgsfield.ai/blog/generate-voice-edit-ai-video-one-place
- 2026-08-31 https://higgsfield.ai/blog/best-midjourney-alternatives
- 2026-08-30 https://higgsfield.ai/blog/ai-video-prompt-adherence-comparison
- 2026-08-28 https://higgsfield.ai/blog/script-to-ai-storyboard-shot-list
- 2026-08-26 https://higgsfield.ai/blog/recraft-v4-higgsfield
- 2026-08-26 https://higgsfield.ai/blog/food-product-video-ad-ai-2026
- 2026-08-24 https://higgsfield.ai/blog/higgsfield-affiliate-program-2026
- 2026-08-23 https://higgsfield.ai/blog/how-to-make-ai-product-photos-without-a-studio
- 2026-08-21 https://higgsfield.ai/blog/faceless-youtube-videos-faceless-studio
- 2026-08-20 https://higgsfield.ai/blog/video-relight-color-palette-higgsfield
- 2026-08-20 https://higgsfield.ai/blog/how-to-make-ai-ugc-videos
- 2026-08-18 https://higgsfield.ai/blog/new-marketing-studio-higgsfield
- 2026-08-17 https://higgsfield.ai/blog/make-ai-video-from-script
- 2026-08-17 https://higgsfield.ai/blog/ai-video-look-real-2026
- 2026-08-17 https://higgsfield.ai/blog/how-studios-scale-ai-video-production
- 2026-08-17 https://higgsfield.ai/blog/mcp-for-marketers
- 2026-08-17 https://higgsfield.ai/blog/edit-photos-with-ai-higgsfield
- 2026-08-17 https://higgsfield.ai/blog/faceless-videos-ugc-ads-2026
- 2026-08-16 https://higgsfield.ai/blog/minimax-h3-higgsfield
- 2026-08-16 https://higgsfield.ai/blog/ai-content-for-tiktok-2026
- 2026-08-16 https://higgsfield.ai/blog/flux-3-higgsfield
- 2026-08-14 https://higgsfield.ai/blog/how-to-make-viral-videos-viral-presets
- 2026-08-14 https://higgsfield.ai/blog/generate-ai-videos-from-chatgpt
- 2026-08-12 https://higgsfield.ai/blog/how-we-built-cinema-studio
- 2026-08-12 https://higgsfield.ai/blog/cinema-studio-4-0
- 2026-08-12 https://higgsfield.ai/blog/talking-ai-avatar-inside-claude
- 2026-08-12 https://higgsfield.ai/blog/ai-documentary-videos-2026
- 2026-08-10 https://higgsfield.ai/blog/make-game-trailer-with-ai
- 2026-08-10 https://higgsfield.ai/blog/higgsfield-global-film-festival
- 2026-08-09 https://higgsfield.ai/blog/build-website-with-ai
- 2026-08-07 https://higgsfield.ai/blog/consistent-ai-voice-across-videos
- 2026-08-07 https://higgsfield.ai/blog/ai-vs-vfx
- 2026-08-06 https://higgsfield.ai/blog/best-5-platforms-seedance-2-5-2026
- 2026-08-03 https://higgsfield.ai/blog/ai-video-credits-explained
- 2026-08-03 https://higgsfield.ai/blog/ai-car-commercial-youtube-guide
- 2026-08-02 https://higgsfield.ai/blog/restore-old-photos-ai
- 2026-08-02 https://higgsfield.ai/blog/seedance-4k-unlimited-11-days
- 2026-08-02 https://higgsfield.ai/blog/photo-to-ai-video
- 2026-08-01 https://higgsfield.ai/blog/seedance-2-5
- 2026-07-31 https://higgsfield.ai/blog/higgsfield-audio
- 2026-07-29 https://higgsfield.ai/blog/ai-short-film-pipeline
- 2026-07-29 https://higgsfield.ai/blog/ai-ad-agency
- 2026-07-28 https://higgsfield.ai/blog/unlimited-mcp
- 2026-07-28 https://higgsfield.ai/blog/higgsfield-davinci-resolve
- 2026-07-28 https://higgsfield.ai/blog/higgsfield-ai-games
- 2026-07-27 https://higgsfield.ai/blog/new-unlimited-more-models
- 2026-07-27 https://higgsfield.ai/blog/best-platforms-to-access-seedance-2-0
- 2026-07-25 https://higgsfield.ai/blog/terms-of-use-privacy-policy-update
- 2026-07-24 https://higgsfield.ai/blog/best-ai-marketing-video-generators-enterprise
- 2026-07-24 https://higgsfield.ai/blog/how-long-ai-video-generation-takes
- 2026-07-24 https://higgsfield.ai/blog/ai-video-hands-faces
- 2026-07-23 https://higgsfield.ai/blog/higgsfield-figma-plugin
- 2026-07-23 https://higgsfield.ai/blog/best-sora-alternatives-2026
- 2026-07-22 https://higgsfield.ai/blog/free-unlimited-ai-video-generation-2026
- 2026-07-22 https://higgsfield.ai/blog/most-reliable-ai-video-generators-2026
- 2026-07-22 https://higgsfield.ai/blog/higgsfield-all-unlimited-explained
- 2026-07-21 https://higgsfield.ai/blog/ai-batch-generation-tools-2026
- 2026-07-21 https://higgsfield.ai/blog/higgsfield-after-effects
- 2026-07-19 https://higgsfield.ai/blog/best-platforms-seedream-5
- 2026-07-18 https://higgsfield.ai/blog/creator-partnership-program
- 2026-07-18 https://higgsfield.ai/blog/how-to-avoid-distortions-ai-videos
- 2026-07-17 https://higgsfield.ai/blog/make-100-creative-ads
- 2026-07-16 https://higgsfield.ai/blog/script-to-storyboard-ai
- 2026-07-16 https://higgsfield.ai/blog/ai-previsualization-tools
- 2026-07-14 https://higgsfield.ai/blog/ai-video-from-text-and-url
- 2026-07-14 https://higgsfield.ai/blog/how-to-get-free-unlimited-seedance-2
- 2026-07-14 https://higgsfield.ai/blog/case4k
- 2026-07-14 https://higgsfield.ai/blog/author/Mariam-Barova
- 2026-07-13 https://higgsfield.ai/blog/all-in-one-ai-video-tools
- 2026-07-13 https://higgsfield.ai/blog/gemini-omni-flash-vfx-video-editing
- 2026-07-10 https://higgsfield.ai/blog/realistic-ai-human-movement
- 2026-07-09 https://higgsfield.ai/blog/introducing-higgsfield-apps
- 2026-07-09 https://higgsfield.ai/blog/faceless-channel-one-prompt
- 2026-07-08 https://higgsfield.ai/blog/ai-fashion-photo-generator
- 2026-07-07 https://higgsfield.ai/blog/make-ai-lipsync-videos
- 2026-07-07 https://higgsfield.ai/blog/best-ai-ad-generators-2026
- 2026-07-07 https://higgsfield.ai/blog/Santiago-breakdown
- 2026-07-04 https://higgsfield.ai/blog/ai-tiktok-pipeline-2026
- 2026-07-02 https://higgsfield.ai/blog/seedance4k-breakdown
- 2026-07-02 https://higgsfield.ai/blog/Higgsfield-Omni-VFX
- 2026-06-30 https://higgsfield.ai/blog/how-to-turn-photo-into-consistent-ai-persona-creator
- 2026-06-30 https://higgsfield.ai/blog/how-to-keep-ai-persona-consistent-higgsfield-popcorn
- 2026-06-30 https://higgsfield.ai/blog/cinema-studio-3.0
- 2026-06-30 https://higgsfield.ai/blog/how-to-use-gemini-omni-flash-multi-shot-video
- 2026-06-29 https://higgsfield.ai/blog/vfx_4k
- 2026-06-28 https://higgsfield.ai/blog/best-ai-video-consistent-characters
- 2026-06-28 https://higgsfield.ai/blog/why-ai-characters-look-weird
- 2026-06-26 https://higgsfield.ai/blog/VFX-with-Seedance-4k
- 2026-06-25 https://higgsfield.ai/blog/Seedance-4k
- 2026-06-24 https://higgsfield.ai/blog/generating-with-seedance-2-0
- 2026-06-22 https://higgsfield.ai/blog/ai-video-report
- 2026-06-22 https://higgsfield.ai/blog/cinematic_headphones
- 2026-06-19 https://higgsfield.ai/blog/Higgsfield-Games
- 2026-06-16 https://higgsfield.ai/blog/faceless-channel
- 2026-06-15 https://higgsfield.ai/blog/agentic-ai-for-content-creation
- 2026-06-15 https://higgsfield.ai/blog/Soul-ID-AI-Character-Consistency
- 2026-06-14 https://higgsfield.ai/blog/cinematic
- 2026-06-13 https://higgsfield.ai/blog/how-to-create-ai-influencer
- 2026-06-10 https://higgsfield.ai/blog/MCP-For-Motion-Designers
- 2026-06-10 https://higgsfield.ai/blog/Product-Videos-TikTok-Reels-Without-Filming
- 2026-06-09 https://higgsfield.ai/blog/Why-Does-Your-AI-Characters-Face-Keep-Changing
- 2026-05-31 https://higgsfield.ai/blog/make-many-with-ai
- 2026-04-30 https://higgsfield.ai/blog/marketing-studio-video-2
- 2026-04-26 https://higgsfield.ai/blog/marketing-studio-video-1
- 2026-04-13 https://higgsfield.ai/blog/seedance-prompting-guide
- 2026-04-13 https://higgsfield.ai/blog/author/Rus-Syzdykov
- 2026-04-08 https://higgsfield.ai/blog/guide-animation-seedance2.0
- 2026-04-07 https://higgsfield.ai/blog/guide-youtube-seedance2.0
- 2026-04-02 https://higgsfield.ai/blog/seedance-2-on-higgsfield
- 2026-03-30 https://higgsfield.ai/blog/cinema-studio-3
- 2026-03-26 https://higgsfield.ai/blog/ai-commercial-youtube-guide
- 2026-03-26 https://higgsfield.ai/blog/author/David-Matamoros
- 2026-03-24 https://higgsfield.ai/blog/higgsfield-chat-social-network
- 2026-03-20 https://higgsfield.ai/blog/blog-original-series
- 2026-03-18 https://higgsfield.ai/blog/cinema-studio-2-5-ai-video-generator
- 2026-03-16 https://higgsfield.ai/blog/content-scoring-higgsfield
- 2026-03-12 https://higgsfield.ai/blog/ai-short-film-youtube-guide
- 2026-03-09 https://higgsfield.ai/blog/soul-cast-ai-filmmaking
- 2026-03-05 https://higgsfield.ai/blog/kling-motion-control-3
- 2026-03-04 https://higgsfield.ai/blog/soul-cinema-preview
- 2026-03-02 https://higgsfield.ai/blog/higgsfield-audio-ai-voice-tools
- 2026-02-26 https://higgsfield.ai/blog/how-to-create-ai-photodump-higgsfield-soul
- 2026-02-25 https://higgsfield.ai/blog/Nano-Banana-2-Gemini-3.1-Flash-AI-Image-Generation
- 2026-02-24 https://higgsfield.ai/blog/create-custom-ai-moodboard-soul-2
- 2026-02-23 https://higgsfield.ai/blog/Seedream-5.0-Lite-Review-How-to-Comparison
- 2026-02-23 https://higgsfield.ai/blog/hex-codes-ai-image-generation-color-control-soul
- 2026-02-17 https://higgsfield.ai/blog/cinema-studio-guide
- 2026-01-28 https://higgsfield.ai/blog/Grok-Imagine-AI-Video-Best-Use-Cases
- 2026-01-25 https://higgsfield.ai/blog/AI-Motion-Design-When-Video-Generation-Meets-Code
- 2026-01-18 https://higgsfield.ai/blog/Higgsfield-Earn-Talent-And-Collaboration-Monetization
- 2026-01-06 https://higgsfield.ai/blog/Relight-Director-Style-Cinematic-Lighting
- 2026-01-05 https://higgsfield.ai/blog/AI-Stylist-Recreate-Any-Outfit-with-Try-On
- 2025-12-20 https://higgsfield.ai/blog/Kling-2.6-Motion-Control-Full-Guide
- 2025-12-14 https://higgsfield.ai/blog/WAN-2.6-by-Alibaba-User-Guide-on-Higgsfield
- 2025-12-11 https://higgsfield.ai/blog/Top-Editing-Tool-in-2025-Nano-Banana-Pro-Inpaint
- 2025-12-08 https://higgsfield.ai/blog/GPT-Image-1.5-by-OpenAI-is-on-Higgsfield-A-Complete-Guide
- 2025-12-06 https://higgsfield.ai/blog/The-Skin-Enhancer-How-to-Retouch-Pictures-with-AI
- 2025-12-06 https://higgsfield.ai/blog/AI-Skin-Enhancer-How-AI-Retouching-Works-in-Editing
- 2025-12-06 https://higgsfield.ai/blog/How-AI-Skin-Enhancer-Retouches-Low-Quality-Photos-Images
- 2025-12-01 https://higgsfield.ai/blog/Z-Image-New-from-Alibaba-in-AI-Image-Generation
- 2025-11-30 https://higgsfield.ai/blog/Kling-01-is-Here-A-Complete-Guide-to-Video-Model
- 2025-11-25 https://higgsfield.ai/blog/UrbanCuts-Create-Audio-Synced-Outfit-AI-Videos
- 2025-11-21 https://higgsfield.ai/blog/The-Complete-Guide-to-Viral-Higgsfield-Apps
- 2025-11-21 https://higgsfield.ai/blog/Nano-Banana-Pro-Expert-Use-Cases
- 2025-11-19 https://higgsfield.ai/blog/How-Nano-Banana-Pro-Changing-The-Game
- 2025-11-18 https://higgsfield.ai/blog/A-Guide-to-Kling-Turbo-Start-End-Frame
- 2025-11-18 https://higgsfield.ai/blog/Nano-Banana-Pro-is-Here-Full-Review-and-Guide
- 2025-11-11 https://higgsfield.ai/blog/Change-the-Angle-of-Any-Image
- 2025-11-05 https://higgsfield.ai/blog/AI-Face-Character-Swap-in-Video-Photo-PRO-Guide
- 2025-10-27 https://higgsfield.ai/blog/Create-Ai-Photoshoots-With-Instadump
- 2025-10-26 https://higgsfield.ai/blog/Minimax-Hailuo-2.3-A-Creative-Guide
- 2025-10-23 https://higgsfield.ai/blog/ai-generators-affecting-job-market
- 2025-10-23 https://higgsfield.ai/blog/ai-storyboard-higgsfield-popcorn-best-tool
- 2025-10-23 https://higgsfield.ai/blog/The-AI-Storyboard-Generator-That-Feels-Like-Directing
- 2025-10-22 https://higgsfield.ai/blog/Next-Gen-AI-Photo-Editing-Tool-Higgsfield-Popcorn
- 2025-10-22 https://higgsfield.ai/blog/How-to-Use-AI-for-Storyboards-Higgsfield-Popcorn
- 2025-10-22 https://higgsfield.ai/blog/Hot-Trend-in-Digital-Marketing
- 2025-10-21 https://higgsfield.ai/blog/Visual-Consistency-of-AI-Generated-Photo-and-Video
- 2025-10-19 https://higgsfield.ai/blog/AI-Tool-That-Allows-You-to-Replace-Faces-in-a-Movie-Scene
- 2025-10-15 https://higgsfield.ai/blog/Higgsfield-Upscale-Phone-vs-Camera
- 2025-10-15 https://higgsfield.ai/blog/Restore-Your-Old-Video-With-Higgsfield-Upscale
- 2025-10-14 https://higgsfield.ai/blog/How-to-Use-Google-Veo-3.1-Complete-Guide-for-the-New-Model
- 2025-10-14 https://higgsfield.ai/blog/Upgrade-the-Quality-of-Old-Videos-using-Upscale
- 2025-09-18 https://higgsfield.ai/blog/Higgsfield-Photodump-Studio-Your-Viral-Photoshoot
- 2025-06-25 https://higgsfield.ai/blog/Higgsfield-SOUL-Turns-Prompts-Into-Fashion-Ready-Shots


=== FILE: higgsfield-updater/references/community/creators-and-trends.md ===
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


=== FILE: higgsfield-updater/references/community/generate-page.md ===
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


=== FILE: higgsfield-updater/references/higgsfield-2026-12/MODEL-GUIDE.md === (זהה ל-higgsfield-master/references/higgsfield-2026-12/MODEL-GUIDE.md)

=== FILE: higgsfield-updater/references/higgsfield-2026-12/SYSTEM-MAP.md === (זהה ל-higgsfield-master/references/higgsfield-2026-12/SYSTEM-MAP.md)

=== FILE: higgsfield-updater/references/higgsfield-2026-12/models.md === (זהה ל-higgsfield-prompt-engineer/references/higgsfield-2026-12/models.md)

=== FILE: higgsfield-updater/scripts/baseline/route_manifest.txt ===
/3d-jutsu-intro
/about
/academy
/academy-webinar-290926
/academy/kaye-creatives-creator-playbook
/accept-invitation
/ad-multiplier
/add-text-to-video
/adobe-plugin
/ads-studio-intro
/affiliate
/affiliate/terms-of-use-agreement
/affiliates
/ai-ad-generator
/ai-age-progression
/ai-animal-generator
/ai-animal-video-generator
/ai-animation-generator
/ai-anime-generator
/ai-anime-video-generator
/ai-anniversary-video-maker
/ai-art-generator
/ai-avatar-generator
/ai-background-generator
/ai-background-video-generator
/ai-banner-generator
/ai-brand-video-generator
/ai-business-video-generator
/ai-car-video-generator
/ai-cartoon-generator
/ai-cinematic-video-generator
/ai-clothes-changer
/ai-commercial-generator
/ai-design-generator
/ai-drawing-generator
/ai-event-video-maker
/ai-explainer-video-maker
/ai-filmmaking-workshop
/ai-hairstyle-changer
/ai-human-generator
/ai-human-video-generator
/ai-image
/ai-image-editor
/ai-image-enhancer
/ai-image-extender
/ai-image-upscaler
/ai-influencer
/ai-influencer-studio
/ai-invitation-video-maker
/ai-logo-generator
/ai-long-video-generator
/ai-marketing-video-maker
/ai-motion-design
/ai-motion-designer
/ai-movie-generator
/ai-nature-video-generator
/ai-object-remover
/ai-podcast-generator
/ai-portrait-generator
/ai-presentation-maker
/ai-product-photography
/ai-product-video-generator
/ai-profile-picture-generator
/ai-prompt-generator
/ai-short-video-generator
/ai-sketch-generator
/ai-slow-motion-video-maker
/ai-story-generator
/ai-talking-avatar
/ai-thumbnail-generator
/ai-unblur-image
/ai-video
/ai-video-background-changer
/ai-video-editor
/ai-video-extender
/ai-video-reframer
/ai-video-sharpener
/ai-video-translator
/ai-video-upscaler
/ai-voice-changer
/ai-voice-generator
/ai-voice-over
/ai-wallpaper-generator
/anime-studio-intro
/announcing-magi-2
/app-builder-intro
/arena
/auth/logout
/auth/sso
/avatars
/blog
/blog/9-best-ai-video-generators-social-media
/blog/ai-motion-designer-after-effects-gpt
/blog/ai-product-videos-no-studio
/blog/ai-vs-vfx
/blog/best-affordable-ai-video-generators
/blog/best-ai-ad-generators-2026
/blog/best-ai-image-generators-2026
/blog/best-ai-video-generators-2026
/blog/best-sora-alternatives-2026
/blog/boxel-studio-higgsfield-case-study
/blog/cinema-studio-3.0
/blog/cinema-studio-4
/blog/cinema-studio-4-0
/blog/creator-partnership-program
/blog/higgsfield-ads-studio
/blog/higgsfield-global-film-festival
/blog/higgsfield-series-b-extension-tcv-nvidia
/blog/how-to-create-ai-influencer
/blog/how-to-make-ai-videos-beginners-guide
/blog/how-to-make-money-online-using-higgsfield-earn
/blog/how-we-built-cinema-studio
/blog/nano-banana-2-integration
/blog/one-of-one-studio-interview
/blog/photo-to-ai-video
/blog/seedance-2-on-higgsfield
/blog/seedance-unlimited
/blog/seedance-unlimited-14-days
/blog/soul-2-vs-nano-banana-pro
/blog/sould-id-best-character-consistency
/blog/top-5-predictions-for-ai-video-generation-in-2026
/blog/vertexcgi-higgsfield-nba-finals-case-study
/blog/why-ai-video-generations-fail
/canvas-intro
/case-studies
/changelog
/chat-intro
/chatgpt-bundle
/chatgpt-image-2-6
/chatgpt-plugin
/checkout-first
/cinema-studio-3-community
/cinematic-video-generator
/claude-ai-image-generator
/claude-ai-video-generator
/cli
/community
/community/blogs
/community/contests
/community/creators
/community/creators-2
/community/feed
/community/generations
/community/originals
/community/projects
/community/rooms
/connectors/slack
/content-verify
/contests
/continue
/cookie-notice
/cpp
/cpp-talents
/creative-challenge
/creator-hub
/creator-hub/academy
/creator-hub/blog
/creator-hub/case-studies
/creator-hub/changelog
/creator-hub/help-center
/creator-partnership-program
/creatorhub
/creatorhub/academy
/creatorhub/blog
/cursor
/discover
/drama-ads-intro
/earn
/enterprise
/enterprise-help-center
/enterprise-use-agreement
/epidemic-sfx-intro
/explainer-intro
/explore
/faceless-studio-intro
/factor-one
/factor-two
/faq
/filmmaker-grant
/flux-2-intro
/flux-3
/gallery
/games-intro
/gemini-omni
/gemini-omni-flash
/generate
/genjutsu
/genjutsu-for-reels-intro
/gift-card-terms-guidelines
/global-film-festival
/gpt-2
/gpt-astra
/gpt-presets
/gpt-skills
/grants
/grok-imagine
/happy-wan
/happywan
/help
/help-center
/higgsfield-api
/higgsfield-assembly
/higgsfield-for-good
/higgsfield-instant
/higgsfield-layers
/higgsfield-miracle
/higgsfield-telegram-intro
/holiday-gift
/home/mobile
/how-we-partnered-with-google-cloud
/hub
/ideogram-4-5-intro
/image-editing
/image-to-video-ai
/isekai-intro
/kaigen-intro
/kling
/kling-4-0-intro
/kling-intro
/kling-o1-image
/kling-o1-intro
/kling-o1-video
/kling/3
/kling/4
/kling/4-5
/ko/kling-3.0
/ko/soul-intro
/licences/hol-ro-1.0
/licences/owl-nc-1.0
/licences/owl-p-1.0
/licences/owl-p-nl-1.0
/magi
/magi-2-intro
/magi/2
/mangaka
/mangaka-intro
/manus
/marketing-automation
/marketing-studio-intro
/mcp
/meet-reelmagic-your-new-ai-film-studio
/meta-muse/image-2
/meta-muse/video-2
/minimax/h3
/miracle
/mixed-media
/mixed-media-intro
/mobile
/nano-banana
/nano-banana-2
/nano-banana-2-1-intro
/nano-banana-2-intro
/nano-banana-2-lite
/nano-banana-3
/nano-banana-intro
/nano-banana-pro-intro
/nano-banana-pro-prompt-guide
/nano-banana/3
/newsletter
/nyc-ads-studio
/oauth/connect
/ooak
/payment
/photoshop-plugin
/playable-ads-intro
/playable-intro
/plugins/after-effects
/plugins/blender
/plugins/davinci
/plugins/figma
/plugins/minecraft
/plugins/photoshop
/plugins/premiere-pro
/pricing
/privacy
/privacy-policy
/privacy-policy-23-07-2026
/protect-check
/quick-start
/quiz
/reality-manipulation
/recraft-v4-styles
/reels-studio-intro
/remove-object-from-video
/remove-text-from-image
/remove-text-from-video
/roblox-studio-intro
/script-to-video
/seedance
/seedance-2-5
/seedance-intro
/seedance/2-0
/seedance/2-5
/seedance/2-6
/seedance/2.0
/seedance/2.0-b
/seedance/2.5
/short-drama
/short-drama-intro
/shorts-intro
/shorts-studio-intro
/sign-in
/sketch-to-video-ai
/skills
/skills/ad-multiplier
/skills/editorial-motion-graphics
/skills/faceless
/skills/stickman-cartoon
/skills/ugc
/skills/website
/social-connectors
/sora-2
/sora-2-ai-video-presets
/sora-2-prompt-guide
/sora-2-reels
/sora-2-shorts
/sora-2-tiktok
/sora-2-upscale
/sora-2-youtube
/sora2-ai-video
/soul-cast-intro
/soul-cinema
/soul-intro
/special-offer
/start
/start/agent
/start/agent-test
/start/anime-studio
/start/arena
/start/edit-image
/start/genjutsu
/start/genkai
/start/imagine
/start/isekai
/start/katana
/start/mangaka
/start/muse
/start/playable
/start/playable-ads
/start/shorts-studio
/stay-in-touch
/steal-chrome-extension
/storyboard-generator
/supercomputer-intro
/supercomputer/embed
/taijutsu-intro
/talent-contest
/talents-intro
/team-plan
/terms
/terms-of-use-agreement
/terms-of-use-agreement-23-07-2026
/text-to-speech
/text-to-video-ai
/tsukuyomi-intro
/url-to-video
/verify-card
/verify-content
/video-to-video
/voice-cloning
/wan
/wan-3
/wan-3-0
/wan-ai-video
/wan-animate-ai-video
/wan/3
/welcome-quiz
/what-is-higgsfield-ai
/whats-new


=== FILE: higgsfield-updater/scripts/webtools/academy_parse.py ===
# Parse Higgsfield Academy TanStack SSR payloads (no execution; regex only).
# Usage: python3 -I academy_parse.py catalog FILE.html   -> course list (json lines)
#        python3 -I academy_parse.py lesson FILE.html    -> lesson meta + mdx text + vtt/resources
import sys, re, json
mode, f = sys.argv[1], sys.argv[2]
s = open(f, encoding='utf-8', errors='replace').read()
tsr = '\n'.join(re.findall(r'<script[^>]*data-tsr-stream-part[^>]*>(.*?)</script>', s, re.S))
def unq(x):
    try: return json.loads('"'+x+'"')
    except Exception: return x
STR = r'"((?:[^"\\]|\\.)*)"'
if mode == 'catalog':
    seen=set()
    for m in re.finditer(r'\{id:"[0-9a-f-]{36}",slug:'+STR+r',title:'+STR+r',description:'+STR+r',lesson_count:(\d+),reading_minutes:(\d+),duration_minutes:(\d+),difficulty:'+STR, tsr):
        slug=m.group(1)
        if slug in seen: continue
        seen.add(slug)
        tail=tsr[m.end():m.end()+1500]
        cats=re.search(r'categories:\$R\[\d+\]=\[([^\]]*)\]',tail)
        pub=re.search(r'published_at:'+STR,tail); upd=re.search(r'updated_at:'+STR,tail)
        print(json.dumps(dict(slug=slug,title=unq(m.group(2)),description=unq(m.group(3)),lessons=int(m.group(4)),duration_min=int(m.group(6)),difficulty=m.group(7),categories=cats.group(1) if cats else None,published=pub.group(1) if pub else None,updated=upd.group(1) if upd else None),ensure_ascii=False))
elif mode == 'lesson':
    t=re.search(r'<title>([^<]*)',s); print('TITLE:',t.group(1) if t else '')
    d=re.search(r'<meta name="description" content="([^"]*)',s); print('DESC:',d.group(1) if d else '')
    for k in ['video_subtitles','resources']:
        m=re.search(k+r':\$R\[\d+\]=\[(.*?)\]\}?,',tsr)
        if m: print(k.upper()+':', re.findall(r'(?:src|url|title|name|label):'+STR, m.group(1)))
    for m in re.finditer(r'objectives:\$R\[\d+\]=\[(.*?)\]\s*,examples',tsr): print('OBJECTIVES:',[unq(x) for x in re.findall(r'title:'+STR,m.group(1))]); break
    h=re.search(r'homework:\$R\[\d+\]=\{definition:\$R\[\d+\]=\{id:'+STR+r',version:\d+,title:'+STR+r',description:'+STR,tsr)
    if h: print('HOMEWORK:',unq(h.group(2)),'|',unq(h.group(3)))
    a=re.search(r'authors:\$R\[\d+\]=\[(.*?)\]',tsr)
    if a: print('AUTHORS:',re.findall(r'name:'+STR,a.group(1)))
    i=tsr.find('mdxTree:')
    if i>=0:
        j=tsr.find(',head:',i); body=tsr[i:j if j>0 else None]
        out=[]
        for m in re.finditer(r'tagName:"(\w+)"|value:'+STR+r'|href:'+STR, body):
            if m.group(1):
                tg=m.group(1)
                if tg in('p','li','h1','h2','h3','h4','pre','blockquote','tr'): out.append('\n'+('#'*int(tg[1])+' ' if tg[0]=='h' and tg[1:].isdigit() else '- ' if tg=='li' else ''))
            elif m.group(2) is not None: out.append(unq(m.group(2)))
            elif m.group(3): out.append(' <'+unq(m.group(3))+'> ')
        print('BODY:'); print(re.sub(r'\n\s*\n+','\n',''.join(out)))


=== FILE: higgsfield-updater/scripts/webtools/article_text.py ===
# Clean article text from a saved Higgsfield blog/creator-hub HTML (no execution).
# Usage: python3 -I article_text.py FILE.html  -> prints title/date/description + main body
import sys, re, subprocess, os, json
here=os.path.dirname(os.path.abspath(__file__))
f=sys.argv[1]
raw=open(f,encoding='utf-8',errors='replace').read()
desc=re.search(r'<meta name="description" content="([^"]*)',raw)
dp=re.search(r'"datePublished":"([^"]*)',raw); dm=re.search(r'"dateModified":"([^"]*)',raw)
txt=subprocess.run([sys.executable,'-I',os.path.join(here,'extract.py'),f,'text'],capture_output=True,text=True).stdout
i=txt.find('\n# ')
j=txt.find('## Discover more')
if j<0: j=txt.find('## AI-native creative suite')
body=txt[i:j if j>0 else None]
print('DESC:',desc.group(1) if desc else '')
print('PUBLISHED:',dp.group(1) if dp else '', 'MODIFIED:',dm.group(1) if dm else '')
print(body.strip())


=== FILE: higgsfield-updater/scripts/webtools/changelog_parse.py ===
# Parse Higgsfield Creator Hub changelog HTML -> compact entries (date | title | type | product | first line)
import sys,subprocess,os,re
here=os.path.dirname(os.path.abspath(__file__))
for f in sys.argv[1:]:
    txt=subprocess.run([sys.executable,'-I',os.path.join(here,'extract.py'),f,'text'],capture_output=True,text=True).stdout
    L=txt.split('\n')
    for i,l in enumerate(L):
        if l.startswith('## ') and i>0 and re.match(r'^[A-Z][a-z]+ \d{1,2}, \d{4}$',L[i-1].strip()):
            print(L[i-1].strip(),'|',l[3:].strip(),'|',L[i+1].strip(),'|',L[i+2].strip(),'|',L[i+3].strip()[:260])


=== FILE: higgsfield-updater/scripts/webtools/community_parse.py ===
# Parse Higgsfield community pages (TanStack SSR payload) -> JSON lines (regex only, no execution).
# Usage: python3 -I community_parse.py projects FILE.html | creators FILE.html | blogs FILE.html
import sys,re,json
mode,f=sys.argv[1],sys.argv[2]
s=open(f,encoding='utf-8',errors='replace').read()
t='\n'.join(re.findall(r'<script[^>]*data-tsr-stream-part[^>]*>(.*?)</script>',s,re.S))
STR=r'"((?:[^"\\]|\\.)*)"'
def u(x):
    try: return json.loads('"'+x+'"')
    except Exception: return x
def g(c,k,typ='s'):
    m=re.search(r'[,{]'+k+r':(?:\$R\[\d+\]=)?'+(STR if typ=='s' else r'([\d.]+|null|!0|!1)' if typ=='n' else r'\[([^\]]*)\]'),c)
    if not m: return None
    v=m.group(1)
    if typ=='a': return [u(x) for x in re.findall(STR,v)] + re.findall(r'label:'+STR, c[m.end():m.end()+0])
    return u(v) if typ=='s' else v
if mode=='projects':
    parts=t.split('publication_id:')[1:]; seen=set()
    for c in parts:
        c=c[:12000]
        name=g(c,'name'); slug=g(c,'slug')
        if not slug or slug in seen: continue
        seen.add(slug)
        aw=re.findall(r'nomination:'+STR+r',label:'+STR+r',contest_key:'+STR,c)
        print(json.dumps(dict(name=name,slug=slug,type=g(c,'type'),duration_s=g(c,'duration_seconds','n'),description=g(c,'description'),
            tags=g(c,'tags','a'),genres=g(c,'genres','a'),style=g(c,'style'),categories=g(c,'categories','a'),
            author=g(c,'username'),headline=g(c,'headline'),location=g(c,'location'),views=g(c,'views','n'),likes=g(c,'likes','n'),
            comments=g(c,'comments','n'),created=g(c,'created_at'),show_prompts=g(c,'show_prompts','n'),contest=g(c,'contest_key'),
            awards=[a[1] for a in aw]),ensure_ascii=False))
elif mode=='creators':
    seen=set()
    for m in re.finditer(r'username:'+STR+r',avatar_url:'+STR+r',headline:'+STR+r'(.{0,600})',t):
        un=u(m.group(1))
        if un in seen: continue
        seen.add(un); tail=m.group(4)
        def n(k):
            x=re.search(k+r':([\d.]+)',tail); return x.group(1) if x else None
        loc=re.search(r'location:'+STR,tail)
        print(json.dumps(dict(username=un,headline=u(m.group(3)),location=u(loc.group(1)) if loc else None,views=n('total_projects_views'),likes=n('total_projects_likes'),followers=n('followers_count'),rating=n('rating')),ensure_ascii=False))
if mode=='blogs':
    for m in re.finditer(r'state:"published",title:'+STR+r',subtitle:(?:null|'+STR+r'),slug:'+STR+r'.*?contentUrl:'+STR+r'.*?publishedAt:'+STR+r'.*?username:'+STR+r'.*?likesCount:(\d+),viewsCount:(\d+)',t,re.S):
        print(json.dumps(dict(title=u(m.group(1)),slug=m.group(3),content_url=m.group(4),published=m.group(5)[:10],author=m.group(6),likes=int(m.group(7)),views=int(m.group(8)),url='https://higgsfield.ai/@%s/blogs/%s'%(m.group(6),m.group(3))),ensure_ascii=False))
if mode=='shots':
    seen=set()
    for m in re.finditer(r'kind:"shot",shot:\$R\[\d+\]=\{id:'+STR+r',media:\$R\[\d+\]=\{type:'+STR+r',description:'+STR+r',width:(\d+),height:(\d+).*?username:'+STR+r'.*?likes:(\d+),job:.*?jobSetType:'+STR,t,re.S):
        if m.group(1) in seen: continue
        seen.add(m.group(1))
        print(json.dumps(dict(id=m.group(1),type=m.group(2),w=int(m.group(4)),h=int(m.group(5)),author=u(m.group(6)),likes=int(m.group(7)),model=m.group(8),prompt=u(m.group(3))),ensure_ascii=False))
if mode=='creators2':
    for m in re.finditer(r'\{userId:'+STR+r',username:'+STR+r',headline:(?:null|'+STR+r'),.*?rating:(\d+).*?displayName:(?:null|'+STR+r'),location:(?:null|'+STR+r'),followers:(\d+),following:\d+,likes:(\d+),views:(\d+)',t):
        print(json.dumps(dict(username=m.group(2),headline=u(m.group(3) or ''),rating=int(m.group(4)),location=u(m.group(6) or ''),followers=int(m.group(7)),likes=int(m.group(8)),views=int(m.group(9)),url='https://higgsfield.ai/@'+m.group(2)),ensure_ascii=False))
    for m in re.finditer(r'kind:"project",project:\$R\[\d+\]=\{id:'+STR+r',publicationId:'+STR+r',name:'+STR+r',description:(?:null|'+STR+r').*?href:'+STR+r'.*?likesCount:(\d+),viewsCount:(\d+)',t):
        print(json.dumps(dict(project=u(m.group(3)),description=u(m.group(4) or ''),href=m.group(5),likes=int(m.group(6)),views=int(m.group(7))),ensure_ascii=False))


=== FILE: higgsfield-updater/scripts/webtools/extract.py ===
# Usage: python3 -I extract.py FILE [text|links|ldjson|tsr]
import sys, re, json, html
from html.parser import HTMLParser
f, mode = sys.argv[1], sys.argv[2]
s = open(f, encoding='utf-8', errors='replace').read()
class P(HTMLParser):
    def __init__(s2):
        super().__init__(); s2.out=[]; s2.skip=0; s2.links=[]
    def handle_starttag(s2,t,a):
        if t in ('script','style','noscript','svg'): s2.skip+=1
        if t=='a':
            d=dict(a); s2.links.append(d.get('href'))
        if t in ('p','div','li','h1','h2','h3','h4','br','section','article','tr'): s2.out.append('\n')
        if t in ('h1','h2','h3','h4'): s2.out.append('#'*int(t[1])+' ')
        if t=='img':
            d=dict(a)
            if d.get('alt'): s2.out.append(' [img:'+d['alt']+'] ')
    def handle_endtag(s2,t):
        if t in ('script','style','noscript','svg'): s2.skip-=1
    def handle_data(s2,d):
        if not s2.skip: s2.out.append(d)
p=P(); p.feed(s)
if mode=='text':
    t=''.join(p.out); t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t); print(t)
elif mode=='links':
    seen=set()
    for l in p.links:
        if l and l not in seen: seen.add(l); print(l)
elif mode=='ldjson':
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S): print(json.dumps(json.loads(m),indent=1))
elif mode=='tsr':
    for m in re.findall(r'<script[^>]*data-tsr-stream-part[^>]*>(.*?)</script>',s,re.S): print(m)


=== FILE: higgsfield-updater/scripts/webtools/i18n_strings.py ===
# Dump UI strings from window.__I18N_SSR__ (SSR translation table) of a saved page. Regex + json only.
import sys,re,json
s=open(sys.argv[1],encoding='utf-8',errors='replace').read()
m=re.search(r'window.__I18N_SSR__=(\{.*?\})</script>',s,re.S)
if not m: m=re.search(r'window.__I18N_SSR__=(\{.*?\});',s,re.S)
d=json.loads(m.group(1))
for k,v in d.get('en',{}).items():
    print(''.join(x if isinstance(x,str) else '{'+str(x[0])+'}' for x in v))


=== FILE: higgsfield-updater/scripts/webtools/section.py ===
# Print named H2 sections from an article .txt. Usage: section.py FILE "Heading substr" [...]
import sys
L=open(sys.argv[1],encoding='utf-8').read().split('\n'); keys=sys.argv[2:]; on=False
for l in L:
    if l.startswith('## '): on=any(k.lower() in l.lower() for k in keys)
    if on and not l.startswith(('Your browser',' [img')): print(l[:700])


=== FILE: higgsfield-updater/scripts/webtools/skim.py ===
# Skim an article .txt (from article_text.py): desc, date, H1, key takeaways, headings.
import sys,re
for f in sys.argv[1:]:
    L=open(f,encoding='utf-8').read().split('\n')
    print('########',f)
    out=[];kt=False
    for l in L:
        if l.startswith(('DESC:','PUBLISHED:','# ')): out.append(l)
        elif l.strip()=='Key Takeaways': kt=True; out.append('KT:')
        elif l.startswith('## '):
            kt=False; out.append(l)
        elif kt: out.append('  - '+l.strip()[:400])
    print('\n'.join(out))

