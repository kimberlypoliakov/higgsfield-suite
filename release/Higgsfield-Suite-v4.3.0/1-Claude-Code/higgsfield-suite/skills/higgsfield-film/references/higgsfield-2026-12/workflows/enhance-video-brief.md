# Higgsfield Enhance Video — brief reference (`/higgsfield-enhance-video/references/brief`)

Source: read 2026-12-13. Full rules (near-verbatim). Context: Higgsfield Enhance Video = a 1:1 upscale/enhance of a video to 1080p through **Kling video edit** (Kling 4.0), steered by a timed prompt that keeps every shot, cut, line and on-screen text. A request naming it never goes to `upscale_video`.

## Purpose
Kling 4.0 re-renders each part at higher resolution with the part itself as the reference video. The per-part block must make it reproduce the part **1:1**:
- the same shots, with cuts at the same moments
- the same camera moves
- the same acting and emotions
- the dialogue word for word
- every readable text spelled exactly

Generic 1:1 rules (`scripts/header.txt`) are prepended automatically; write ONLY the part-specific block.

## Inputs (work folder)
- `in/part_NN.mp4` — the part (can't be played; inspect via frames).
- `sheets/part_NN.jpg` — contact sheet, 2 frames/s. Frame k (left→right, top→bottom, from 0) is at 0.25 + 0.5·k s.
- `sheets/part_NN_cuts.txt` — detected cut times (s). Very close pairs are usually flash/impact frames, not shots.
- `transcript/part_NN.txt` — Whisper transcript with times, if present. Whisper invents words on silent/music-only audio ("Okay.", "Thank you.", "Subtitles by…") — trust a line only when a mouth visibly speaks.
- Extra frames: `ffmpeg -v error -y -ss 7.3 -i in/part_NN.mp4 -frames:v 1 frames/part_NN_7.3.png`
- Read small text by crop+enlarge: `ffmpeg -v error -y -ss 4.0 -i in/part_NN.mp4 -frames:v 1 -vf "crop=iw/3:ih/3:iw/3:ih/3,scale=iw*3:-2:flags=lanczos" frames/part_NN_text.png`

## Output: `prompts/part_NN.txt`
Plain text, **≤1,650 characters**, exactly this shape:
```
VIDEO: <length> s, <aspect>, <genre in a few words>; LOOK: <tone exactly as it is: contrast, black level, saturation, palette, e.g. "flat log, lifted grey blacks, dim highlights, very low saturation, beige-grey">; <main people with hair and wardrobe>.
SHOTS (seconds, exactly as in the reference):
0.0–2.3 <shot size + camera position and move with direction and speed> — <who does what, expression, eyeline>.
2.3–6.0 ...
DIALOGUE (heard, never on screen; same voice, word for word, same timing and lip sync): 0.0–2.3 "..." | 6.0–10.4 "..."   (or: DIALOGUE: none, nobody speaks.)
TEXT (crisp, correctly spelled, exactly this and nothing else readable): <every readable text with exact wording, colour, placement and time>; <burned-in captions with their words and times, or: no captions or subtitles>   (or: TEXT: none, no readable text anywhere, no captions or subtitles.)
SOUND: <one line: ambience, effects, music, voices>
```

## Rules
- Cover the whole part from 0.0 to its end with no gaps, using the real cut times. Merge flash frames into their shot; mention impact flashes or white/black frames inside a shot with their time.
- Camera language concrete, with direction: static; handheld wobble; push-in, pull-back; pan left/right, tilt; orbit, crane up/down; whip, snap zoom.
- Acting concrete: "eyes widen, open-mouthed smile", "presses lips together", "glances down at the bottle, then back to the lens".
- Describe what IS in the video, not what a script intended — the video wins.
- Dialogue stays in its original language, word for word, including audible fillers ("um") when the mouth moves.
- Text: spell every readable word exactly, with colour, material, placement. Name what must stay unreadable (plates, small print) so Kling doesn't invent lettering.
- Look: describe tone as it is, never as it should be graded. `prep.py` prints `tone: ... flat, log-like` for lifted blacks / squeezed range -> say "flat log, lifted grey blacks, washed-out, very low saturation". **Never** grade-inviting words: cinematic, vivid, rich, punchy, deep blacks, golden, moody. Never call the image soft, hazy, milky, dreamy or blurry (Kling renders them as soft detail). Soft *light* is fine; a soft *picture* is not.
- Captions: Kling can burn quoted dialogue in as subtitles. If the reference has burned-in captions, treat them as text (exact words, colour, placement, times). If none, end the TEXT line with "no captions or subtitles", even when people talk.
- No camera/lens brand names, film titles or real people's names.
- A shot crossing the part's start or end is described only for the portion inside this part.
- When done, reply only with the file name written and any doubt (e.g. "not sure if she speaks at 9.5 s").
- Finished examples live in `/higgsfield-enhance-video/references/examples/` (קובץ בשרת Higgsfield, נטען ב-get_preset_instructions).
