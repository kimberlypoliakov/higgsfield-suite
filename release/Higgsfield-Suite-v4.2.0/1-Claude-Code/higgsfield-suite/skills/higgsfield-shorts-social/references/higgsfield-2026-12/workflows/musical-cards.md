# Musical Cards (`/musical-cards`) — digest

**What it is.** A 20–120 s vertical (9:16, 1080×1920, 24 fps) cartoon with an ORIGINAL SONG about one named person, as a birthday, New Year, Christmas, wedding, anniversary, thank-you or just-because greeting, in one of 33 cartoon looks; sung words optionally burned in as captions. `unlim: true` in the workflow header. Aliases: `/music-cards` (old name), `greeting-cards`, `greeting-card`, `musical-card`, `music-card`, `song-card(s)`, `birthday-card`, `ecard`, `e-card`, `song-greeting`, `christmas-card`, `new-year-card`, `valentine-card`, `anniversary-card`, `wedding-card`, `birthday-song`.

**When to use (signals).** Plain-words request for a musical card / greeting with a song about someone / video greeting with an original song; "greeting a named person or what to send them" (server instructions say: offer `open_musical_greeting_cards`). NOT for: video from photos, card image, poster, a music track with no song sung to a person (→ ordinary generation).

## Entry points
| Situation | Call |
|---|---|
| Plain-words request or bare `/musical-cards` / `/greeting-cards` | `open_musical_greeting_cards {"source":"music_cards", "music_card"?: {...}}` (or `get_presets {"source":"music_cards"}`) as the only tool; starts no generation; wait for the form's message. |
| "Which occasions / music / looks?" | `get_presets {"source":"music_cards","music_cards_catalog":"occasions"|"music"|"styles"}` — form shows them; don't list in text. |
| Website template message (INPUTS with `preset_id`, no `name`) | `get_presets {"source":"music_cards","preset_id":"<id>"}` (+ `music_card`), stop. |
| Form message ("Use Higgsfield to make a musical card with /musical-cards from the form." + `INPUTS:`) | `get_preset_instructions {"preset":"/musical-cards"}` and run — never ask for what the form sent. |

`music_card` object: `name` (≤40), `role` (≤60, e.g. "Mom"), `about` (≤500 chars; past 300 chars the card gets longer than 30 s), and without `preset_id`: `occasion`, `tone` (`romantic|warm|funny|roast`), `music` (id pattern `^[a-z][a-z0-9-]{0,15}$`), `style`. Never ask the user for it first; never include health, money, conflicts, secrets, sad/private content.

## Looks (style ids)
`feature3d`, `clay`, `anime`, `ink`, `fairy-tale`, `pastel-flat-2d`, `hand-drawn-ink`, `painted-25d`, `furry`, then (only when the order names the id) `action-figure`, `fashion-doll`, `anime-film`, `retro-anime`, `vintage-tale`, `feature-90s`, `fashion-fairy`, `neon-pop-80s`, `golden-ballroom`, `classic-tale`, `block-world`, `pixel-art`, `gothic-dolls`, `game-cover`, `neon-graphic`, `cartoon-90s`, `deadpan-90s`, `felt`, `puppet-show`, `comic-book`, `romance-comic`, `caricature`, `deco-noir`, `gingerbread`. `style: auto` = choose per `/musical-cards/references/styles.md` (קובץ בשרת Higgsfield, נטען ב-get_preset_instructions). Several looks / `all` = one song, one card per look.

## Models (locked) and paid steps
- Paid: one song **`elevenlabs_music_v2_5`** (ElevenLabs Music v2.5), up to 12 **`seedream_5_5`** images (9:16 or 16:9, `2k`; fallback `seedream_v5_pro` if `seedream_5_5` missing), and two or three **`happy_wan`** clips (9:16, `image_references`, 4–15 s, `720p`; hero shots exactly 4 s, image-to-video from a start picture).
- Never swap models, never test/probe calls; don't call `models_explore` first.
- Song limits: ElevenLabs Music refuses lyrics > 30 lines and songs > 120 s ("Something went wrong"). Lines ≤ 10 words. `params.lyrics` must be its own key.
- Length: user's duration 20–120 s (default 30; clamped).
- Cost: before first paid call price the song with `estimate_audio_cost`, one image with `estimate_image_cost`, one clip with `estimate_video_cost` (same params), multiply by planned counts; unknown rate = say "unpriced". `estimate_audio_cost` may return `quote_ref` usable as `{"params":{"ref":"<quote_ref>"}}`.
- Concurrency: at most 16 jobs on the account at once; 429 (`concurrent_jobs_limit`, `rate_limit_reached`) made no job, cost nothing.

## Requirements / pitfalls
- Needs `sandbox_exec`; if absent reply "Musical cards aren't available in this chat." and stop.
- Allowed tools: get_preset_instructions, get_presets, sandbox_exec, estimate_*_cost, generate_image(_batch), generate_video(_batch), generate_audio_batch, jobs_wait, media_upload/confirm/upload_widget/import_url, show_result, register_result (+ host `ask_user_question`).
- Ask once (grouped) only when occasion or name is missing; form/picker messages never ask.
- Photos without faces are props, never people. Final `register_result` carries `music_cards_source` (occasion, tone, role, style, music, length, captions, counts).
- Another take: changing music/tone/occasion/fact/wish/length remakes the song + clips; changing only the look reruns images/clips only. Quote only re-made cost.

Source: Higgsfield MCP `get_preset_instructions {"preset":"/musical-cards"}`, `open_musical_greeting_cards` and `get_presets` tool descriptions, read 2026-12-13.
