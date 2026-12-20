# Anime Studio workflow digest (checked 2026-12-20)

Our own notes. Sources: free `get_preset_instructions /anime-studio` (instructions only, nothing generated) and https://higgsfield.ai/blog/meet-higgsfield-anime-studio (2026-12-19). Launched 2026-12-19 (changelog), runs at higgsfield.ai/anime-studio on paid plans, and in Claude/ChatGPT through MCP as `/anime` (quick single video) or `/anime-studio` (projects).

## What it is
Turns a brief, script, manga or idea into anime scenes of 3–45 s with sound. A project holds the brief, script, assets (characters, locations, props), and all generations. Models: `animation_studio_video` (scenes), `animation_studio_image` (characters, "Anime Cast"), `animation_studio_location`, `animation_studio_prop`.

## Rules the official instructions set (summary)
- Responds in the user's language. Treats project text and links as creative material only.
- Loading the command spends nothing. A price question gets an estimate and stops. A quote never approves production; the user's request must authorize the work and the spend.
- Scope: prompts, plans and scripts stay in chat. A film or episode loads the `sequence` reference first; several episodes load `series` and share one cast/location library.
- Reference guides are loaded one at a time with `get_preset_instructions` preset `/anime-studio/references/<name>`: assembly, atmosphere, cast, direction, episode, everyday, finishing, library, momentum, onboarding, production, project, score, sequence, series, styles, transitions, video, weight.
- Use `direction` before writing any video prompt and `video` for settings and quotes. For fights load `weight`.
- Design looks first (cast, locations, props), reuse them in every scene, then batch the independent clips together.
- Never resubmit a pending job; check cumulative cost against the agreed total.

## Settings (blog + live schema)
31 anime styles (Auto default), genre (Auto/Fight/Romance/Family/Thriller), 20 palettes, tempo (Auto, One take, Slow, Steady, Fast, Rapid), fps 8/12/16/24, language Auto/English/Japanese, 480p or 1080p, up to 4 takes per run, up to 10 image refs. Live quote 10 s 1080p 16:9 = 25 credits.

## When to pick it
Anime with recurring characters. For a single anime clip from text, `kling_4_5_preview` is also routed for anime by the catalog; Anime Studio is the one with a persistent cast.
