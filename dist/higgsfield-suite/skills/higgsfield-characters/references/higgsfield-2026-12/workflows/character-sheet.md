# Higgsfield workflow: /character-sheet (v2.0) — digest

Load live: `get_preset_instructions {"preset":"/character-sheet"}`; each reference text
via `{"preset":"/character-sheet/references/<file>"}`. The workflow writes every prompt
from Drama Studio's own prompt-writer texts — never shorten/rewrite them.

## Rules
- Original characters only (celebrity/IP = loose vibe). A user's own photo = their face.
- Consistency is the product: approved face/hair/build/costume carry forward unchanged.
- Reuse an approved sheet until identity or wardrobe changes.

## 15 styles → route
| Style | Route |
|---|---|
| Realism, Romcom, K-Drama, 90s | outfit (face → outfit flat-lay → 3-panel sheet) |
| Coming of Age, Dark Academia | face and sheet |
| Anime, 2.5D, Furry, Classic 3D, Painterly 3D, CGI, Noir 3D, Classic 2D, Painterly 2D | drawn (sheet from text) |
Unnamed style → Realism (say so). One style for the whole cast.

## Steps
1. **Casting read** (`/character-sheet/references/cast-read.txt` (קובץ בשרת Higgsfield, נטען ב-get_preset_instructions)): side, base role, archetype, status,
   being (human/humanoid/creature), appearance fields (age, origin, skin tone, eye
   colour, hair colour/length/texture/styling, facial hair, build, one distinctive
   feature only if given). Store as entry: `name`, `description` ("Proposed: …" for
   your choices), `facts` ("Key: value" lines), `archetype`.
2. **Write each picture's prompt** from a JSON input: `image` (face / outfit /
   character sheet / character sheet of a look / edit of an approved face /
   creature / character sheet of a humanoid creature), `style`, `aspectRatio`,
   `spicy: basic`, `subject`, `look` {label, description, changes}, `images` (attached
   files in order with their use), `notes`, `retry`, `childAge`, `face`.
   Writer answer `{"output":"<prompt>"}`; empty = refused → tell user, generate nothing.
3. **Stops for approval:** after the cast, after each face, after each sheet (before looks).

## Outfit route (Realism example)
| Picture | Text | Attach |
|---|---|---|
| Face | realism_cinematic/face.txt | — |
| Outfit flat-lay | realism_cinematic/outfit.txt | — |
| Sheet | realism_cinematic/sheet.txt | face, outfit |
| Look, new clothes | realism_cinematic/look-sheet-new-clothes.txt | face, look's outfit, parent sheet |
| Look, same clothes | realism_cinematic/look-sheet-same-clothes.txt | face, parent sheet |
A look whose face changes (injury, age) first gets `realism_cinematic/face-edit.txt`.
Another world/era with costume in words: `world-sheet.txt` / `world-look-sheet.txt`.
User photo as face: `sheet-from-photo.txt` / `look-sheet-from-photo.txt` (no face, no flat-lay).
Children: `children/*.txt`; other-age looks are treated as a separate person keeping
origin/skin/hair/eyes. Humanoids → 3-panel; creatures → one image (`humanoid.txt`,
`creature.txt` per style). Real-animal-hybrid creatures → `/monsters` workflow.

## Models (locked by the workflow)
- Faces of Realism, 90s, Coming of Age: **`soul_2`, 3:4**, no attachment.
- Realism sheets and look sheets (incl. photo): **`gpt_image_2_6`, 16:9, 2K**.
- Everything else: **`seedream_5_5`, 2K**; faces/face edits/outfits 3:4; sheets 16:9.
- Batch independent pictures with `generate_image_batch`; `jobs_wait`; inspect every result.

## One face per sheet
Every live-action sheet shows exactly ONE face, in the right panel. If the left/middle
panel also shows a face → regenerate once with `retry`; if it persists, show and say so.
(Drawn and humanoid sheets draw faces on every figure by design.)

## Inside a larger production
Replaces only the parent's casting stage; parent rules win where stricter (Katana's
photoreal ledger admits only `seedream_5_5` or `soul_2` sheets).

## Prompt-only / other layouts
Turnaround, expression sheet, outfit-variation sheet, split-screen sheet, or "prompt
only" → `/character-sheet/references/prompt-built-sheets` (קובץ בשרת Higgsfield, נטען ב-get_preset_instructions). A prompt-only request never authorises generation.
