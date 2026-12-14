# Course Notes: Build a Faceless Channel (Higgsfield Academy)

Our own technique notes written after studying the course; no prompts are copied from it. For the course itself see higgsfield.ai/academy.

> הערה: הקורס צולם על Seedance 2.0. בסקיל הזה הכל מבוצע ב-Seedance 2.5 (עד 30 שניות, עד 4K).

**Course:** `faceless-channel` — 7 lessons. Framed as a challenge/experiment: reverse-engineer BrightSide (a real faceless channel that VidIQ shows earning ~$39,500/month) and rebuild that style of channel with AI — then check three days later whether it worked. The demo channel's first video: a 5-minute AI documentary on the eruption of Vesuvius / the last day of Pompeii.

---

## 1. THE PIPELINE ORDER

1. **Validate the model (Lesson 1):** confirm that AI channels CAN be monetized and pick a proven reference channel (BrightSide) to borrow the *format* from.
2. **Connect Claude ↔ Higgsfield via MCP (Lesson 2, one-time):**
   - Sign up at Higgsfield AI.
   - In Higgsfield, open the **MCP & CLI** section and copy the installation command/URL.
   - In Claude: **Settings → Connectors → "Add Custom Connector"** → name it *Higgsfield* → paste the URL → Connect.
   - Then switch to **Claude Code** (the terminal environment) — that's where the rest of the pipeline actually runs.
3. **Script with one prompt (Lesson 3):** paste the reference channel's URL into Claude with an instruction to analyze its scenarios/hooks and write a script for a similar video.
4. **Generate the full video with one prompt (Lesson 4):** name the model (Seedance 2.5), resolution (1080p), length (5 minutes), and the destination (faceless YouTube channel); Claude + Higgsfield MCP produce clips, voiceover, and music in one pass into a local project folder.
5. **Package with one prompt (Lesson 5):** titles, tags, description, and 3 thumbnail variations for YouTube's built-in A/B testing; then scale with "make me 2 more videos" while uploading/scheduling the first manually on YouTube.
6. **Stay monetizable (Lesson 6):** understand Partner Program thresholds and the three quality rules that avoid demonetization; optionally attack Shorts the same way (analyze viral Shorts in the niche, generate original ones).
7. **Read early results (Lesson 7):** check the channel after three days — views and subscribers arriving is the traction signal; total hands-on time for three long-form videos was ~15 minutes.

Tooling split throughout: **Claude Fable 5** (Anthropic's newest model at recording time) does research + writing; **Higgsfield MCP** is the generation engine for image, video, and voice in one system; **Claude Code** is the execution environment.

## 2. RESEARCH & SCRIPTING

**Niche economics first:** YouTube pays per-niche via RPM (revenue per thousand views); the three highest-paying categories named are **finance, tech, and educational content**. Picking inside one of those "stacks the odds" before anything is generated. The walkthrough picks education — BrightSide's lane — because it appeals broadly and holds retention, and retention is what the algorithm rewards with monetization.

**The reverse-engineering method:** scriptwriting is handed off entirely with a single instruction: analyze the reference channel's scenarios and hooks and write a script for a similar video, with the BrightSide channel URL pasted in (in substance: study this channel's scenarios and hooks and write a script for a similar video, followed by the channel URL). Claude then:
- studies the channel's most-viral videos, hooks, and structure,
- spots the patterns that make them work,
- picks a topic on its own (here: the eruption of Mount Vesuvius),
- returns a full ready-to-use script.

**Script structure produced:** nine beats, each mapped to a time range and a set of clips: opening hook → calm-before-the-storm setup → the eruption → the town buried → the flee-or-stay decision → the pyroclastic surge → aftermath → archaeological discovery → closing twist. The beat structure is what gives the video its pacing, and it's built to hook viewers from the very first second — the stated point of front-loading research into the model instead of doing it manually.

**Format vs. content line (critical legal/monetization rule):** borrow the reference channel's FORMAT, never its actual content. Format-inspiration is fine; reusing content triggers a reused-content strike. This line is what makes the AI rebuild legitimate.

## 3. VIDEO GENERATION

**The retention baseline:** visuals must change every **5–10 seconds**. For a 5-minute video that traditionally means writing and generating **30+ separate clips**, hand-cutting them, matching each to the voiceover, and redoing failures — easily half a day before voiceover.

**The one-prompt replacement**: a single request for a five-minute video in the reference account's style, naming Seedance 2.5, 1080p and the faceless-YouTube destination. The request specifies: length (5 min), reference style ("like on the reference account"), model (**Seedance 2.5**), resolution (**1080p**), and destination/format context (faceless YouTube channel).

From that single prompt, Claude + Higgsfield MCP autonomously:
1. Break the script into individual clips and set each clip's duration.
2. Generate every clip while holding one consistent visual style start to finish.
3. Record and place the voiceover and background music.
4. Fact-check/research any unclear script detail, filling gaps unprompted.

Output lands minutes later as a project folder on the laptop with every generated asset already inside — no manual saving/organizing. The demo result is the complete 5-minute Vesuvius documentary (a baker's apprentice's normal morning while warning signs — dry wells, restless dogs, small tremors — go unnoticed), with scenes, narration, and score produced together in one continuous pass.

## 4. PROMPT TECHNIQUE

Three one-line prompts run the whole channel; each is outcome-oriented plain language that names the key constraints and delegates all craft:
- **Script prompt:** verb chain ("Analyze… and write me…") + what to analyze (channel, scenarios, hooks) + deliverable (a script for a similar video) + the reference URL.
- **Video prompt:** deliverable + duration + style anchor (the reference account) + model + resolution + destination platform/format.
- **Packaging prompt:** ask for a complete YouTube upload package, naming the parts (thumbnails, title, and everything else needed to upload).
- **Scaling prompt:** ask for two more videos and let the model pick topics likely to perform on the same channel; this delegates even topic choice, with the performance criterion stated.

Pattern: state WHAT and the hard constraints (model, resolution, length, platform); never HOW. The MCP/model supplies shot breakdown, per-clip prompt writing, timing, and style control internally.

## 5. VOICE & LOCALIZATION

- Voiceover is generated automatically as part of the single video-generation pass — Higgsfield MCP records and places narration and background music itself; no separate TTS step is shown in this course (no voice-clone or translation lesson here — those are covered in the sibling course "Automate a Faceless Niche Channel").
- The demonetization lesson makes voice a quality rule: the AI voice must FIT the story it narrates (a mismatched voice is one of the three spam signals).

## 6. PACKAGING & RELEASE

**One-prompt packaging (Lesson 5):** ask Higgsfield MCP for a complete YouTube video package → several optimized title options, tags, a description, and **three distinct thumbnail variations** — three specifically so YouTube's built-in A/B testing can find which one gets clicked. Everything saves into the same local project folder automatically.

**Manual upload/scheduling flow (the only hand work):**
1. Create the channel → Create → Upload video → choose the file.
2. Copy the generated title and description into YouTube's upload form.
3. Upload all three thumbnails for A/B testing.
4. Follow the rest of the generated instructions → Publish → set schedule date/time.

**Scaling while uploading:** the "2 more videos" prompt runs fresh research per topic, so every video gets its own script and visual style rather than a copy-pasted template (demo second video: a mini-documentary on the wooden foundations under Venice). The renders complete in the background during the first upload — by the time scheduling is done, both are finished with no manual corrections.

**Early analytics (Lesson 7):** the three-day check reads two signals — views and subscribers arriving on a brand-new channel — as the traction indicator. Views open the second revenue door: paid collaborations and brand deals. Comparable cited result: a motion-design-niche channel built the same way went from zero to $1,280.

## 7. AUTOMATION

- One-time MCP connector setup makes every subsequent prompt in Claude Code able to drive Higgsfield generation directly.
- Automated end-to-end: channel analysis, topic selection, script writing, clip breakdown/duration decisions, clip generation with style consistency, voiceover + music, fact-checking, file organization into a project folder, titles/tags/description, and 3-variant thumbnails.
- Batch/parallel: subsequent videos ("make me 2 more") render in the background while the first is uploaded — three long-form videos in ~15 minutes of human work.
- Still manual: creating the YouTube channel, the upload form itself, and scheduling.
- Shorts growth loop (suggested): have the MCP analyze the most-viral Shorts in the niche for mechanics/formats, then generate original Shorts built on those insights.

## 8. NUMBERS & RULES OF THUMB

- Reference channel economics: BrightSide ≈ **$39,500/month** (VidIQ estimate; "close to $40K" from AdSense alone on this format).
- Highest-RPM niches: **finance, tech, education**.
- Visual pacing: change visuals every **5–10 seconds**; 5-minute video ⇒ **30+ clips**; manual cost ≈ half a day, automated cost ≈ minutes.
- Generation spec used: **Seedance 2.5, 1080p, 5 minutes**.
- Script shape: **9 beats**, each with a time range and clip set.
- Thumbnails per video: **3 variants** for YouTube A/B testing.
- Partner Program: **1,000 subscribers + 4,000 watch hours** — arrives faster than expected once traction starts.
- Total hands-on time for 3 long-form videos: ~**15 minutes**.
- Side result cited: motion-design channel from zero to **$1,280**; the creator went from zero YouTube experience to running a channel professionally in **6 months**.
- Subscriber myth: views do NOT depend on subscriber count — good content gets pushed to non-followers.
- Demonetization is about value, not AI. Three anti-spam rules: (1) AI voice must fit the story; (2) script must be original with real insights; (3) visuals must change dynamically with proper pacing, not random unedited clips.
- DO borrow a proven channel's format; DON'T reuse its content (reused-content strike).

---

## KEY TAKEAWAYS

1. AI channels get monetized: YouTube checks whether content is valuable, not whether AI made it; demonetization hits zero-value spam, and the quality bar — fitting voice, original insightful script, dynamic pacing — is the actual defense.
2. Start from a PROVEN winner: pick a reference channel (BrightSide, ~$39.5K/month) and reverse-engineer its format — hooks, scenarios, structure — while never copying its content (that's a reused-content strike).
3. Choose the niche by RPM before anything else: finance, tech, and education pay the most; education also holds retention, which is what the algorithm rewards.
4. The Claude↔Higgsfield connection is a one-time custom connector: copy the URL from Higgsfield's MCP & CLI section into Claude's Settings → Connectors → Add Custom Connector, then work from Claude Code.
5. One prompt writes the script: study the reference channel's scenarios and hooks and write a similar script, plus the channel URL — Claude studies the viral catalog, picks the topic itself, and returns a 9-beat script with time ranges and clip mappings, hook-first.
6. One prompt makes the film: name length, reference style, model (Seedance 2.5), resolution (1080p), and platform; the MCP breaks the script into clips, sets durations, generates in one consistent style, adds voiceover and music, fact-checks gaps, and files everything into a project folder.
7. The 5–10-second visual-change rule is the retention engine — and the reason automation matters: 30+ clips per 5-minute video is half a day by hand, minutes by prompt.
8. Packaging is also one prompt: titles, tags, description, and exactly three thumbnail variants to feed YouTube's built-in A/B testing; upload/scheduling is the only remaining manual work.
9. Scale by delegation and parallelism: asking for two more videos on topics likely to perform runs fresh research per topic (unique script + style per video) and renders in the background — three long-form videos for ~15 minutes of human time.
10. Judge the experiment on early signals: views + subscribers within three days on a fresh channel = traction; monetization thresholds (1K subs / 4K hours) follow, then brand deals — and views never depended on subscriber count in the first place.
