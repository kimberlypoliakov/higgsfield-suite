# Course Notes: Automate a Faceless Niche Channel (Higgsfield Academy)

Our own technique notes written after studying the course; no prompts are copied from it. For the course itself see higgsfield.ai/academy.

**Course:** `automate-faceless-niche` — 11 lessons. Host: Adil, a real faceless-channel creator (YouTube silver play button at 100K subs, closing in on 300K, all on the faceless ten-minute explainer format). The course's central claim: the system that used to require a whole production team working for days per episode can now be run end to end by one person from a single Claude chat.

**Premise:** Three real YouTube channels keep posting the same style of video — faceless, 10-minute explainers — and keep pulling millions of views. It's a repeatable system, not luck. The course tests whether a single prompt can run that entire system and get the same results.

---

## 1. THE PIPELINE ORDER

The whole course runs from ONE Claude conversation, with Higgsfield connected via MCP and a dedicated "faceless explainer" skill installed. Exact ordered workflow:

1. **Setup (once):** Connect the Higgsfield MCP to Claude + install the skill.
2. **Topic selection:** One question to Claude; the skill does live web research and picks a niche/topic.
3. **Script:** The skill writes a retention-first, monetization-safe script (plus the visual prompts as a separate layer).
4. **Video generation:** One more message renders the full 10-minute video (~100 scenes, one consistent style) through Higgsfield.
5. **Localization:** One prompt regenerates the entire finished video in a second language (Spanish in the demo).
6. **Voice clone:** On higgsfield.ai (Audio → Voice Presets), clone your own voice once; use it as the narration preset for any future render.
7. **Packaging:** Ask the same chat for titles + thumbnails; it returns 3 title options paired with 3 thumbnails.
8. **Shorts:** One prompt sends the long video into Shorts Studio → ~20 finished shorts (cut, captioned, ready to post).
9. **30-day plan:** One prompt produces a full month's content calendar (8 long videos ranked by search volume, each pre-paired with its own shorts batch), and videos from the plan can be started in parallel.
10. **Release + feedback loop:** Post on a fixed cadence; read average view duration to steer the next script.

**Division of labor (stated explicitly in the outro):** Claude handles the *thinking* (topic choice, research, script). Higgsfield handles the *making* (video, thumbnails, shorts). The only manual work left is picking which outputs you like and hitting upload.

**MCP connection steps (Lesson 2):** Go to higgsfield.ai and grab the MCP link → in Claude: Settings → Connectors → Add → name the connector → paste the link → Connect. Then install the course's skill the same way. The skill is built to handle nearly all the work itself from start to finished result — you don't steer it through details. Total setup: about a minute.

## 2. RESEARCH & SCRIPTING

**Niche research method (Lesson 3):**
- Adil does NOT brainstorm the topic himself. He types a single question into the chat — asking what's actually working in explainer videos right now — and lets the skill answer.
- The skill researches on the live web (it doesn't guess), scores candidate topics, and returns a deliberately SHORT list — "not twenty options, no wall of text" — then picks one.
- It converges on faceless 10-minute explainers in the educational niche because educational content sits in one of YouTube's highest-RPM niches (RPM = what YouTube pays per 1,000 views).
- Earnings ceiling cited: VidIQ pegs channels running this exact format at $1,000–$10,000/month from AdSense alone, with brand deals and paid collaborations on top at that size.
- **Cardinal rule after picking:** one niche, stay in it. Every upload in the same lane sharpens the algorithm's audience targeting; mixing niches resets that targeting to zero.

**Script structure for monetizable videos (Lesson 4):** The course teaches a two-layer model of every explainer video:
- **Prompts layer** = the visuals (tells the generation model what to show).
- **Script layer** = the meaning. It's what keeps a visually stunning video from being "beautiful nonsense," in Adil's phrase.

The script layer is ALSO the monetization layer: YouTube does not demonetize or block AI content automatically — it flags content that is spam or unoriginal, regardless of who/what made it. A genuinely well-written script is effectively what keeps a channel monetized. In Adil's testing, Fable 5 produced the strongest scripts and prompts, and that quality difference showed up directly in view counts.

**The three retention-first structural choices** the skill's scripts exhibit:
1. **Hook opens on the payoff, not the backstory** — viewers get the interesting part first instead of sitting through setup.
2. **Chaptered structure where each chapter sets up the next** — pulls the viewer from section to section instead of letting attention drop.
3. **An open loop roughly every minute** — a question or dangling thread planted so viewers don't click away; described as a paid professional scriptwriter technique that shows up in the output.

At the end of this stage, everything (research, topic, script) is still just text.

## 3. VIDEO GENERATION

- Trigger: one more message in the same chat; Higgsfield takes the entire film from that single prompt.
- **One decision before rendering: length.** The skill's own recommendation is 10 minutes — long enough to bank real watch time (what YouTube rewards), provided the video stays interesting enough to hold viewers.
- Demo output: a video about the Pyramid of Giza — about **100 scenes**, one consistent visual style start to finish, with the shot changing **every few seconds** (explicitly the same pacing the big channels in the niche use).
- The course frames cross-scene consistency as the real technical achievement: many tools can make one striking clip; holding one narrator, one style, one idea together across ten minutes without shots drifting apart is the hard problem this pipeline solves, "from one prompt."
- (This course leans on the skill to translate script → shots; the sibling course names the underlying model — Seedance — explicitly.)

## 4. PROMPT TECHNIQUE

The course's prompting style is deliberately minimal — one plain-language sentence per pipeline stage, with all craft delegated to the installed skill. The actual prompts shown in the lesson keypoint cues:
- Topic research: ask what is currently working in explainer videos.
- Localization: "Translate the video into Spanish."
- Packaging: ask for titles and thumbnails for the video.
- Shorts: ask Shorts Studio to cut shorts from the video.
- Content plan: ask for a 30-day plan of eight long videos, topics ranked by search volume.
- Parallel production: ask to start the next videos from the plan in parallel.

Technique pattern: each prompt names an OUTCOME (and sometimes a tool, e.g. Shorts Studio, or a ranking criterion, e.g. search volume) rather than describing how to do it. The skill supplies the method, structure, and quality bar. The visual-shot prompt engineering happens inside the skill's prompts layer, not in what the user types.

## 5. VOICE & LOCALIZATION

**Localization (Lesson 6):**
- One line in the same chat ("Translate the video into Spanish") triggers a full re-render of the finished video in the new language — the WHOLE video is regenerated, not subtitled.
- Rationale: most people watching online don't speak English as a first language; translation is how a channel actually reaches them. Because the pipeline lives in one chat, a fully translated version costs one more prompt, not a new project.

**Voice cloning (Lesson 7)** — Adil's stated favorite upgrade:
- Process (~1 minute): higgsfield.ai → Audio → Voice Presets → "Create a custom voice" → record yourself reading the provided sample script → upload. The voice is saved as a preset selectable for any future render.
- Two payoffs: (1) the channel gets a voice literally no one else on YouTube has; (2) it signals the content could only come from a real, specific person, making it far less likely to be flagged as AI-generated.

## 6. PACKAGING & RELEASE

**Titles & thumbnails (Lesson 8):** packaging decides whether anyone clicks; a great video with bad packaging goes nowhere. The chat returns 3 titles paired with 3 thumbnails. Two judging rules:
1. **One focal point that stays readable at phone size** — if the thumbnail fails shrunk down, it fails in the feed.
2. **The title opens a question the thumbnail deliberately leaves unanswered** — the gap between title promise and thumbnail image is what earns the click.
The generated options already follow both rules; you just pick a favorite.

**Shorts strategy (Lesson 9):**
- A 10-minute video demands a decision from viewers ("is this worth 10 minutes of my life?") and loses people at that moment; a short never asks — it appears mid-scroll with no commitment required.
- The ~20 shorts from one long video post to YouTube Shorts, Reels, AND TikTok simultaneously, so three platforms discover the channel at once, with every clip funneling viewers back to the channel.

**Release plan (Lesson 10):**
- Ask for the month, not the video: one line yields a 30-day plan — 8 long-video topics ranked by real search volume, each pre-paired with its own shorts batch.
- The plan is runnable: "start videos two and three" renders them in parallel while you finish the current one.
- **Cadence rule:** post on a schedule you can actually keep — 2 long-form videos per week, shorts every day, same days and same time. Consistency trains both the audience and the recommendation system.
- **Analytics rule:** watch average view duration; where people drop off is the note for your next script — it's the test of whether your open loops worked. Plan tells you what to make; retention data tells you how to make it better.

## 7. AUTOMATION

- Everything runs from one Claude chat via the Higgsfield MCP + one installed skill; no editing software, no manual handoffs between tools.
- The skill autonomously: researches live web trends, scores topics, writes script + shot prompts, renders the full video, re-renders translations, generates title/thumbnail sets, batches ~20 shorts via Shorts Studio in one click, and builds/executes a 30-day plan.
- Parallel rendering: multiple videos from the plan generate simultaneously — output that previously required a full production team.
- Voice cloning is the one step done in the Higgsfield web UI rather than chat (a one-time setup, after which the preset is reusable in renders).

## 8. NUMBERS & RULES OF THUMB

- Setup time for MCP + skill: ~1 minute. Voice cloning: ~1 minute.
- Recommended video length: **10 minutes**. Demo video: ~**100 scenes**; a shot change every few seconds.
- Educational/explainer content = one of YouTube's **highest-RPM** niches; VidIQ estimate for the format: **$1,000–$10,000/month** AdSense alone.
- YouTube monetization threshold: **1,000 subscribers + 4,000 watch hours**; with 4-minute average view duration on a 10-minute video, ~**60,000 views total across the channel** reaches 4,000 hours.
- Shorts per long video: ~**20**, posted to **3 platforms** at once.
- 30-day plan: **8 long videos**, topics ranked by search volume, each with its own shorts batch.
- Cadence: **2 long videos/week + daily shorts**, same days/times.
- Retention technique: open loop ~**every minute** of script.
- DO stay in one niche; DON'T mix niches (resets algorithm targeting).
- DO judge thumbnails at phone size with a single focal point; DO make the title ask what the thumbnail doesn't answer.
- AI content is NOT auto-demonetized; spam/unoriginality is what gets flagged — script quality is the defense.
- Fable 5 was the best script/prompt model in Adil's testing, visible in view counts.

---

## KEY TAKEAWAYS

1. The entire faceless-channel production system — research → script → 10-minute video → translation → voice → packaging → 20 shorts → 30-day plan — runs from a single Claude chat with the Higgsfield MCP connected and one skill installed; Claude thinks, Higgsfield makes, the human only picks and uploads.
2. Setup is trivial and done once: copy the MCP link from higgsfield.ai, add it as a Claude connector (Settings → Connectors → Add), then install the course skill the same way.
3. Don't brainstorm topics — delegate topic selection to live web research that scores candidates and returns a short list; educational explainers keep winning because they sit in one of YouTube's highest-RPM niches.
4. Pick ONE niche and never mix: every consistent upload sharpens algorithmic audience targeting, and mixing resets it to zero.
5. A video is two layers — prompts carry the visuals, the script carries the meaning — and the script layer is also the monetization layer: YouTube flags spam/unoriginality, not AI, so a genuinely well-written script is what keeps a channel monetized.
6. Retention-first script structure: open on the payoff (not backstory), chapter the video so each section sets up the next, and plant an open loop roughly every minute.
7. Ten minutes is the recommended length (real watch-time banking), and the hard technical win is consistency: ~100 scenes, one narrator, one style, shots changing every few seconds, all from one prompt.
8. Multiply every finished video: one prompt re-renders it in another language for a new audience; one click in Shorts Studio yields ~20 ready shorts posted to YouTube Shorts, Reels, and TikTok simultaneously, all funneling back to the channel.
9. Clone your own voice (Audio → Voice Presets, ~1 minute): it gives the channel a narration no one else has and signals a real person behind the content, reducing AI-flag risk.
10. Operate on a system, not inspiration: a 30-day plan of 8 search-ranked videos run partly in parallel, a fixed cadence (2 long/week, daily shorts, same times), and average-view-duration drop-offs as the steering input for the next script.
