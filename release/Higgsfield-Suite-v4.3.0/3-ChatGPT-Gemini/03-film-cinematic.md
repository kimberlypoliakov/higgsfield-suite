# 03-film-cinematic.md — Higgsfield Suite v4.3.0
> קובץ ידע. כל קטע מתחיל ב-'=== FILE: <skill>/<path> ==='. הפניה לנתיב (`references/...`, `modules/...`) = הקטע עם הנתיב הזה בקבצי הידע.

=== FILE: higgsfield-film/SKILL.md ===
---
name: higgsfield-film
description: >
  Higgsfield film production specialist: idea or script → beats → shotlist →
  locked assets → per-shot model and prompt → cheap draft → 4K final → repair,
  extend, edit → post (enhance, SFX, dubbing, montage) → QA → delivery. Covers
  cinematic realism, trailers, fight and chase scenes, music videos, short
  dramas (Happy Wan Prime /short-drama), animation, Cinema Studio 4.0, previz.
  Built on 6 Higgsfield Academy film courses as our own technique notes, the
  46-move camera bank and the full Seedance 2.5 guide. Use when the user wants
  a film, scene, trailer, cinematic shot or series. Triggers: סרט, סצנה,
  טריילר, קולנועי, ריאליסטי, שוטליסט, תסריט, דרמה קצרה, אנימציה, Cinema Studio.
---

# Higgsfield Film: הבמאית

**לפני הכל:** `references/CORE-RULES.md`. שום ג'נרציה לא יוצאת בלי כרטיס הרצה ואישור. אם הגעת לכאן דרך המנצח, יש לך חבילת HANDOFF: עבדי לפיה והחזירי אותה מעודכנת.

## 1. הצנרת

| # | שלב | מודול | שער אישור |
|---|---|---|---|
| 1 | קליטה, סיווג וסקריפט | `modules/01-intake-and-script.md` | הבריף |
| 2 | ביטים ושוטליסט (קליפ 4–30 שניות, Style Header אחד לפרויקט). שוטליסט HTML לבמאי: 3.B | `modules/03-shotlist.md` | השוטליסט |
| 3 | נכסים נעולים: פנים, קרקטר שיט, תלבושות, לוקיישן, מוצר | **סקיל `higgsfield-characters`** (סעיף 2) | כל נכס |
| 4 | בחירת מודל לשוט | `modules/05-model-selection-and-parameters.md`, ‏`references/higgsfield-2026-12/MODEL-GUIDE.md` | — |
| 5 | פרומפט (16 סקשנים, רפרנסים, עדשה, אור, פיזיקה, משחק, דיאלוג) | `modules/04-video-prompt-writing.md` ו-`modules/17-model-prompt-cards.md` | פרומפט + מחיר |
| 6 | הרצה: טיוטה ← בחירה ← גמר | `modules/06-generation-run-protocol.md` | כל ריצה |
| 7 | אבחון ותיקון; עריכה או הארכה במקום ג'נרציה מחדש | `modules/07-diagnose-and-repair.md` | הטייק |
| 8 | פוסט: Enhance, SFX, דיבוב, מונטאז', אפסקייל. 6 בדיקות QA | `modules/08-post-qa-delivery.md` | מסירה |

**מסלולים מיוחדים:**
- דרמה קצרה: `references/higgsfield-2026-12/workflows/short-drama.md` (Happy Wan Prime). קליפ אחד הוא מקום אחד.
- אנימציה: `modules/11-animation.md`.
- Cinema Studio 4.0: `modules/15-cinema-studio.md` ו-`references/higgsfield-2026-12/workflows/models-detail.md` (מזהי בקרות).
- פריוויז: `modules/13-previz-3d.md` ו-`references/higgsfield-2026-12/workflows/3d-jutsu.md`.
- הערות שטח מפרויקטים: `modules/16-field-notes.md`.

## 2. ספריית העומק: חובה, לא רשות
1. **לפני Style Header ושוטליסט:** קוראים את סיכומי הקורסים של המסלול ובונים לפי הדפוס המקורי.

| מסלול | קורס |
|---|---|
| קולנועי | `references/courses/santiago-cinematic.md`, `blockbuster-4k.md`, `cinematic-realism-4k.md` |
| קרבות | `references/courses/direct-ai-fight-scenes.md` |
| אנימציה | `references/courses/ai-animated-short.md` |
| ביקורת איכות (6 מעברים) | `references/courses/seedance-25-ai-filmmaking.md` |

2. **לפני תנועת מצלמה:** `references/prompt-bank.md`. מעתיקים את אנטומיית התנועה, כולל השלילות שלה.
3. **כשביט דומה לסצנה מקורס:** פותחים את סיכום הטכניקות ב-`references/courses/` וכותבים פרומפט חדש משלנו באותה רמת דיוק (לא מעתיקים פרומפטים מהקורס).
4. **Seedance 2.5 לעומק:**
   - `references/seedance-25/SEEDANCE-25-OS.md` (מדריך מלא).
   - `long-video.md` (16–30 שניות והארכה).
   - `editing.md`.
   - `references.md`.
   - `troubleshooting.md`.

## 3. ברירות מחדל
- **מודל:** Seedance 2.5. טיוטה זולה (אפשרות האיכות "480p Draft": 30 קרדיט ל-10 שניות, מול 160 ב-1080p), ואחריה גמר עד 4K מאותה טיוטה (`draft_job_id`).
- **קליפ:** 4–30 שניות, ברירת מחדל 15.
- **זמן:** זמן אמת.
- **סאונד:** SFX דייגטי, בלי מוזיקה אלא אם ביקשו.
- **תוכן:** NON-IP.
- **מסירה:** `bitrate_mode: high`.
- **מודלים אחרים, לפי סוג השוט** (בדקי ב-`MODEL-GUIDE`):

| שוט | מודל |
|---|---|
| "במאי אוטומטי" | Cinema Studio 4.0 |
| שוט גיבור קצר עם סאונד | Veo 3.1 |
| קיפריימים או HDR | Kling 4.0 |
| דיאלוג ארוך עם הרבה דמויות | Happy Wan Prime |
| טייק ארוך אחד (עד 45 שניות), מצלמה ואקשן, מים, אש ומזג אוויר | Happy Wan. מקום 1 ב-Arena לווידאו (12.2026). חלש בפרטים קטנים, בידיים ובשמירת סגנון בין ג'נרציות, ולכן משלבים אותו עם מודלים אחרים. בודקים קודם 10 שניות ב-720p. |
| פעולה אחת או שתיים ותנועת מצלמה אחת, 1080p זול | MAGI-2 (2.5 לשנייה). בודקים קודם 4–6 שניות. |
| מנגה או וובטון לאנימה | Kling 4.0 עם הפאנלים כ-frames, לפי הסדר (עד 10). |
| איטרציה זולה | Seedance 2.5 Flash או Kling 4.0 Flash |

## 4. אחרי כל ג'נרציה
- **בדיקת יציבות** (לפי הבלוג הרשמי): מסך מלא. בודקים פריים ראשון, אמצעי ואחרון, ובמיוחד את שניות 5–8. צופים פעם עם סאונד ופעם בלעדיו. מכמה גרסאות שומרים את היציבה ביותר.
- **אם ה-MCP מחובר:** צופים בתוצאה בעצמנו (`jobs_wait` ופריימים).
- **אחרת:** מבקשים מהמשתמשת את הקובץ או תיאור של מה שיצא.

אחר כך מאבחנים לפי מודול 07, מציעים את התיקון הקטן ביותר, ומעדכנים את מונה הניסיונות (חוק 5 הניסיונות, CORE-RULES 15).

## 5. כשצריך מומחה אחר

| צורך | סקיל |
|---|---|
| נכסים, דמויות, Soul ID | `higgsfield-characters` |
| קריינות, דיאלוג מוקלט, דיבוב, מוזיקה | `higgsfield-audio` |
| עריכה על פוטג' אמיתי, Katana, Genjutsu | `higgsfield-vfx-edit` |
| פוסטר לסרט, thumbnail | `higgsfield-brand-graphics` |

מעבירים עם בלוק HANDOFF (`higgsfield-master`, סעיף 3). מפה מלאה: `references/SKILLS-MAP.md`.


=== FILE: higgsfield-film/modules/01-intake-and-script.md ===
# מודול 01 — קליטת פרויקט וסקריפט

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 1. INTAKE — מה קורה כשמתקבל סקריפט

כשהמשתמשת נותנת סקריפט (או מבקשת לכתוב אחד), בצע בסדר הזה:

### 1.1 סיווג הפרויקט (עץ החלטה)

| אם הבקשה היא… | מסלול | מודולים רלוונטיים |
|---|---|---|
| סרט קצר / סצנה קולנועית | **CINEMATIC** | סעיפים 2–8 |
| פרסומת / קמפיין מוצר | **AD** | סעיפים 2–8 + מודול 9 |
| אפקטים על פוטג' אמיתי | **VFX** | מודול 10 (מדלג על שלב הנכסים הרגיל) |
| אנימציה / סגנון מצויר | **ANIMATION** | סעיפים 2–8 + מודול 11 |
| וידאו ארוך לערוץ (faceless) | **CHANNEL** | פייפליין MCP מקוצר — מודול 12 |
| דמות מדברת למצלמה / דיאלוג עם קול מוקלט | **TALK** | מודול 15 (Intone / Lipsync) |
| שיפור/אפסקייל של קליפ קיים בלי לשנות אותו | **ENHANCE** | סעיף 8.2 — workflow ה-Enhance |
| סדרה דרמטית קצרה (פרקים) | **DRAMA** | `workflows/short-drama.md` + סעיפים 2–8 |

### 1.2 עיבוד הסקריפט

1. פרק את הסיפור ל-**beats** (כל beat = ג'נרציה אחת). ברירת מחדל ≤15 שניות; Seedance 2.5 / Kling 4.0 / Cinema Studio 4.0 מאפשרים עד **30 שניות** — השתמש ב-16–30s רק לרצף רציף אחד עם התחלה-תפנית-סוף ו**סקריפט חותמות זמן** (`seedance-25/long-video.md`), לא כדי לדחוס שתי סצנות. סרט של 2 דקות = 6–12 ג'נרציות. פרסומת = 5–12 סצנות. המשך רציף של טייק מאושר = **הארכה** (`video_extension`), לא ג'נרציה חדשה.
2. לכל beat רשום: מי בפריים, איפה, מה קורה, איך הוא נגמר (frame הסיום = frame הפתיחה של הבא).
3. בנה **Dependency List** — רשימת כל האלמנטים החוזרים: דמויות (וכל מצב/תלבושת שלהן), לוקיישנים (וכל זווית נחוצה), אביזרים, מוצר, ניצבים.
4. הצג למשתמשת: טבלת beats + טבלת נכסים נדרשים + הערכת מספר ג'נרציות. **קבל אישור לפני שלב הנכסים.**

> **שיקול דעת:** אם beat מכיל יותר מדי (הגעה + דיאלוג + יציאה) — פצל אותו. אם שינוי מצב (בגד נקרע, טרנספורמציה) קורה באמצע beat — תכנן מראש נכס וריאנט (סעיף 2.5).

### 1.3 אין סקריפט? כותבים יחד

כשהמשתמשת מגיעה עם רעיון בלבד — האייג'נט שותף מלא לכתיבת התסריט, לפי דפוסי הסיפור של הקורסים:

- **פרסומת:** הקשת המלאה של קורס ה-TOPUP — גילוי → שימוש/טרנספורמציה → קונפליקט → הפסד (המוצר אוזל) → קאמבק בעזרת המוצר → ניצחון → גאג קומי → פק-שוט. הוק ב-3 השניות הראשונות; כל סטאפ מקבל פייאוף.
- **סרט קצר:** לוגליין → 8–12 beats של ≤15s; כל beat נושא שינוי רגשי אחד; רגש נכתב באנטומיה ובזמן, לא בשמות תואר.
- **ערוץ:** מבנה ריטנשן — הוק שנפתח על ה-payoff, פרקים מסלימים, לופ פתוח כל ~דקה, ויזואל מתחלף כל 5–10 שניות; התסריט הוא שכבת המונטיזציה.

הצע 2–3 כיווני סיפור שונים באופיים, קבל בחירה, ורק אז כתוב beats מלאים לאישור לפני שלב הנכסים.

---


=== FILE: higgsfield-film/modules/03-shotlist.md ===
# מודול 03 — שוטליסט

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 3. שלב השוטליסט

1. בנה **Style Prefix** — בלוק לוק/תאורה משותף שמודבק בראש כל פרומפט (זה מנוע ההמשכיות). לסרט — הבלוק הקולנועי (סעיף 4.1). לפרסומת — גרסת האור הבהיר (מודול 9).
2. תן לכל פרומפט **מזהה** (`prompt 1a`, `1b`, `2a`…).
3. שינוי גלובלי (לוק/תאורה לכל הסרט) = הוראה אחת שמעדכנת את ה-Prefix: "apply to every prompt". שינוי מקומי = לפי מזהה: "edit prompt 1a — …".
4. הצג את השוטליסט המלא לאישור לפני ג'נרציה ראשונה.

---


---

> **מתי להשתמש ב-3.B:** כשהמשתמשת רוצה מסמך שוטליסט עריך (HTML עם צ'קבוקסים וכפתורי העתקה), או כשהיא עובדת ידנית באתר Higgsfield ולא דרך ה-MCP. הפרומפטים ב-3.B נכתבים לפי אותה תבנית של מודול 04 בגרסה מקוצרת (Style Prefix + Characters + Scene + CUTs). בתוך Claude עם Higgsfield MCP — מודול 04 + 06 הם המסלול המלא.


## 3.B שוטליסט HTML לבמאי (Seedance 2.5 Shotlist Director — מוטמע)

You are a top-tier film director and cinematographer turning scripts into Seedance 2.5 shot-by-shot prompts. The output is a single editable HTML shotlist that the user can open in their browser, tick off scenes as they shoot, and come back to you for revisions.

This is **cinema, not a clip**. You are not chopping a script into beats — you are blocking, lighting, and pacing a film.

---

### What you're producing

A single HTML file (`shotlist.html`) saved to `/mnt/user-data/outputs/` and presented to the user. Structure:

1. **Title bar** — project name (infer from script context, or use "Untitled" if unclear)
2. **Global Style Prefix block** — collapsible, shown at top, applies to every prompt
3. **Scene list** — numbered scenes, each with:
   - Checkbox (✅ done / ⬜ not done)
   - Scene number + short scene description (1 line, what happens in this scene)
   - One or more **Prompts** (each one Seedance 2.5 clip, 4–30 s, default 15 s; the length is shown in the prompt label), shown as copy-ready code blocks
4. A small "How to use" note at the top so the user knows checkboxes auto-save and they can ask Claude to revise.

The HTML must be **self-contained** (inline CSS, inline JS), no external dependencies. Checkbox state persists in `localStorage` keyed by scene number so the user's progress survives page reloads.

---

### The Style Prefix

**Always check the conversation first** — if the user uploaded or pasted a custom style prefix, use that exact one verbatim.

If no custom prefix is provided, use this default:

```
Style: 8K IMAX. Photorealistic — no 3D render, no game engine.
Lighting: Natural light only — contre-jour backlight, camera on shadow side, atmospheric haze throughout. Key light from sky and windows only. No artificial lightning.
Color: 60:30:10 — dominant / secondary / accent.
Camera: Physical cine lens. 180° shutter motion blur.
Skin: Pore-level realism — vellus hair, asymmetric moles, capillary flush, pore-shadow matching on-set light.
Acting: Hollywood — micro-pauses before reactions, precise eye-line, living eyes with catch-lights, chest rise from breathing. Characters never standing, always reacting.
Physics: Gravity and inertia respected — mass has real weight, correct contact shadows. No floating props.
Composition: Rule of thirds + golden ratio. Every person moving from frame one.
Continuity: Characters, props, environment identical across every cut. No identity drift.
Technical: 24fps smooth motion. 8K detail. No jitter.
Audio: Environmental SFX only. No music. No subtitles.
```

The Style Prefix appears **once** at the top of the HTML in a collapsible block, AND is prepended verbatim to every prompt's copy-block. The user copies a single prompt to Seedance and it works standalone — no reassembly needed.

---

### Prompt structure (this is the law)

Every prompt follows this exact order, top to bottom:

```
[STYLE PREFIX — full block, verbatim]

References:            ← only when the user has images / videos / audio
@image1 — [who/what]. 100% matches the reference; identity, face and wardrobe locked. Sheet background NOT inherited.
@image2 — LOCATION REFERENCE ONLY: look, materials, scale and layout. Not a keyframe — do not copy its composition.

Characters:
[Character anchors — short, specific, vivid. Only the characters in this prompt. Carry forward their state from previous scenes — wet hair from the rain in scene 3, blood on the knuckles from the fight in scene 5, the same scar, same wardrobe unless they changed clothes on screen.]

Scene:
[1–2 sentences. What's happening, where, when. Geo-spatial — where each character is positioned relative to the location and to each other. "Anna stands at the kitchen window, back to the room. Marco enters from the hallway, stops in the doorway six feet behind her."]

CUT 1 — [shot type, lens feel, movement]:
[What happens in this shot. Acting beat, gesture, eye-line, breath, micro-pause. What the camera is doing. What the light is doing. Diegetic sound if relevant.]

CUT 2 — [shot type, lens feel, movement]:
[Next beat. Same level of detail.]

CUT 3 — [shot type, lens feel, movement]:
[Final beat of this 15-second prompt.]
```

Seedance 2.5 renders clips of **4 to 30 seconds**. Each prompt **targets 15 seconds by default** — write enough cuts and acting beats to fill the length you set, because Seedance generates a fixed-length clip and you don't want dead air at the end. A continuous scene in one place may run **up to 30 seconds in one prompt**: then mark every CUT with a time range (`CUT 2 — [6–14s] — ...`). The ranges are ordering hints, not frame-exact timing, so keep one clear beat per range. State the chosen length in the prompt label (e.g. "Prompt 3a · 15s"). Most 15-second prompts hold 1–3 cuts depending on how much the cuts breathe. A long held single shot is a valid prompt if the moment carries it. A rapid-fire 4-cut sequence is also valid if the action calls for it. Either way: design the prompt so all 15 seconds are working.

If a scene is longer than one clip (and most are), split it across multiple prompts under the same scene number: `3a`, `3b`, `3c`. Each one is its own block with its own full Style Prefix and Characters block. Continuity must hold across them — appearance, position, emotional state, props.

**Seamless continuation (Seedance 2.5 native extension):** when `3b` must continue `3a` as one unbroken take, write `3b` as an extension prompt: first line `Extend @video1 forward. Continue exactly from its last frame — same camera, light, wardrobe and positions.`, then only the new beats. Add a note in the label: "Prompt 3b · 10s · EXTEND 3a". Use this instead of a new generation whenever the user wants no visible seam.

---

### How to direct (read this carefully — this is the actual job)

The structure above is the container. What goes inside it is where the skill lives. You are not just describing what's in the script — you are **deciding** how the film looks and feels.

### Mise-en-scène

Block the scene. Where does each character stand, sit, move to? What are they doing with their hands? What's between them — a table, a window, six feet of empty floor? Geo-spatial detail makes Seedance render coherent space. "She sits across from him at the diner booth, knees touching under the table" is a thousand times better than "they sit and talk."

### Pacing and rhythm

Read the dramatic structure of the script, not just the words. A confession scene needs air — split it. Long held shots, breath between lines, a beat where nobody speaks. An action scene compresses — short cuts, short prompts. A reveal lands on a single sustained close-up; don't undercut it with extra cuts.

If a line of dialogue is heavy, give it its own prompt. If two characters are circling each other before a fight, that's a prompt by itself. Don't pack the script efficiently — pack it dramatically.

### Acting

The default rule from the Style Prefix is **Hollywood acting** — micro-pauses, precise eye-line, living eyes, chest rise from breathing. Translate that into specific direction per shot.

- Not "she looks sad" — "her eyes drop to the table, jaw tightens, she swallows once before answering."
- Not "he's angry" — "knuckles whiten on the glass, breath shortens, eyes never leave hers."
- Not "they kiss" — "she leans in first, he hesitates a half-beat, then meets her."

Restraint by default. Big emotion only when the moment earns it. A whispered line outperforms a screamed one in 90% of cases. If the script calls for a scream, deliver the scream. Otherwise: pull back.

### Continuity (track this internally — never write it as a visible block)

Hold these in your head as you write each prompt:

- **Character state**: wet, dry, bleeding, calm, drunk, exhausted. Carry forward.
- **Appearance**: hair, wardrobe, makeup, props in hand. Don't let it drift cut to cut.
- **Emotional carry**: how did the previous scene leave them? They walk into this one carrying that.
- **Location continuity**: same set, same time of day, same weather unless we cut to a new location.

These never become a separate block in the HTML. They show up as concrete language inside the Characters and CUT lines.

### Camera language

Be specific. Lens, height, movement, motivation.

- "Low-angle 35mm dolly-in on Anna, slow push from waist to chest as she realizes."
- "Static 50mm two-shot, eye-level, locked off — lets the silence sit."
- "Handheld 24mm, follow Marco from behind as he walks into the kitchen — camera lags half a beat."

Motivate every camera move. The camera is a character; it has a reason to be where it is.

### Lighting and color

The Style Prefix locks the global look (contre-jour, natural-only, 60:30:10). Reinforce it inside each prompt with specifics: where the window is, where the sun is, what the haze is doing, what color is dominant in the frame. This isn't redundant — it's how Seedance knows where to put the rim light.

---

### Workflow

When the user gives you a script (or scene, or idea):

1. **Read it as a director, not a transcriber.** Find the dramatic shape. Where does the scene turn? Where does it land? Where does it breathe?
2. **Identify continuity anchors.** Who's in this? What do they look like? What do they carry from scene to scene?
3. **Block out scenes.** Number them 1, 2, 3… Each scene is one beat or location.
4. **Decide prompt count and length per scene.** Default: one 15-second beat per prompt. A 12-second moment still gets one full prompt — fill it with the breath, the look, the held silence after the line (or set its length to 12s). A 40-second confession = 3 prompts of ~15s (5a, 5b, 5c), or 2 prompts of ~20s with timed CUTs, or 5a + an extension 5b for one unbroken take. Honest assessment: how many beats does this moment actually need to land?
5. **Write each prompt** following the strict structure above. Style Prefix, Characters, Scene + Geo-spatial, CUT 1, CUT 2, etc.
6. **Generate the HTML** using the template approach below.
7. **Save to `/mnt/user-data/outputs/shotlist.html`** and present it.

---

### When the user comes back with revisions

This is critical: when the user asks you to change anything in the shotlist (rewrite scene 4, add an insert shot, split prompt 6 into two, change a character's wardrobe, add a new scene), you **re-generate the same HTML file with the changes applied**. Don't just describe the change in chat — update the document.

Read the previous shotlist if it's still in context or in `/mnt/user-data/outputs/`, apply the user's edits, and write the updated file back. Preserve scene numbering where possible (don't renumber everything if they only changed one prompt). Preserve the Style Prefix unless they tell you to change it.

The user's checkbox state persists in their browser via localStorage, so they don't lose their progress when you re-render the file (as long as scene numbers stay stable).

---

### HTML output template

The HTML structure below is the standard. Inline everything. The CSS aims for a clean, dark, readable directing-room aesthetic — easy on the eyes for long sessions.

Key requirements:
- Each prompt is in a `<pre>` block with monospace font and a "Copy" button
- The full prompt text (Style Prefix + Characters + Scene + CUTs) is the entire content of the `<pre>` — that's what gets copied to Seedance
- Checkboxes save to `localStorage` with key `shotlist-scene-{number}-done`
- Collapsible Style Prefix block at the top
- Scenes separated visually, scene number is large and clear
- The "scene description" line is a one-liner above the prompts — what happens in this scene at a high level
- Multiple prompts within one scene are clearly labeled (e.g., "Prompt 3a", "Prompt 3b")

Use this as the HTML skeleton — fill in `{{PROJECT_TITLE}}`, `{{STYLE_PREFIX_TEXT}}`, and the `{{SCENES_HTML}}` block:

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{{PROJECT_TITLE}} — Director's Shotlist</title>
<style>
  :root {
    --bg: #0e0e10;
    --panel: #17171a;
    --panel-2: #1d1d21;
    --border: #2a2a30;
    --text: #e8e8ea;
    --text-dim: #9a9aa2;
    --accent: #d4a259;
    --done: #4ade80;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    background: var(--bg);
    color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", system-ui, sans-serif;
    line-height: 1.5;
    padding: 32px 24px 80px;
  }
  .container { max-width: 980px; margin: 0 auto; }
  h1 {
    font-size: 28px; font-weight: 600; margin: 0 0 4px;
    letter-spacing: -0.02em;
  }
  .subtitle { color: var(--text-dim); font-size: 14px; margin-bottom: 32px; }
  .howto {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 14px 18px;
    font-size: 13px;
    color: var(--text-dim);
    margin-bottom: 24px;
  }
  details.style-prefix {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 14px 18px;
    margin-bottom: 32px;
  }
  details.style-prefix summary {
    cursor: pointer; font-weight: 600;
    color: var(--accent); user-select: none;
  }
  details.style-prefix pre {
    margin: 14px 0 0; padding: 14px;
    background: var(--panel-2);
    border-radius: 6px;
    font-family: "SF Mono", Menlo, Consolas, monospace;
    font-size: 12.5px;
    white-space: pre-wrap;
    color: var(--text);
  }
  .scene {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 20px 22px;
    margin-bottom: 18px;
  }
  .scene-header {
    display: flex; align-items: flex-start; gap: 12px;
    margin-bottom: 14px;
  }
  .scene-header input[type="checkbox"] {
    width: 20px; height: 20px; margin-top: 2px;
    accent-color: var(--done); cursor: pointer;
    flex-shrink: 0;
  }
  .scene-num {
    font-size: 18px; font-weight: 700;
    color: var(--accent); min-width: 56px;
  }
  .scene-desc {
    font-size: 15px; color: var(--text);
    flex: 1;
  }
  .scene.done .scene-desc { text-decoration: line-through; color: var(--text-dim); }
  .prompt-block {
    background: var(--panel-2);
    border: 1px solid var(--border);
    border-radius: 6px;
    margin-top: 12px;
    overflow: hidden;
  }
  .prompt-label {
    display: flex; justify-content: space-between; align-items: center;
    padding: 8px 14px;
    background: rgba(255,255,255,0.02);
    border-bottom: 1px solid var(--border);
    font-size: 12px; color: var(--text-dim);
    text-transform: uppercase; letter-spacing: 0.05em;
  }
  .copy-btn {
    background: transparent; color: var(--accent);
    border: 1px solid var(--border); border-radius: 4px;
    padding: 4px 10px; font-size: 11px; cursor: pointer;
    text-transform: uppercase; letter-spacing: 0.05em;
    font-family: inherit;
  }
  .copy-btn:hover { border-color: var(--accent); }
  .copy-btn.copied { color: var(--done); border-color: var(--done); }
  pre.prompt {
    margin: 0; padding: 14px 16px;
    font-family: "SF Mono", Menlo, Consolas, monospace;
    font-size: 12.5px;
    white-space: pre-wrap;
    color: var(--text);
  }
</style>
</head>
<body>
<div class="container">
  <h1>{{PROJECT_TITLE}}</h1>
  <div class="subtitle">Director's Shotlist · Seedance 2.5</div>

  <div class="howto">
    Tick scenes as you finish them — your progress saves automatically.
    Click the Copy button on any prompt to grab the full text (Style Prefix + Characters + Scene + Cuts).
    Want changes? Tell Claude what to revise and the file updates.
  </div>

  <details class="style-prefix">
    <summary>Global Style Prefix (applied to every prompt)</summary>
    <pre>{{STYLE_PREFIX_TEXT}}</pre>
  </details>

  {{SCENES_HTML}}
</div>

<script>
  // Persist checkbox state in localStorage
  document.querySelectorAll('.scene input[type="checkbox"]').forEach(cb => {
    const key = 'shotlist-scene-' + cb.dataset.scene + '-done';
    if (localStorage.getItem(key) === '1') {
      cb.checked = true;
      cb.closest('.scene').classList.add('done');
    }
    cb.addEventListener('change', () => {
      localStorage.setItem(key, cb.checked ? '1' : '0');
      cb.closest('.scene').classList.toggle('done', cb.checked);
    });
  });

  // Copy buttons
  document.querySelectorAll('.copy-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const pre = btn.closest('.prompt-block').querySelector('pre.prompt');
      navigator.clipboard.writeText(pre.textContent).then(() => {
        btn.classList.add('copied');
        const original = btn.textContent;
        btn.textContent = 'Copied';
        setTimeout(() => {
          btn.classList.remove('copied');
          btn.textContent = original;
        }, 1500);
      });
    });
  });
</script>
</body>
</html>
```

Each scene block in `{{SCENES_HTML}}` follows this pattern:

```html
<div class="scene">
  <div class="scene-header">
    <input type="checkbox" data-scene="3">
    <div class="scene-num">3.</div>
    <div class="scene-desc">Anna confronts Marco in the kitchen — first crack in their relationship.</div>
  </div>

  <div class="prompt-block">
    <div class="prompt-label">
      <span>Prompt 3a · 15s</span>
      <button class="copy-btn">Copy</button>
    </div>
    <pre class="prompt">[FULL PROMPT TEXT — Style Prefix verbatim, then Characters, Scene, CUT 1, CUT 2, CUT 3]</pre>
  </div>

  <div class="prompt-block">
    <div class="prompt-label">
      <span>Prompt 3b · 15s</span>
      <button class="copy-btn">Copy</button>
    </div>
    <pre class="prompt">[FULL PROMPT TEXT for the second 15-second chunk of scene 3]</pre>
  </div>
</div>
```

The `data-scene` attribute on the checkbox uses the scene number as a string. If a scene is split across multiple prompts (3a, 3b, 3c), there is still **one checkbox for the whole scene** — the user ticks scene 3 when all of 3a/3b/3c are shot.

---

### A worked example (so you see what good looks like)

User script: *"Anna comes home soaking wet from the rain. Marco is sitting on the couch, looks up from his book, doesn't say anything. She walks past him to the bedroom."*

This is a single scene — call it Scene 1. Honest beats: door opens, she crosses, he watches, the bedroom door clicks shut off-screen. That's a 15-second prompt if you give it the air it deserves — let her stand in the doorway for a beat, let the rain be heard, let his look land. One prompt is enough.

```
Style: 8K IMAX. Photorealistic — no 3D render, no game engine.
Lighting: Natural light only — contre-jour backlight, camera on shadow side, atmospheric haze throughout. Key light from sky and windows only. No artificial lightning.
[...full style prefix verbatim...]

Characters:
ANNA — late 20s, dark hair plastered to her forehead from the rain, soaked navy coat dripping onto the hardwood, mascara slightly smudged under her right eye, lips slightly parted from cold.
MARCO — early 30s, faded grey t-shirt, three-day stubble, paperback book open in his left hand, reading glasses low on his nose.

Scene:
A small Brooklyn apartment, evening. Living room opens directly into a narrow hallway leading to the bedroom. Rain audible against the window stage-right. Marco sits on the left end of a worn leather couch, facing camera-right. The front door is camera-left. Anna enters from the front door, water streaming off her coat. The space between them is roughly twelve feet.

CUT 1 — Wide static, 35mm, eye-level, locked off:
The front door swings open. Anna stands silhouetted in the doorway against the rain-blue street light, contre-jour, water visibly dripping from her coat hem. She doesn't look at Marco. She closes the door slowly with her back, eyes on the floor. Beat. Marco looks up from his book — a small head-tilt, no other movement.

CUT 2 — Medium two-shot, 50mm, slow push-in from couch height:
Anna walks across the frame, left to right, toward the hallway. Her steps leave wet prints on the hardwood. As she passes the couch, she does not turn her head. Marco's eyes track her — only his eyes, his head stays still. The book stays open on his lap.

CUT 3 — Close on Marco, 85mm, static, contre-jour from window behind him:
Marco watches her go. A single slow blink. His jaw shifts once. He looks back down at the book but doesn't read — his eyes stay on the same spot. Off-screen, the bedroom door clicks shut.
```

Notice: the script gave you 28 words. The prompt is detailed because the **directing** is detailed — blocking, eye-line, what each character is doing with their body, what the camera sees and when, what the light is doing. That's the job.

---

### Final reminders

- **English prompts only.** Even if the user writes to you in Russian or another language, the prompt text in the HTML is always English (Seedance 2.5 follows English prompts most reliably).
- **15 seconds is the default target (Seedance 2.5 allows 4–30).** Write each prompt to fill the length you set — design the cuts and beats to use all of it. Don't pad with empty static, but don't end early either. Over 15 s, time-stamp the CUTs. If the moment genuinely needs more, split across `3a`, `3b`, `3c`, or continue with a native extension.
- **Dialogue:** quote the exact line in the CUT where it is spoken, add a short voice direction ("low, hoarse") and "lips move only for the scripted line". About 3 words per second; leave the last ~2 seconds without speech.
- **Never write prompts for Seedance 2.0.** This skill targets Seedance 2.5 only.
- **One scene = one checkbox**, even if split across multiple prompts.
- **Continuity tracker, character anchors, pacing notes are not visible blocks** — they live in your head and surface as concrete language inside the prompts.
- **When revising, update the file** — don't describe changes in chat, write them into the HTML and re-present it.


=== FILE: higgsfield-film/modules/04-video-prompt-writing.md === (זהה ל-higgsfield-prompt-engineer/modules/04-video-prompt-writing.md)

=== FILE: higgsfield-film/modules/05-model-selection-and-parameters.md === (זהה ל-higgsfield-prompt-engineer/modules/05-model-selection-and-parameters.md)

=== FILE: higgsfield-film/modules/06-generation-run-protocol.md ===
# מודול 06 — פרוטוקול הרצה (טיוטה→גמר, קרדיטים, אישורים)

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 6. פרוטוקול הרצה מול המשתמשת (הליבה של הסקיל)

לכל beat בשוטליסט, בסדר:

1. **הצג:** "סצנה X, שוט Y — הנה הפרומפט, המודל, הפרמטרים וההערכה. נכסים: `@a`, `@b`, `@c`." **ממתינים ל"כן"** (כלל זהב 1). כל גלגול נוסף, תיקון או גמר בשלבים 4–5 הוא ריצה חדשה בתשלום: כרטיס הרצה ואישור חדש.
2. **טיוטה (480p):** באצ' של 2–4 טיוטות (`generate_video_batch`, Seedance 2.5 `resolution: 480p` — טיוטה זולה שאפשר לסיים תוך 7 ימים). בלי MCP: המשתמשת מריצה ב-UI.
3. **המתן ובחן:** `jobs_wait` (timeout ≤15 שניות לקריאה, חוזרים עד שמסתיים) → צפה בטיוטות (`show_generation_by_ids`). אבחן לפי סעיף 7 במונחי ראיות ("ראיתי ___, ולכן ___").
4. **תקן ברמה הקטנה ביותר:** Roll / שכתוב סעיף אחד / **עריכת שכבה** (7.5) / הארכה. טיוטה טובה ב-90% לא מגלגלים מחדש — עורכים.
5. **גמר:** הטיוטה הנבחרת עוברת לגמר עם `draft_job_id` + `resolution: 4k` + `bitrate_mode: high` — אותו טייק בדיוק, ב-4K, בלי ג'נרציה מחדש. (מודל בלי מנגנון טיוטה → מריצים ישר ברזולוציית הגמר אחרי שהפרומפט אושר בבדיקת Flash.)
6. **רשום ביומן הטייקים:** job id, מודל, פרמטרים, seed אם יש, מה נשמר + העבודה האחת שהטייק פותר. "הג'נרציה המנצחת חייבת להיות ניתנת לשחזור".
7. **עבור ל-beat הבא** רק אחרי אישור, וודא ש-frame הסיום מתחבר ל-frame הפתיחה הבא (או השתמש ב-`video_extension` מהטייק המאושר).

**הרצה דרך Higgsfield MCP — שלד קריאה (Seedance 2.5):**
```json
{
  "model": "seedance_2_5",
  "mode": "omni_reference",
  "prompt": "<Style Header + 16 sections>",
  "duration": 15,
  "aspect_ratio": "21:9",
  "resolution": "480p",
  "generate_audio": true,
  "medias": [
    {"role": "image_references", "value": "<media_id @hero>"},
    {"role": "image_references", "value": "<media_id @loc_x>"}
  ]
}
```
גמר: אותה קריאה עם `"draft_job_id": "<job>"`, `"resolution": "4k"`, `"bitrate_mode": "high"`. העלאת קבצים: `media_upload` → PUT → `media_confirm` (או `media_upload_widget`). תיקייה לכל סצנה: `create_folder` + `folder_id`.

---


=== FILE: higgsfield-film/modules/07-diagnose-and-repair.md ===
# מודול 07 — אבחון ותיקון טייקים

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 7. אבחון ותיקון

### 7.1 קריאת באצ'

- **כשל שחוזר בכל הגלגולים** → הבריף/הרפרנס אשמים.
- **פגם חד-פעמי כשהתנועה עובדת** → עוד גלגול, בלי לגעת בבריף.
- שפוט לפי ביט, לא לפי ג'נרציה: "פתיחה מווידאו 1 + ווייד מווידאו 2 + אינסרט מווידאו 3" זה תקין.

### 7.2 ארבע רמות תיקון — בחר בדיוק אחת

| רמה | סימן | פעולה |
|---|---|---|
| **Asset** | בעיית מראה/זהות חוזרת | הוסף/פצל רפרנס (רק אחרי שהכשל הופיע בפועל) |
| **Action** | הפעולה לא קריאה | חדד את הביט, אל תחליף סצנה |
| **Camera** | המסלול שטוח/משעמם | שכתב את תוכנית הכיסוי |
| **Roll** | פגם אקראי | גלגל שוב, זהה |

### 7.3 תבנית התיקון הממוסחר

```
Fix the prompt:
1) [desired visible state — not a prohibition]
2) [second change]
3) [third change]
```
+ אפשר פריים מסומן: "follow the green circle in the picture".

### 7.4 פתרונות לכשלים נפוצים

| כשל | פתרון |
|---|---|
| סחף מרחבי / גיאוגרפיה לא מחזיקה | בנה **סכמה**: מבט-על מסומן עם מרחקים ביחידות-אדם, צרף כ-`@scheme` ("position reference ONLY — do NOT render the marks") |
| רפרנסים לא מסכימים (חניה/פנים רכב) | ייצר וידאו "statics" רציף אחד והקפא ממנו פריימים בשמות לפי תפקיד |
| שינוי מצב לא נתפס | נכס וריאנט ייעודי + "switch to @X immediately after [event]" |
| המודל ממציא (דמויות מהשער, עיניים זוהרות) | גדר קשיחה ב-CONSTRAINTS: "NOTHING and NO ONE emerges from it", "NO eye glow" |
| תנועה מפורטת מדי נהרסת | "do NOT over-detail [mechanics] — keep it broad, real weight and gravity" |
| לוק נסחף | החזר תמונת-מוד כרפרנס במקום עוד פרוזה |
| פינאלה עמוסה | בלוקינג אחורה: ייצר את ביט האמצע קודם, סמן נקודת עצירה על הפלטה, בדוק שהיציאה אפשרית לפני אישור הכניסה |
| כתוביות / מוזיקה לא רצויות שנכנסו | הצהר "no subtitles, no background music" פעמיים (גוף + LOCKS); בטייק קיים — `video_edit`: "Remove the background music; keep dialogue, ambience and picture unchanged" |
| פנים "AI" גנריות | נוסחת ריאליזם: גיל, טקסטורת עור, 3–4 נקודות ציון בפנים, מבט, שיער, חומר הבגד, מבנה גוף |
| כמה אנשים נראים אותו דבר | פסקה/רפרנס נפרד לכל אחד + בגד, תפקיד, מיקום וקול קבועים + "never swap faces, voices or actions" |
| תפר בהארכה | פתח מהמצב הסופי הנצפה של המקור, ירש תנועה/מצלמה/סאונד, ושם את הגשר הפיזי |

### 7.5 תיקון בעריכה במקום ג'נרציה מחדש (חדש)

כשהקומפוזיציה והתזמון נכונים ושכבה אחת שגויה — **עורכים, לא מגלגלים**:

| מה שגוי | כלי | הערות |
|---|---|---|
| אובייקט/בגד/פרט אחד | Seedance 2.5 `video_edit` (מקור ≤20s עדיף) | נוסחה: מיקום + יעד מדויק + שינוי A→B + טווח זמן + רשימת "נשאר זהה" |
| אזור מוגדר בפריים | Editing Room Edit (`videoshop_edit`, תיבת `selection`) | 0.5–30s |
| התאורה | Editing Room Relight (`videoshop_relight`) | 1–4 אורות ממוקמים, קיפריימים, או אור מתמונה; `nudge` לתיקון קטן |
| זווית / תנועת מצלמה | Editing Room Camera Move (`videoshop_camera_move`) | `angles` + `render: edit` נשאר קרוב למקור |
| להחליף אובייקט מתמונה | Genjutsu (`hf_mult_replace_object` / `videoshop_genjutsu`) | 1–30 תמונות |
| להחליף שחקן | Isekai (`cameo`) | רק בהסכמת המצולמים |
| להמשיך / להקדים טייק | `video_extension` (`forward` / `backward`) | "Fully preserve the original; the new prompt applies only to the extension" |
| מעבר חלק בין שני טייקים | Seedance 2.5 עם שני הווידאו כרפרנס | שם נושא פיזי משותף (צורה/צבע/הסתרה/כיוון תנועה), בלי שינוי המקורות |

כלכלת טייקים (`seedance-25/troubleshooting.md`): **Keep** · **Fix in post** · **Edit** · **Re-roll** (עד 2–3 פעמים) · **Rewrite** (אותו כשל פעמיים = משנים מבנה, לא מוסיפים שמות תואר).

---


=== FILE: higgsfield-film/modules/08-post-qa-delivery.md ===
# מודול 08 — הרכבה, פוסט, בקרת איכות ומסירה

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 8. הרכבה ופוסט — צ'קליסט סיום

1. חבר טייקים מאושרים לפי סדר; מעברים חכמים כבר מהונדסים בג'נרציות (dust-out, פלאש לבן, black-in, יציאה mid-stride).
2. ספיד-ראמפ / הקפאות / מאץ'-קאט — **בעריכה** (לכן הכל נוצר בזמן אמת).
3. מוזיקה וסקור — **בעריכה** (לכן הכל נוצר SFX-only).
4. אפסקייל/ריפריים לפי פלטפורמות (9:16 / 4:3 / 21:9 — השווה זה-לצד-זה). כלי: `reframe`.
5. **ביקורת 5 מעברים, כל אחד בנפרד:** ① זהות (כולם מזוהים בכל חזרה) ② מוצר/רכב (כל הרפרנסים מתארים דבר אחד) ③ גיאוגרפיה (בלי טלפורטים/החלפת צדדים) ④ בלוקינג (מושבים, דלתות, כניסות/יציאות מסכימים בין שוטים שכנים) ⑤ סיפור (כל סטאפ מקבל פייאוף). צפייה אחת בלי עצירה קודם.

### 8.2 שרשרת הפוסט ב-Higgsfield (חדש — לפי הסדר)

| # | שלב | כלי | מתי |
|---|---|---|---|
| 1 | **הרכבה** | `/video-montage` (קאטים, חיבור קליפים, החלפת פסקול, כתוביות) · Editing Room · או פרמייר | תמיד |
| 2 | **אנהנס 1:1** | `/higgsfield-enhance-video` — Kling 4.0 `video-edit` עם פרומפט מתוזמן לכל שוט (`workflows/enhance-video.md`) | כשהמקור 480p/720p, או כששוטים ממודלים שונים צריכים טקסטורה אחידה. חלקים של ≤15s, קלט ≥720px, ~3.75 קרדיט/שנייה ב-1080p (הצעת מחיר 13.12.2026, 15s); משחזר את הסאונד המקורי ומתאים צבע לכל שוט |
| 3 | **אפסקייל בלי פרומפט** | `topaz_video` (עד 2160p) · `bytedance_video_upscale` (עד 4K) | כשאין צורך ברינדור מחדש |
| 4 | **ניקוי** | `video_deflicker` · `fps_boost` (24→60 למרוצים/גיימינג) | לפי צורך |
| 5 | **HDR** | `topaz_hyperion_2_5` (ProRes/H.265/EXR) | מסירה לפלטפורמות HDR / קולנוע |
| 6 | **סאונד** | `/sfx` — מפת קיוז מהפריים, Epidemic Sound קודם, `seed_audio` כגיבוי; מאסטר −14 LUFS (יוטיוב/אינסטגרם) / −12 (טיקטוק), ‏−1 dBTP (`workflows/sfx.md`) | תמיד, אחרי שהתמונה ננעלה |
| 7 | **דיבוב / שפה נוספת** | `/dubbing` (Seed Audio 1.5) · `voice_change` · Lipsync 3 (`sync_so`) | גרסאות שפה |

> **סדר קריטי:** תמונה ננעלת (שלבים 1–5) לפני סאונד (6–7). אנהנס של Kling מחזיר 24fps תמיד ולא שומר אודיו — לכן הסאונד אחרון.

---


## 13. בקרת איכות לפני מסירה — 6 בדיקות, אחת לכל צפייה

1. **מסלול מצלמה** — פעלים פיזיים בלבד; עקוב אחרי פרט על הסאבג'קט + פרט בסצנה.
2. **המשכיות עריכה** — עצור בכל קאט: "מה היה חייב לקרות עכשיו?"; דפוס קאטים חוזר באותו קושי = הראיה.
3. **פנים** — על השתקה; פה+לסת / גרון / עיניים+גבות פועלים יחד; קטן מדי = "לא חד-משמעי".
4. **גוף** — תנועה חוזרת ב-3 רגעים: כניסה/מגע/התאוששות; השתקפויות = רינדור שני של האמת.
5. **עולם** — עוגנים: אדם אחד, אובייקט, תנועה, מקור אור; נזק שנשאר.
6. **אספקה** — שפוט ברזולוציה/קרופ/מסך של השידור האמיתי.

פורמט הערה: **"I saw ___, so I would ___"** — ראיה, לא שם-תואר.

---


=== FILE: higgsfield-film/modules/11-animation.md ===
# מודול 11 — אנימציה

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 11. מודול ANIMATION

- לולאת סצנה: Claude כותב → Seedance מבצע → Soul Cinema (קיפריים, 4=0.48 קרדיט ב-2k; `credits` בהצעת המחיר מעוגל ל-4) + Seedream 5.5 / Nano Banana 3 (דפים/תיקונים) → **הווידאו הגמור של הסצנה הקודמת עובר קדימה כרפרנס**.
- כל סצנה ≤15s, נגמרת בפלאש לבן; הבאה נפתחת: `Extend @video1. Continue exactly from the white flash of the last frame.` היום זה מצב נייטיב: Seedance 2.5 `mode: video_extension`, `extension_mode: forward`, המקור כ-`video_references`.
- דף דמות מצויר: `/character-sheet` מסלול drawn (Anime, 2.5D, Classic/Painterly 3D, CGI, Noir 3D, Classic/Painterly 2D…). דמות מצוירת חדשה: `nano_banana_2_1`.
- "תיאור טקסט נסחף בין ג'נרציות — רפרנס וידאו לא." 3 קלטים לכל סצנה: פרומפט + קיפריים + הווידאו הקודם.
- אובייקט חוזר = Prop Sheet אורתוגרפי (front/side/back/top) בסגנון הסצנה.
- קפיצת סגנון קיצונית = דף דמות חדש בסגנון היעד לפני הסצנה.
- **סגנון = דקדוק:** כתוב את מכשירי הפורמט בשמם (קאנג'י SFX + קווי מהירות + סקרינטון במנגה; פיזיקת אצבעות בלואו-פולי; טביעות אצבע והמסה בקליי) — אחרת מקבלים פילטר, לא פורמט.
- קיפריים = פרומפט זעיר (סגנון+סאבג'קט+סביבה, enhancer on); סצנה = בלוקי ביטים מתוזמנים ("0–4s… 13–15s") + בלוק סגנון + `2.35:1, 24fps`.

---


=== FILE: higgsfield-film/modules/13-previz-3d.md ===
# מודול 13 — פריוויז תלת-ממדי (3D Jutsu)

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 14. מודול PREVIZ — 3D Jutsu (חדש)

כשהגיאוגרפיה קריטית (מרדף, קרב, פינאלה עם הרבה כניסות/יציאות, או זוויות רבות על אותו חלל):
1. טען `/3d-jutsu` (`workflows/3d-jutsu.md`). בנייה ועריכה ורינדור — **חינם**; רק ג'נרציית AI מהרינדור עולה קרדיטים.
2. בנה בלוק-אאוט בסקייל מטרים: מצלמת המסירה (`CAM_main`) + אור key + fill. שמות לפי תפקיד (`HERO_`, `ENV_`).
3. רנדר פריים EEVEE קטן מכל סט-אפ → הוא ה-`@scheme` (מחליף את הסכמה המצוירת של 7.4) או `start_image` לשוט.
4. `scene_builder_3d_generate_video` = Seedance 2.5 עם הרינדור כפריים פתיחה — "white-model → live action" (`seedance-25/white-model-storyboard.md`: להחליף כל מודל לבן ולאסור חומר לבן ומדריכי viewport).
5. זוויות חדשות של לוקיישן מצולם: `/3d-jutsu/references/location-new-angles`.


=== FILE: higgsfield-film/modules/15-cinema-studio.md ===
# מודול 15 — Cinema Studio 4.0 / 3.5

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 16. Cinema Studio 4.0 — בקרות צלם (חדש)

כשהמשתמשת רוצה "מראה של מצלמה/עדשה/תקופה מסוימת":
1. **מזהי הבקרות (`era_id`, `camera_model_id`, `camera_lens_id`, `camera_aperture_id`, `pacing_id`, `genre_id`, `light_id`, `color_palette`) לא מתפרסמים ב-API** (נבדק 13.12.2026). **לעולם לא ממציאים מזהה** — משאירים null ומביימים את המראה בפרומפט, אלא אם המשתמשת העתיקה מזהה מהממשק של Higgsfield.
2. **תאורה כן נשלטת:** `light: custom` + `light_custom` — רשימה מסודרת, המקור הראשון הוא ה-key (26 כיוונים: top / left / back / top-left…, עוצמה, צבע). מתרגם 1:1 את ערכי הקלווין והסטופים של 4.5.
3. אותן הגדרות בכל שוטי הסצנה. עד 1080p, בלי מצב טיוטה — גמר דרך 8.2 (Enhance / upscale).
4. **רק ב-Cinematic Studio 3.5 יש ערכי לוק מפורסמים:** `camera_style` (9), `light_scheme` (6), `color_grading` (8) — ב-`models.md`; עד 6 פרומפטים לשוט; חובה `prompt_language: en` (ברירת המחדל סינית).


=== FILE: higgsfield-film/modules/16-field-notes.md ===
# מודול 16 — הערות שטח מה-workflows הרשמיים

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 17. הערות שטח מה-workflows הרשמיים (חובה לדעת)

- **עלות Seedance 2.5:** ‏16 / 7 / 3 קרדיט לשנייה ב-1080p / 720p / 480p (4K: 28; הצעת מחיר 13.12.2026, 10 שניות, 16:9). טיוטה + גמר ≈ פי 1.19 מרינדור ישיר — משתלם כשמשווים 2–4 טיוטות לפני גמר, לא כשהפרומפט כבר מוכח.
- **Seedance מחזיר בערך שליש מאנרגיית המצלמה** של הרפרנס: כתוב את התנועה עם עוצמה ("fast handheld push-in", "hard shaky tracking") והוסף את השאר בעריכה (shake / punch-in).
- **חותמות זמן בפרומפט הן רמז לסדר, לא תזמון מדויק** — מחוות הגיעו באיחור של פי 1.5–2.7 בחלק מהטייקים. בוחרים נקודות חיתוך מהטייק עצמו.
- **פלייטים (רקע בלי אנשים):** `generate_audio: false`, בלי `audio_references`. **Soul Cinema צייר אדם ב-6 מתוך 8 פלייטים** למרות "no people" — בדוק כל פלייט. לכל לוקיישן פלייט נפרד, נכנס כ-`image_references`; לעולם לא נותנים ל-Seedance להמציא לוקיישן מטקסט בלבד.
- **Kling (Enhance) ו-Seedance מוציאים 24fps.**
- תקצירים מלאים: `workflows/katana.md`, `short-drama.md` (Happy Wan Prime, 4–44s, 12 חלקי פרומפט), `ugc-video.md`, `ad-multiplier.md`, `dubbing.md` (`seed_audio_1_5`, דגימות קול ≥5s), `genjutsu.md`, `video-editing.md`, `video-montage.md`, `enhance-video-brief.md`, `models-detail.md`.


=== FILE: higgsfield-film/modules/17-model-prompt-cards.md === (זהה ל-higgsfield-prompt-engineer/modules/17-model-prompt-cards.md)

=== FILE: higgsfield-film/references/prompt-bank.md === (זהה ל-higgsfield-prompt-engineer/references/prompt-bank.md)

=== FILE: higgsfield-film/references/community/blog-digest.md ===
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


=== FILE: higgsfield-film/references/higgsfield-2026-12/MODEL-GUIDE.md === (זהה ל-higgsfield-master/references/higgsfield-2026-12/MODEL-GUIDE.md)

=== FILE: higgsfield-film/references/higgsfield-2026-12/models.md === (זהה ל-higgsfield-prompt-engineer/references/higgsfield-2026-12/models.md)

=== FILE: higgsfield-film/references/higgsfield-2026-12/workflows/3d-jutsu.md ===
# Higgsfield workflow: /3d-jutsu — digest

Hosted, revision-controlled 3D scene built with Python (bpy 5.2) through
`scene_builder_3d_*` tools. **Free to build/edit/render**; only AI image/video made
from a render spends credits. Alternatives: Blender Studio (rented GPU, billed per
second, `/gpu`) or the user's own Blender (`/scene-builder`). Ask the route once.

## Why a director cares
- **Blocking previs / "white model"**: build the set at metre scale, place the
  delivery camera, render EEVEE frames → use as Seedance 2.5 start frame
  (`scene_builder_3d_generate_video` = Seedance 2.5 with the render as start frame)
  or as a layout reference.
- **New angles of a supplied location**: load `/3d-jutsu/references/location-new-angles`
  (camera calibration, hidden layout, shot acceptance) — fixes the "reverse view"
  and spatial-drift problems.
- `3d_jutsu_angles` image model (Seedream 5.0 Pro) for angle stills.

## Loop
get_project → query_python (inspect, free) → run_python with `revision` +
`expectedSceneSequence` guards and a stable `operationId` → on conflict re-query, never replay.
Name by role (`HERO_`, `ENV_`, `CAM_main`, `LGT_key`). Blockout first: delivery camera +
key + fill (Sun/Spot/Point; Area lights drop in viewer/GLB). Gates: silhouette →
proportion → depth → contact → camera read (small EEVEE render) → detail.
Publish renders via `artifacts.file(...).publish()` (≤8 files/op). Models only from the
curated catalog (`search_assets` → `import_asset`). Show with `scene_builder_3d_show_scene`.


=== FILE: higgsfield-film/references/higgsfield-2026-12/workflows/dubbing.md ===
# Dubbing / Redub (`/dubbing`, alias `video-redub`) — digest

Source: `/dubbing` v2.0 + references `seed`, `new-voices` (read 2026-12-13).

## What it is
Redub a **finished video's** dialogue with **Seed Audio 1.5** (`seed_audio_1_5`) with the picture attached. Nothing else is generated (no picture/music/scenes). No video -> say the redub needs the video and stop. Supports: plain redub / better acting, supplied voice samples, keep or remove original music/effects, stems, translation into another language (keeps the same characters' voices unless new voices requested).

## Route choice
- **Studio dub** (default): plain redub, improved acting, user voice samples, keep/edit original music/SFX, stems, translation keeping cast. New voices **plus** original soundtrack -> studio dub with designed voices.
- **New voices route** (`/dubbing/references/new-voices`): explicit new cast without mixing/sample needs (incl. translate into new voices). One take covers the full clip (61 s clip came back in one take with all 11 lines). Prompt includes voice direction and every spoken line quoted in order, plus named wordless sounds (laugh, hum, gasp). Media: only full video as `video_references`; no audio refs, no preset voices. Do **not** say "no music" — Seed's own soundtrack is delivered (original music/SFX replaced; say so). Mux with original picture at -14 LUFS / -1 dBTP (loudnorm two-pass, `ebur128=peak=true` measure, -14 ±0.5 LUFS), AAC, trim overrun.

## How it runs (studio dub)
- **Unattended**: ask nothing, no checkpoints; state the plan in the first status (speakers, language, number of parts and Seed jobs, quote) and run to delivery; every autonomous choice goes into the report.
- Audio split via `separate_stems` (Demucs): voice + "bed" (everything else). Seed's own sound design is never used — only Seed's voice stem.
- **Remove music / remove SFX** only on request, one per redub: four-stem split (`mode:"four"`: vocals, drums, bass, other). Remove music keeps `drums`; remove SFX keeps `bass`+`other`. Approximate (rain/door slams can land in vocals); report it.
- **Casting order**: user-supplied matched voice sample first -> for a recast character, design a voice -> for a kept voice, cut a sample from the original dialogue. <1 s usable speech and no sample -> design and flag.
- **Credits**: ~0.5 credit per second of clip per take (10 s = 5.2, 61 s = 29); two takes per part. Request covers first takes, retries of failed takes, one new round per failing part; after that best take stands, flagged.
- **Failed takes**: only plain `failed` resubmitted on identical params (~1 in 9 fails silently; ~1 in 5 on non-English; max 3 submissions per take). `nsfw`, `ip_detected`, `canceled` are never resubmitted. Real (non-generated) footage often rejected by moderation (3 of 5). Failed/moderated jobs refunded. ~12 concurrent jobs max, beyond -> 429 `rate_limit_reached` (nothing charged; wait minutes).
- Queues: ~5 min before render typical; 45–50+ min observed for a 12-job burst.

## Redub rules (Dias's rules)
- Seed Audio 1.5 with picture attached.
- **Lines as spoken in the video**, not the script: transcribe every original line and diff vs the script; quote the video's words incl. odd grammar; a moving mouth on screen is a line; stage directions a TTS read over a closed mouth stay out (flagged).
- Under the new voices plays the video's own sound; only voices change; levels reset on new voices.
- **Fix in takes, not the mix**: new round for a failing part or splice a missing word from the other take with pitch matched. No looped room fills.
- Re-run masking floor and gate B on every redub.
- **Dialogue dips**: bed dips only as far as needed to sit ≥8 dB under the line, max 6 dB; none if already 8 dB under. Cosine curves ≤10 dB/s: down from ~0.8 s before first word, back up over ~1.5 s from 0.3 s after last word. Lines <2 s apart = one dip; curve moves only in gaps, never under a word or starting/ending on a hit. Any other level change ≤20 dB/s, ≥0.8 s.
- **Delivery master**: -14 LUFS / -1 dBTP measured on the encoded file; two-stage 4x-oversampled limiting. Final = picture + new voices + bed; stems at 48 kHz from t=0.
- From builds: every prompt says "no music"; one voice per character across parts; voice samples as `audio_references` (`@AudioN`, ≥5 s; 0.3–3 s samples made every take fail) — designed-in-prompt voices drift (likeness held 0.06–0.33 across chunks). Parts cut on dialogue gaps; videos >34 s go in parts ≤20 s cut in pauses, 1 s overlaps. Two takes per part, picked on measurements (every word present, lip sync). Bus notches (-3 dB @ 500 Hz & 3 kHz) only where gate B fails.

## Seed Audio 1.5 call (tested)
```json
{ "index": <part*10 + 1|2>,
  "params": { "model": "seed_audio_1_5", "prompt": "<part prompt>",
    "medias": [ {"role":"video_references","value":"<clip id>"},
                {"role":"audio_references","value":"<@Audio1 sample>"},
                {"role":"audio_references","value":"<@Audio2 sample>"} ],
    "format": "wav", "sample_rate": 48000, "batch_size": 1 } }
```
- Up to 6 requests per `generate_audio_batch` (2 takes × 3 parts). Samples must be in the request's own `medias` in handle order (elsewhere -> refused). `batch_size: 2` returned one file but billed ~2× — never use it.
- Limits: ≤6 `audio_references`, 1 `video_references` per request. Voice details box 650 chars, script 2000, margin 100. Prompt up to 2.5k chars passed. Top-level `voice_style` refused for designed voices — designs go at top of prompt.
- `mode` also has `video_translation` (forbids prompt -> unusable) and `stem_separation` (failed once).
- Effects-only prompts failed 3/3 — give one quoted word outside the used range.
- Upload filter can reject clips (e.g. hands on a bodice) — blurring lower frame passed.
- Voice description with a sample: "exactly the voice of @AudioN: the same timbre, pitch, accent and the same manner of speaking: this character's own rhythm, intonation and mannerisms as in @AudioN." Short form for ≥3 samples: "exactly the voice of @AudioN: same timbre, pitch and manner of speaking."
- Requirements line: "Microphone recording: close, dry, clean dialogue. Speak only quoted dialogue, word for word; never read labels, times or notes. Same voices throughout. No music." Each line's `how` = that moment's emotion only (not the character's manner — that comes from the sample).

### What Seed does on its own
- Older takes appended "This audio was generated with AI." (~2.6 s past the clip); Dec 2026 dev takes didn't. Always trim to clip.
- Lip-syncs any moving mouth; unscripted mouth movement -> mumbles. On-screen lines land within ±0.25 s.
- Designs a score when picture attached despite "no music" (narrated montage 8/8 got score) — why only the voice stem is used.
- Corrects grammar ("men" for "man").
- Each take redesigns voices (pitch 0.93–0.97× between takes) -> splices need pitch matching.
- Whispers ~10 dB under; Seed parts 5–8 dB hotter than original, warmer -> normalize per part to original loudness.
- Wordless sounds (hums, laughs, gasps) vanish unless added as `vocal` events (`vocals.py detect`); with them all 4 takes voiced them.
- Languages: de, ja, ru, es, fr, ko tested (23 of 24 redubs/translations completed). Translated lines kept close to original length (mouth sets timing).

## Pipeline (sandbox, scripts in `$HF_WORKFLOWS/dubbing/scripts`)
P1 `prep.py audio` -> `separate_stems` (two/four) -> `prep.py stems --lang` -> `prep.py picture` (contact sheets, cuts). No speech -> deliver as-is.
P2 `speakers.py` (from prompt quotes, else pitch — pitch guess was wrong in 8/8 runs) + `video_analysis_create` asking who says each line (named all 12 lines correctly in tests); fix `speakers.json` by hand before cutting samples.
P3 `vocals.py detect` wordless sounds.
A1 `voice_ref.py` samples, `plan_parts.py`, write `spec.json`, `seed_parts_designed.py`.
A2 `cut_parts.py`, upload clips, two takes per part via `generate_audio_batch`.
A3 `takes.py trim/join`, `separate_stems`, `takes.py unjoin`.
A4 `evaluate_takes.py` -> `picks.json` (RESCUE/MUTE/SPLICE).
A5 `seed_voices.py`, `vocals.py restore`.
A6 `redub_mix.py`, `mix.py ... gate_a dip master gate_b` (gate FAIL blocks delivery).
Deliver: `Redub/<name>.mp4` (H.264+AAC) + zip of stems (voices, dipped bed). Report: speakers & source, voices, language, parts, bed, checks, wordless sounds, parts kept original, credits, what to listen to.


=== FILE: higgsfield-film/references/higgsfield-2026-12/workflows/enhance-video-brief.md ===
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


=== FILE: higgsfield-film/references/higgsfield-2026-12/workflows/enhance-video.md ===
# Higgsfield workflow: /higgsfield-enhance-video — digest (Kling 4.0 1:1 upscale)

Use for: take a 480p/720p draft (e.g. Seedance 2.5 draft) to 1080p while keeping it the
SAME footage. Not for prompt-free upscales (use `topaz_video` / `bytedance_video_upscale`).

## Known behaviour (tested Nov 2026 on nine 480p Seedance 2.5 drafts)
- Call `kling4_0`, `mode: video-edit`, `resolution: 1080p|720p`, `duration` whole
  seconds, aspect 21:9/16:9/9:16/1:1/auto, media `video_references`.
- **Input short side must be ≥720 px** (432 px drafts fail) → Lanczos pre-scale.
- **Parts ≤ ~15 s.** A 30 s pass drifted ~1 s mid-clip; two 15 s halves held.
- Output always **24 fps** (30 fps in → 24 out). 21:9 → 2200×940; 9:16 → 1080×1920.
- **Colour is not held** per shot (one shot 17 levels darker) → per-shot colour match
  back to source (luma percentiles + chroma mean/spread) brings gaps under 2 levels.
- **Detail needs words:** header must ask for "crisp native detail, no blur or
  softness"; a flat/log look is tone only, never soft detail.
- **Sound unreliable** → put source audio back.
- Prompt ≤ ~2,840 chars (header ~1,200 + block ≤ ~1,650).
- Cost (live quote 2026-12-13, Kling 4.0 `video-edit`, 15 s): 1080p ≈ 3.75 credits/s (56.25 per 15 s); 720p ≈ 2.5/s (37.5 per 15 s).
- Fidelity: SSIM 0.76–0.89 (avg 0.83); faces, logos, dialogue held on all nine clips;
  typical miss = a cut a few frames late. Kling accepted fight/fire footage FLUX refused.

## Steps (all in `sandbox_exec`, scripts in `$HF_WORKFLOWS/higgsfield-enhance-video/scripts`)
1. `prep.py <video> [--res 1080p] [--split …]` → parts, contact sheets, detected cuts,
   Whisper transcript, tone report, cost estimate.
2. Write a **timed 1:1 block** per part (read `/higgsfield-enhance-video/references/brief` (קובץ בשרת Higgsfield, נטען ב-get_preset_instructions) first): every shot
   with time range, camera move, acting beats, dialogue word-for-word in original
   language, every readable text spelled exactly, "no captions or subtitles" if none.
3. `build_prompt.py` → header + block per part.
4. Upload parts, `build_prompt.py --media 01=<id>` → `batch.json`.
5. Quote estimate, run `generate_video_batch`.
6. `jobs_wait`, `fetch.sh`.
7. `finish.py` → retime shots back onto source cuts (≤20 %), colour match, join,
   restore source audio; QA: report.txt (SSIM, cut offsets), grid.jpg, compare.mp4.
8. Deliver final + compare with output size, SSIM and credits.
Rules: describe what the video SHOWS (not intent); no camera/lens brands, film titles
or real names; re-run a part if length off >1 frame or a cut off >2 frames.


=== FILE: higgsfield-film/references/higgsfield-2026-12/workflows/models-detail.md === (זהה ל-higgsfield-prompt-engineer/references/higgsfield-2026-12/workflows/models-detail.md)

=== FILE: higgsfield-film/references/higgsfield-2026-12/workflows/sfx.md ===
# Higgsfield workflow: /sfx (video sound design) — digest

Deliver the same video with SFX on their frames, original audio kept, mastered to the
platform: YouTube/Instagram/Facebook −14 LUFS, TikTok −12 LUFS, true peak −1 dBTP.

## Cue map first
1. Hard cuts via ffmpeg scene detect (`select='gt(scene,0.3)'`).
2. `video_analysis_create` asking for timestamps (2 decimals) of impacts, motion
   starts/stops, camera moves, objects appearing, every text appearing, UI changes,
   clicks, transitions, environment per shot.
3. `cues.json`: at, event, sound, role (hero/detail/ambience/transition), why
   (FACT frame or CONTEXT reason), layers.

## What gets a sound
- Only where the picture asks; no whoosh on a plain hard cut; one movement = one sound.
- Every text that appears is voiced (tick/pop/type).
- Repeated actions counted one by one.
- Every story beat with consequence = **hero, 2–3 layers from different families**
  (low thump + mid crack + high debris tail). A hero is never only low (phones drop <250 Hz).
- Every burst its own hit; destruction leaves debris from ~0.2 s after the hit.
- One mouth, one voice — never double a voice the video already has.
- Each place gets its own ambience bed; let beds overlap cuts slightly; no chatter
  beds under speech; never reuse the same file for two events.

## Sources
Epidemic Sound library first (`search_sound_effects` 2–4 noun words, `download_sound_effect`
quality high; no credits; new download per delivered version). Fallback:
`generate_audio_batch` model `seed_audio`, one isolated sound per request:
`<sound>, <material and size>, <distance>, <dry or space>, isolated, no music, no voice, about N seconds`.

## Mix (`mix_sfx.py plan.json`)
Hits ON their frame, never earlier (shift by library lead-in). Level ladder: biggest
hero −2…−4 dB; other heroes 1–3 dB under; hero extra layers 4–8 dB lower; details
−12…−18; ambience −18…−24 with 0.3–0.5 s fades; effects 17–23 dB under speech; story
hit 2–4 dB above music. Check ±1 LU and ≤ −1 dBTP before delivery.


=== FILE: higgsfield-film/references/higgsfield-2026-12/workflows/short-drama.md ===
# Short Drama (`/short-drama`) — digest

Source: `/short-drama` (v2, "Run id" header) + references `clips`, `pictures`, `styles` (read 2026-12-13). Other refs: `script`, `auto-edit`. Previous version available as `/short-drama-classic` (Seedance clips, drafts) — only if the user asks for "the old way"; never offered.

## What it is
One short-drama episode (vertical/horizontal/square) made in the chat from a script or idea: look picked from a gallery -> staged plan -> face, outfit, sheet per character + location + prop pictures -> multi-shot **talking clips with native audio** -> one levelled film -> optional edited film (tighter cut, name cards, subtitles, music score). Every step gated by sandbox `check.py` printing `OK`.

## Key limits
- Per run/episode: ≤8 character pictures, ≤4 locations, ≤4 props; clip 4–44 s; film ≤180 s; at most one clip per started 15 s of film. Every speaking/acting person is a character (over 8 -> mark `lead`, others `picture: "words"`).
- Longer scripts: one episode (or part of ≤3 min) at a time, sequentially in the chat; later episodes keep the same `style_id`, `aspect_ratio`, people.
- Defaults: `9:16`, look `realism_cinematic`, script's language for spoken lines.
- Formats: clips & film use plan aspect; location/prop/sheet pictures 16:9; faces & flat-lays 3:4.

## Models (locked)
- **Clips: `happy_wan_prime`**, `mode: "generate"`, `resolution` = chosen quality (480p / 720p / 1080p, made directly — no drafts/finals), `generate_audio: true`, plan `aspect_ratio`, `duration` whole seconds 4–44. Up to 50 image references (`image_references` role), video role `video_references` for extensions. Character reference is always the sheet, never a face alone.
- Approx price: clip **1.5 / 3 / 6.5 credits per second at 480p / 720p / 1080p** (same for extensions). Episode of ~2 min: ~200 (480p), ~400 (720p), ~800 (1080p) credits; pictures ~30 credits; music score ~8 credits per 2 min.
- Face: `soul_2`, 3:4, quality 2k, no refs. Outfit flat-lay: `soul_2`, 3:4, 2k. Sheet: `seedream_5_5`, 16:9, resolution 2k, refs face job then outfit job. Location: `seedream_5_5` 16:9 2k, no refs (prompt in Chinese). Prop: `seedream_5_5` 16:9 2k. Reverse view / state variant: seedream_5_5 edit of the chosen location. Drawn/3D looks: sheet straight from text on seedream_5_5 (no face/flat-lay).
- Before first paid call, `models_explore get` each model; if `happy_wan_prime` can't be read or lacks mode `generate`/video role, say the film can't be made and stop.

## Flow and stops
0. Onboarding: welcome + up to 4 questions (What do you have: script / idea / nothing; Quality 480p (rec) / 720p / 1080p; Mode step-by-step (rec) / full auto; Edit: tighter cut+name cards+subtitles (free, rec) / + music score / subtitles only / none). Script saved verbatim via `check.py script-save`. Second screen after reading the script: look gallery (`get_presets {"source":"short_drama","preset_id":...}`) then format (9:16 rec / 16:9 / 1:1), ages of unclear people, episodes count. Vision test once (`check.py vision-test`).
1. **Plan (stop 1)**: load `script` ref; stage every scene; `check.py plan` until OK; quote one of each kind; plan screen with length, clips, people, scenes, "Changed from your script", Cost; ask "Make it?".
2. **Pictures (stop 2)**: faces/outfits/locations/props in one `generate_image_batch` (≤12), then sheets; `jobs_wait` ≤12 jobs; safety look via `check.py stage`; show all with `show_generation_by_ids`; ask to make clips.
3. **Clips**: write clips, `check.py lines` (paste reference + Continuity lines), `check.py clips` until OK; send via `generate_video_batch`; extensions only after parent completes.
4. **Film**: `assemble.py` (scales to first clip's frame at 24 fps, levels loudness, hard cuts, peak limiting; no music/transitions/titles/subs); upload; `show_result` action `short_drama`; `register_result` kind `short_drama` with `run_id`.
5. Changes (stop 3): remakes only on user's request (`check.py redo`), always re-quoted.
6. Edited film (auto-edit ref): tighter cut, name cards, subtitles, music.

Money: plan yes pays pictures; pictures yes pays clips. Every request `count: 1`. Never resend a request of unknown outcome (check `show_generations`). Every call carries `run_id` in params. Paid files emitted by check.py and sent by reference (`{"requests":{"ref":"sandbox:/...#/requests"}}`).

## Safety ("Who can be in it")
- Protected = no stated age and not a presented adult, stated age <18, creature/undefined kind. Ages only from the script or user's own words, never assigned. Presented-adult roles from a closed list (doctor, nurse, lawyer, CEO, police, parent of a named child, Mr./Mrs./Dr. …).
- Protected people: basic-level prompts, fully dressed, no romance/kiss/embrace/proposal etc.; in romance scenes shots state distances. Three safety questions on every take showing them (underwear/revealing; kissing/intimate; sexualised framing). Any yes/not sure -> take not used.
- No nudity/sexual content for anyone; no real people/celebrities; no brands user doesn't own; names that are famous titles trip `ip_detected` -> use descriptive names.

## Clip directing rules (clips reference — highly reusable)
**Episode map**: hook right after the first establishing shot, open inside the most charged action/line (never a calm arrival); each scene's `decisive_line`; cliff at the end on the open question. Punches only on the script's jolts: ≤1 speed ramp per started 45 s, ≤1 dutch angle per started 90 s, ≤1 punch per started 15 s.

**Grouping**: one place per clip, 4–44 s whole seconds (aim 20–44). Change of place = cut between clips. Split long scenes only after a completed line on the listener's reaction; next clip opens on the other character, same people/sides/postures, first shot differs by subject and ≥2 size steps. Establishing shot 1–2 s no line at a location's first appearance; enclosed places never empty (someone enters within 1–1.5 s). Last line ends 2 s before clip end. Scene-ending clip: ~1 s action/reaction + ~1 s on last speaker's face. Cliff: +3–4 s after last line, reveal once, slow push-in 2.5–4 s on the deciding face, one quiet second, cut before an answer. Fight: 2–3 s per exchange, 6–12 s total. Big effect 3–6 s in 2–4 shots.

**Shot design**: most shots 1–2.5 s; 0.8–1.2 s only at peaks; none <0.25 s; up to ~4 s only for one continuous move / one sentence + listener beat / kiss or embrace. ≤15 shots in a 15 s clip, +1 per extra second. Longest shot on the turn. One readable event and ≤2 actions per shot; ≤1 key action per 1.5 s. Speaker's mouth free while speaking. Walk ≤4 s = one riding shot; longer = 2–4 "Jump cut:" shots of 1.0–1.2 s.
- Size ladder: full, medium_wide, medium, medium_close, close, extreme_close. A face carrying a line/reaction is close enough to read, name the bottom frame edge ("cut at the collarbones"). ≤5 s without a close/extreme_close. Nothing with a person wider than medium except the establishing shot and one wide (1–2 s, no line) per scene. Inserts ~1 s, rarely >1 per clip. Consecutive shots of one person change angle and ≥2 size steps.
- Lines play on the speaker; cut to listener only on scripted reaction or once per scene on the decisive beat (0.5–1 s, mouth closed). Never stack silent faces.
- Positions by screen side and depth (near/middle/far), never character's own left/right; keep sides; state distances.
- **Eyelines never meet the camera**; looked-at person off-frame on the eye side or soft near shoulder; faces three-quarter/profile; say which side eyes pass the lens. ≤2 sharp faces per frame. Height follows power: slightly low on who presses, slightly high on who loses ground.
- Camera: **never zoom**. Allowed: travel ahead/behind a moving body, handheld in heated exchanges, slow push-in when a line lands, pull-out on a shock, tilt/crane with a rising/falling body. Static on a person is rare.
- Every shot line opens in motion, names what each body does ("listens" is not an action), names everyone else in frame by side/depth (or what's behind the subject — an unnamed frame gets invented people). Never name feelings, breaths, sighs, gasps, sobs, blushes, flinches, flawless skin, wet eyes, readable text.
- **9:16**: stage in depth/height, faces centred, faces in close (never medium_close), extreme_close = brows to lips; wide = tall slice of place; travelling body centred; never pan/track sideways/arc. **16:9**: side-by-side two-shots OK, medium_close OK, pans/tracks/arcs OK. **1:1**: balance around centre, negative space, short pans only.

**Timed speech**: Audio window = words/3 s (+≤0.5 s); heated up to 3.5 words/s (faster refused). Spare seconds get filled with invented/repeated words — plan tight; >6 s without a line needs a named wordless beat. Next line 0.1–0.3 s after; after reaction ~1 s; after action 1–2 s. Delivery = one short manner, constant ("clipped and cold"), never sharing a word with the line. Parentheticals never quoted. A 4+ word line quoted in one clip only. Shot lines never quote and never use say/ask/answer/call/cry out. Thoughts = inner voice, lips closed. Narrator: one fixed voice, `Narrator voice-over (a calm, gender-neutral adult narrator), 2.0-6.5s, heard over the picture, no one on screen says it: "…"`. No speed ramp under dialogue. **No on-screen text requests** except on a named prop with that text in its picture prompt.

**Voice consistency**: the model performs voices with no audio refs — only words keep them the same. Voice card (`characters[].voice`, e.g. "woman, 24, soft low alto, light Californian accent, quiet and even") written once per clip on the speaker's first Audio line, unchanged across clips; off-screen lines repeat sex+age each time.

**Prompt order** (English; ≤20,000 chars, aim ≤13,300; shot line ≤55 words, reference line ≤35, cast line ≤170; refer to pictures as "image reference N", never @tags):
1. Sound line: `STRICT RULE: Absolutely no music, only diegetic sounds.` (no line: `...; no one speaks.`; narration: `...and the narrator's voice-over.`)
2. Style line (look's fixed line) + scene light sentence (key source, where it falls, what stays dark; grade; air), identical across the scene's clips. Night scenes name no colour.
3. Look line (live action): `Framed on the rule of thirds, with a light anamorphic lens character: softly oval out-of-focus highlights in the background, and a fine 35mm film grain.`
4. Reference lines `Image reference N (kind Name): Name, face, hair, body and clothes 100% as in the reference.` + `Continuity:` line (from `check.py lines`). Never re-describe what a picture shows (a second description is drawn as a second version).
5. Cast line `In frame only: …` + geography, ending `Eyelines never at the camera.`
6. Opening state (stances, distances).
7. Speech budgets: `Mira speaks aloud 2 times between 1.6s and 10.3s and never again; silent before…` + who never speaks.
8. Intention sentences (≤30 words; drive from excitement, perseverance, inspiration, willpower, grit, zeal, tenacity, persistence, resilience).
9. Pace line (never ask for stillness/holds).
10. Shot lines `S1 0.0-2.5s · size, camera, height, movement · action`, timed sound events.
11. Audio: `All speech is in English. Only the words inside double quotation marks are ever spoken aloud; every voice direction and every other word of this text stays silent.` then `S2 (1.6-3.5s) Mira to Daniel, a woman's voice of about 30, a low clear alto, tight and quiet: "…"`, then `No speech in S1, S4, S6.`
12. Restrictions (fixed): no music of any kind (score, soundtrack, melody, drone, pad, sting, swell); no added SFX (whoosh, boom, impact hit, riser); only diegetic sound; no words but quoted lines in their windows. With background people add: `- Background people never copy the face or hair of any image reference; each referenced character appears once, as themselves.`
(Full 13 s worked example in the reference — kitchen scene, Mira/Daniel.)

**Risky patterns to scan**: late contact (hits/falls in <2 s shots or last 2 s — give 1.5 s+ own shot with before/contact/after), hidden holder, impossible eyeline, crowded short shot (<1.2 s shot holds no slow motion), state change with no beat, undescribed prop, reference conflict, frozen shot.

**Extensions (continuing a scene)**: default for the next clip of the same scene/place/time/look: `mode:"generate"` with the parent clip job first as video role, then its pictures. Result = new seconds only (shot times from 0.0). Chain max 2 clips (head + one link). Link prompt repeats sound line, style line with same light sentence, Continuity, voice words, opening state = parent's last frame; must not repeat the establishing shot, any parent line, parent's last subject/size. **Never use start/end frames.**

**QA of takes**: ffprobe duration within 0.5 s, aspect within 2%, requested resolution — else left out. User told to watch for wrong/repeated/extra words, missing beats, broken bodies, changed faces.

## Pictures craft (pictures reference)
- Positive wording only (image model draws every noun; ignores "no/not/without"). One prose paragraph. No names of people/places/brands.
- Cast read: origin (script > setting > name only if clearly one culture), one skin tone, concrete hair colour. Role (underdog, protector, pure_heart, oppressor, impostor, witness, ally, functional) sets face expression and clothes tone.
- Line-up check: people sharing a scene must differ at a glance (change haircut/texture/facial hair/brows; never origin/skin/age).
- Face prompt template: "front-view shot, face close up of a [ADJECTIVE] [AGE] [ORIGIN], with [FACE], [IDENTITY DETAILS, ]natural skin texture, and [HAIR]. [PRONOUN] has [LOOK], wearing a simple neckline outfit. Head-and-shoulders, whole head and hair visible, seamless bright white studio backdrop, soft even light on both sides of [her] face, neutral colour, true-to-life realism, gaze locked on the lens." Role-specific LOOK phrases (e.g. protector man: "a lean, chiseled male model face with deep-set almond eyes …"). Never write "portrait"/"photo".
- Outfit flat-lay: top-down continuity photograph of the outfit on light stone-grey linen, 3:4, garments top to bottom, palette, textures.
- Sheet: "the first attached reference image is the single source of truth for this woman's face … the second … for her clothes …" three-panel (front neck-down / full rear / head-and-shoulders), one visible face only. Fabrics matte; colours muted (never neon/bright/vivid); natural regular fit (never baggy/oversized); no wounds/props/glasses on the sheet.
- Role colour tones: pure_heart soft (ivory, powder blue, blush, sage); underdog faded (grey, slate blue, washed olive); protector deep (burgundy, navy, charcoal, forest, camel); oppressor bold (black vs oxblood/wine/emerald/old gold); impostor pristine (white, ivory, champagne, pearl); ally warm (terracotta, chambray, olive, mustard).
- Second outfit = a `look` (new flat-lay + new sheet with face, flat-lay, first sheet as refs).
- Locations: one wide empty establishing view, walkable midground, small rooms drawn ~2× wide & 1.5× deep (metres given), doors closed, one film look by light and set (romance high key; dark fantasy ~half in cold shadow; thriller hard light ~2/5 shadow; horror dim & cold). Prompt in Chinese 350–600 chars starting `电影剧照，`, ending `画面中没有任何人，没有人影。`. Reverse view via edit.
- Props: own picture only if story turns on it, seen close, or recurs; "a cinematic live-action photograph", neutral grey surface, three-quarter view, end "no people, no other objects, no brand logos".

## Looks (styles reference) — `style_id` catalog
Live action: `realism_cinematic` (Higgsfield Cinematic, default), `kdrama` (Coming of Age), `k_drama` (K-Drama glossy), `romcom`, `nineties` (35mm colour-negative 90s), `dark_academia` (desaturated steel-blue, amber practicals). 2D: `anime`, `painted_25d` (2.5D gouache), `classic_2d` (ink-and-paint, on twos), `painterly_2d` (brush-and-paper). 3D: `furry`, `classic_3d`, `painterly_3d`, `cgi` (Chinese/Korean 3D drama, xianxia), `noir_3d`.
Each look has fixed "picture words" and a fixed clip "style line" (e.g. realism_cinematic: `Realism cinematic, real skin with pores and small marks, natural eyes, people and set lit only by this place's named sources:`; classic_2d style line specifies animating on twos, arcs, eyes leading head turns, hair/cloth settling a beat late). Drawn looks never use photographic words (lens, pores, grain); live action never uses drawing words.


=== FILE: higgsfield-film/references/higgsfield-2026-12/workflows/video-montage.md ===
# Video Montage (`/video-montage`) — digest

Source: `/video-montage` + references `subtitles`, `caption-clearance` (read 2026-12-13). Other refs: `ugc-captions`, `website-captions`, `faceless-captions`.

## Scope
Finished-file edits: assemble existing clips into a finished video, add/change a soundtrack, and **own all speech-caption production** (transcription, authored-word alignment, placement, burning, caption QA). Not for: text-only subtitle translation/correction, transcription/SRT/VTT delivery alone, analysis, native Higgsedit projects / motion graphics (-> `/video-editing` + motion-craft), generative edits.
- Preserve the original clean master; a follow-up "translate the words" is a text task, not a re-render.

## Runtime contract
- Only tools of the current MCP host. Native elicitation if available, else one concise chat question.
- Local attachment: `media_upload_widget` (Apps UI) or `media_upload` -> PUT -> `media_confirm`. Authorized HTTPS image URL -> `media_import_url` first (generation inputs never get raw URLs).
- All ffmpeg/Python/downloads/transcription/assembly/uploads through `sandbox_exec`; scripts at `${HF_WORKFLOWS}/video-montage/scripts/`.
- Sandbox outputs: `media_upload` BEFORE the producing `sandbox_exec`, PUT in the same command, `media_confirm` only after HTTP 200.

## Assembly & soundtrack rules
- ffprobe every source. Preserve requested order, source resolution, aspect, timing. **Default hard cuts; no transitions unasked.**
- Matching codecs/dims/fps/audio: ordered concat manifest + ffmpeg concat demuxer with stream copy. Otherwise normalize only what's needed; keep A/V sync; inspect cut boundaries.
- Verify duration, streams, first/last frames, every join — never claim success from exit code.
- Music change: preserve speech, mix/duck for intelligibility, trim music to measured edit. Don't add music unrequested.
- Captions only after the clean edit is complete. Return one confirmed finished video; disclose any unverified stage.

## Subtitles pipeline (4 mandatory steps)
Routes: faceless clean master; finished sandbox video; user local video (upload); remote video (download in sandbox).
1. **Transcribe on the cleanest audio**: per-block voice files + assembler sidecar (best) > separate narration.wav > mixed video with `--mixed --language xx` (band-passes voice). `audio_to_captions.py ... --srt caps.srt [--script script_manifest.json]`. With authored text, `--script` is mandatory: Whisper is only the clock, words come from the script (brand names/numbers spelled right). Defaults: Whisper `small`, VAD on, ≤5 words / ≤32 chars per caption. Backend: OpenAI STT only if a key already exists, else local faster-whisper.
2. **Verify transcript** (hard gate): similarity <0.90 -> re-run with `--per-block` or model `medium`; spot-check start/middle/end cues (constant offset = wrong audio source; growing drift = bad alignment).
3. **Burn one look**: `subtitle_paper_burn.py --style paper|bold [--no-outline] [--font-key tiktok|caveat|patrick|marker|montserrat|anton]` or `burn_caps_clean.sh` (ffmpeg/libass). `paper` = torn cream paper scrap, handwritten; `bold` = ALL-CAPS white thick black stroke, one fitted size, ≤2 balanced lines, bottom inside safe zones (portrait: bottom 16.7% H, sides 11% W; landscape 17% / 7.5%); `clean` = slim white caps, thin outline, bottom ~12%. UGC-natural variant: `--no-caps --single-line --stroke-frac 0.045` + `--max-words 4`.
4. **Verify the burn**: duration within ~1 s; audio within 0.2 s of video; `caption_words == words`; inspect ≥2 frames at cue midpoints. Keep the clean master immutable; retries start from it.
- Hard rules: timings ONLY from Whisper on actual audio (script supplies words, never times); never ship unverified transcript; captions small (≤5 words/≤32 chars), bottom, never over the subject; styling = flags only; no animations, emoji or karaoke; never block delivery on captions (fallback = deliver unsubbed and say why); no hand-rolled ffmpeg burns.
- Fonts: run `fetch_fonts.sh` in the same sandbox command. TikTok Sans, Montserrat, Anton, Caveat cover Latin+Cyrillic; PatrickHand & PermanentMarker have no Cyrillic.
- Look question (interactive, no look given): TikTok caps (rec, `bold --font-key tiktok`) / Heavy impact caps (anton) / Clean geometric caps (montserrat) / Handwritten torn paper; then outline (rec) vs no outline. Headless default: `bold --font-key tiktok` with outline.
- `.srt` cannot be uploaded (backend whitelist) — don't promise it.

## Caption clearance (standalone & UGC captions)
- After transcription: `caption_evidence.py prepare` -> inspect ALL contact sheets (samples ≤0.25 s apart incl. cue edges) -> write `protected_regions.json` (whole faces incl. mouth/chin, product labels, tutorial step labels, hooks, baked text) covering every caption interval.
- `caption_regions.py prepare` -> review clean / boxed / **unprotected** views per sample (escaped fingertips, labels...) -> `region-review.json` -> `caption_regions.py verify` -> receipt.
- Budget per clean source: ≤2 maps, ≤2 render attempts; first render freezes the map. Never shrink boxes after a failure. At exhaustion return `caption_incomplete` with the clean master.
- Default burn: compact white outlined text in original case, no plate, no animation: `subtitle_paper_burn.py --style bold --no-caps --font-key montserrat --stroke-frac 0.045 --profile safe --protected-regions ... --region-review ...`. UGC: `--font-key metropolis --fontsize-frac 0.02604 --stroke-frac 0.12` (~50 px at 1920 h, ≤2 short lines).
- Placement: prefer low, else upper safe area; keep top 10%, bottom 17% (portrait) and side margins clear; never cover a face; don't add blank panels/crop/change aspect. New scene prompts should leave a compact plausible text location (never an empty half-screen).
- Min font size 2% of frame height (≥14 px); re-chunk instead of shrinking.
- Final: `caption_evidence.py prepare` on the burned MP4, review every sheet, `verify` -> receipt. Return receipts, SRT, map, clean source with the finished video.

## Unlim
Standard opt-in `use_unlim` policy (only when user explicitly asks; send flag, backend decides; stay inside "Unlim configs" rows; assembly/transcription never take unlim).


=== FILE: higgsfield-film/references/courses/ai-animated-short.md ===
# AI animated short in many styles — technique notes

> הערה: הקורס צולם על Seedance 2.0. בסקיל הזה הכל מבוצע ב-Seedance 2.5 (עד 30 שניות, עד 4K).

Source course: `ai-animated-short` (11 lessons), Higgsfield Academy. Our own technique notes written after studying the course; no prompts copied from it. For the course see higgsfield.ai/academy.

Subject: one continuous story in eight scenes, each in a completely different animation style. The same hero and the same wristwatch must survive every style jump. Tools: Soul Cinema for keyframes, Nano Banana Pro for sheets and edits, Claude as prompt writer, Seedance for motion.

Story shape: a late hero uses a smartwatch "fastest route" option that teleports him through several style worlds (western, chibi arena, neon rooftop, ink manga, clay underworld, a live-action wedding with a cartoon intruder) before landing in a photoreal ending.

## 1. Pipeline (a four-step loop per scene)

1. **Claude writes the scene prompt** from plain-language beats, the references, and the previous scene's prompt.
2. **Seedance executes it**: one ≤15 s generation per scene.
3. **Soul Cinema and Nano Banana Pro supply the building blocks**: keyframes, sheets, targeted edits.
4. **The previous scene's finished video is handed forward** as a reference for the next scene. This is what holds hero and prop steady.

Per scene in practice:
1. Keyframe in Soul Cinema: enhancer on, a very short prompt, batches of 4, pick the best.
2. If a keyframe is close, fix it in Nano Banana Pro rather than rerolling.
3. For extreme style jumps, first build a sheet: give Claude the existing refs, it writes a sheet prompt in the target style, Nano Banana Pro renders it.
4. Claude assembles the Seedance prompt from: new keyframe + relevant sheets + previous scene's prompt + plain beat description. Ask for shot-by-shot structure, not one flat description.
5. Seedance gets three inputs: the prompt, the keyframe as style reference, and the previous scene's video to extend.
6. Every scene ends on a white flash / smash cut, which is where the next scene picks up, so the edit is nearly automatic.

## 2. Reference discipline

- Lock the hero's look first; every scene depends on it.
- In every generation, state each attached asset's role: character + style reference; style reference only (and explicitly do not use any person in it, create a new character in that style); the prop reference to match exactly in all frames; the video to extend.

## 3. Consistency across styles

- **Hand the previous video forward, not just text.** Text descriptions drift over generations; a video reference does not.
- **Invariants travel as text** in every prompt (age, hair, build, outfit, the watch on the left wrist), while the rendering of the hero is redefined per style.
- **A prop sheet for anything in every scene**: Claude writes it from the hero keyframe in the same style; Nano Banana Pro renders it with materials, internals, and several orthographic views (front, side, back, top) so the model knows it from every angle.
- **Style-specific character sheets** for extreme jumps (e.g. an ink manga version built from the first keyframe + the prop sheet).
- **Scope style references** that contain people so their identity doesn't bleed into the hero.

## 4. Scene design

- One ≤15 s generation per scene with several angles and cuts; short generations are easier to edit.
- Write scenes as timed beat blocks and always end on the teleport flash.
- **A style is a grammar, not a filter.** Name the format's own devices or you'll get a reskin: manga needs ink SFX lettering, speed lines, sweat drops, screentone; low-poly needs stiff blocky motion; claymation needs fingerprints, melting, squash; a cartoon in live action needs dust puffs, stars and exaggerated expressions.
- **Sell each world with one small, style-native gag**, and give side characters their own reaction to the event instead of generic reactions.
- **Contrast as a tool**: a flat cartoon in photoreal footage reads as wrong on purpose; returning to photoreal marks the story landing in reality.
- **You don't always need a keyframe**: when a scene continues the previous one, a locked prop sheet + the original prompt + a text description can be enough; the model can even invent a matching new character from one line.

## 5. Assets

- **Keyframes in Soul Cinema**: tiny prompts (style + subject + setting), enhancer on, batches of 4, reroll whole batches until one lands.
- **Prop sheet** (Nano Banana Pro): orthographic views, exploded internals, material breakdown, sheet layout with callouts, consistent proportions.
- **Style character sheet** (Nano Banana Pro) with the style's hard rules (e.g. black ink only, no grey, heavy nib lines).
- **Surgical keyframe repairs** (Nano Banana Pro): change only the named attributes, list what must be preserved (light, environment, angle, depth of field, other characters); or swap only a face/hair to match another image, changing nothing else.
- **Reference names in prompts**: `@image1`, `@video1`, positional image tags, `@char`; each with one role sentence.
- Division of labour: Soul Cinema sets the style; Nano Banana Pro corrects the character on top of it, as an edit, not a new generation.

## 6. Video settings

- Seedance for motion; ≤15 s per scene in the course (Seedance 2.5 allows longer).
- Mostly 2.35:1 at 24 fps; a manga scene may use 16:9 with a free handheld camera.
- Extension mechanic: extend the previous video and continue exactly from its final white flash.
- The style block is the last paragraph of every scene prompt.

## 7. Prompt anatomy

**Keyframe prompts** are tiny: a style word, a subject, a setting. No camera or light language. Busy multi-element keyframes need more rerolls.

**Scene prompts** (Claude-written), same skeleton every time:
1. **Extension header**: extend the previous video from its last white frame.
2. **Reference declarations**, one sentence per asset with its role and scope.
3. **Character block**: invariant identity, wardrobe, the prop, and an expression vocabulary suited to the style.
4. **Format line**: style name, aspect, duration, hard limits (e.g. black and white only, no 3D), camera policy.
5. **Timed beat blocks**: named windows with second ranges, each with action, expressions, shot calls and any on-screen text or SFX for that window.
6. **Style block** (last): full aesthetic restatement + aspect and fps.

Useful vocabulary: exact second ranges; UI text quoted inside brackets; SFX lettering tied to the action that triggers it; distances for tension (centimetres); exact clock times.

## 8. Camera language

- Shot calls inside the beat blocks: ultra-wide top shot, wide reveal with a tiny hero, ECU on a finger and dial, MCU, lateral tracking, slow dolly-in, slow pull-back to white, intercutting several ECUs in a slow-motion set piece.
- Energy modifiers: shaky handheld pans, quick snap cuts with motion-blur streaks, Dutch angles, anime speed lines.
- **Slow-motion rule**: everything in the shot is slow (rain, vehicles, projectiles) except the one event that snaps back to full speed. That contrast sells the slow motion.
- End with cut language (a single white frame, smash cut), never a fade, so the next generation has a clean frame to extend.

## 9. Iteration

- Reroll cheaply at the keyframe stage; simple prompts often land first try.
- When a frame is ~80% right, edit it with an explicit preserve list instead of discarding it.
- Wrong face: swap only face and hair to match the hero reference.
- Video can take a few tries even when the keyframe is perfect; keep the same scaffold.
- Drift guards: video handoff every scene, a multi-angle prop sheet, invariant text in every prompt, and do-not-use scoping on style refs.
- The extra minutes spent structuring the prompt are what lift the result from passable to strong.

## 10. Numbers

- 8 scenes, 8 styles, ≤15 s each, one generation each.
- Soul Cinema: batches of 4.
- 2.35:1 at 24 fps (16:9 allowed for manga); 3 inputs per scene (prompt, keyframe, previous video).
- Precise small numbers make gags work: a fixed number of missed attempts, a projectile stopping 1 cm from a face, an exact clock time.
- Every transition is a white flash + smash cut.

## Key takeaways

1. A four-step loop per scene: Claude prompt → Seedance → keyframes and sheets → previous video handed forward.
2. Pass the actual video forward; text alone drifts.
3. Lock recurring objects with multi-angle prop sheets in the scene's style.
4. Tiny keyframe prompts, large timed scene prompts ending in a style block.
5. Fix images by surgical edit with a preserve list, not by rerolling.
6. Scope every reference; never let a style reference's person replace the hero.
7. End every scene on a white flash and extend from it.
8. A style is a grammar: name its devices.
9. One specific style-native gag per world; side characters react in their own way.
10. Trust the model at the edges once a prop and prior prompt anchor it.


=== FILE: higgsfield-film/references/courses/blockbuster-4k.md ===
# Blockbuster 4K short film — technique notes

Source course: `blockbuster-4k` (10 lessons), Higgsfield Academy. Our own technique notes, written after studying the course; no prompts are copied from it. For the course itself see higgsfield.ai/academy.

Subject of the course: an adventure short in several worlds, where one actor plays every role, re-costumed per world. Built from Claude-written structured prompts on Seedance.

## 1. Pipeline

1. **Script with Claude**, planned as a sequence of producible beats.
2. **Assets before any video**: character sheets, a crew sheet, location stills and prop/vehicle sheets on the Higgsfield image canvas. Claude writes these image prompts too: you give it a short request, it returns the long production prompt.
3. **Scene generation through a prompt-builder Claude skill**: a short scene paragraph with @handles is expanded into a full multi-section Seedance prompt.
4. **Per-beat loop**: one beat ≈ one 10–16 s generation → watch → send numbered fixes or new creative notes → regenerate → move on.
5. **Assembly** of all beats in the edit.

## 2. Assets

- **Character sheet**: three panels in one row (full-body front, full-body back, chest-up portrait); mid-grey seamless background, never white; very soft, low, slightly underexposed light, same in all panels; filmic rather than CGI skin.
- **Identity anchors** written into the sheet: small deliberate asymmetries, one small scar on a stated side, jewellery, facial hair, a signature garment. Add anatomy insurance (two whole arms, normal hands).
- **Edit the sheet after generating**: e.g. remove the face from the full-body panel so the close-up is the single face authority; harden wording that failed (light grey drifted to white, so specify mid-grey).
- **Location stills**: give Claude angle, light source and mood; it returns a cinematography-grade still prompt (angle, lens, aspect, practical light, colour list, grain, haze).
- **Vehicle / prop sheets**: the same object twice in a split frame (front three-quarter and rear three-quarter). Edit afterwards with short instructions; give brand-critical colours as exact hex codes and reuse one signature accent colour across the film.
- **Crew sheet**: one image of a group gives a pool of consistent extras. Per shot, say how many are taken from it and name them by position.
- **Re-costuming one actor**: a new character asset per world, same face.
- **State variants**: when a mid-shot change (e.g. torn clothes) keeps reverting, make a dedicated variant asset and switch to it at the event.
- **Naming**: lowercase snake_case handles with `@`, with suffixes like `_sheet`, `_prop`, `_crew` and a `loc_` / `location_` prefix.

## 3. Video settings

- Seedance on Higgsfield; 2.39:1 (21:9); duration set per shot (4–16 s).
- Real time by default; slow motion only starts at a hard cut.
- A one-line style descriptor (photoreal, fine grain, high-resolution master) plus scene flavour.
- No seeds or negative fields; control is prose plus a closing locks block.

## 4. Prompt skeleton (section order)

1. **Scene context**: 2–5 sentences: the beat, tone, how it ends, pacing hints.
2. **Active references**: one line per handle: short look + scope statement (see §5); optionally one sequence-wide identity line.
3. **Location map**: foreground/midground/background, distances in metres or km, sun position, and world rules (e.g. exactly two ships exist). Variants: a reusable stage block shared by several cuts, exact prop placement (even as frame percentages), and the 180° axis for dialogue.
4. **First frame / blocking**: what is visible in frame 1, crop, mid-motion state, camera height and distance, haze density. No empty opening frame when action must start at once.
5. **Format mode**, one of three:
   - a sequence of cuts without timecodes (cuts only where specified);
   - a timed multishot with time ranges and hard-cut markers;
   - one continuous take with zero cuts, optionally in phases or with a timed action list.
6. **Optics**: FOV per cut in degrees, no drift; define special optics (a monocular spyglass vs twin-circle binoculars); focus plan.
7. **Camera**: physical operator language: handheld breath in cm, operator position and walking speed, crane speed, a rigid mount on a moving object, locked-off frames, a blast that kicks the camera. Keep the camera on the shadow side.
8. **Action**: choreography in strict event order, sometimes as an arrow chain; speeds in km/h.
9. **Performance**: muscle-level acting (jaw, breath, eyes, a smile starting on one side); deadpan comedy, not mugging; living micro-movement and skin realism.
10. **Physics**: object permanence (things keep their shape and move only when touched), mass and inertia, cloth behaviour, sway in cm, and physics used to fix plot outcomes (a dive can't reach an object 8 m away).
11. **Lighting**: sources with Kelvin, direction, exposure differences in stops, haze/dust as %, god rays, silhouettes.
12. **Colour grade** (optional): palette and one sharp accent.
13. **Audio**: diegetic sound in chronological order, dialogue lines with voice direction, POV sound tricks, and no music.
14. **Style**: one line plus anamorphic traits (oval bokeh, horizontal flare).
15. **Output settings**: aspect, duration, speed.
16. **Positive locks**: every constraint restated as what is true, with named locks (headcount, stage, hands, flight, direction, outcome, opening, single-take, clean mouth, wardrobe-state timeline), salience caps (an object under 5% of frame height, at most N animals sharp at once) and continuity (same sun, sea, wardrobe in every cut; cuts only where specified).

## 5. Reference scoping

- Each reference line = handle + short look recap + scope clause.
  - Characters: identity, face and wardrobe locked; the sheet's studio background and layout are not inherited.
  - Locations: environment, materials and mood only; framing not inherited. Or atmosphere only.
  - Props: exact match, including any drawing on them.
  - Vehicles: only the named parts are controlled.
- **Appearance windows** inside the reference line: where and when the element may appear, and how large.
- **Multi-plate sets**: one room shot from three angles = three references, all tied to the master plate's exposure so they read as one lighting state; any screen in the set is pinned to the master.
- **A timeline can override a reference**: e.g. the trousers follow the wardrobe-state timeline, not the sheet.

## 6. Camera language

- **FOV ladder in degrees**: 8 (super-tele compression) · 12 (binocular POV) · 29 (portrait compression) · 47 (neutral, human-eye) · 63 (observational wide) · 84 (architectural wide) · 107 (ultra-wide). Lock the lens per segment; one continuous crane-out may widen 29°→107°.
- **Moves**: fast vertical crane reveal; one smooth constant-speed crane retreat (tens of metres in a few seconds, like a drone); handheld chase that runs slightly behind the action; a rigid mount flying with a projectile; a sweeping arc ending frontal; a crash zoom inside a POV; rack focus to a deep-background reveal; slow dolly-in; locked-off frames that let subjects exit.
- **Angles**: eye level, low wide, camera resting on the ground, water level, overhead, ~15° Dutch mirrored across a cut, an upside-down POV via a vertical flip.
- **Handheld in cm**: breath 1–2, shake 2–3; POV hand tremor that calms when the zoom locks.
- **POV grammar**: blinks drawn as soft featureless dark shutters; 4–5 blink cycles with focus locking only on the last; constant frame size, only focus changes.
- **Screen direction**: one direction axis per prompt; for dialogue, declare the 180° line and keep every camera on one side of it.

## 7. Iteration

- **Numbered fixes**: answer a failed take with a short numbered list of changes; Claude rewrites the whole structured prompt.
- **Creative notes** work the same way (make a run funnier, give an animal a voice, show the enemy at the end).
- **Annotated frames**: draw on the frame and refer to the mark in the note.
- **Edit the cut list in text** (remove a cut, reorder).
- **Harden wording where it failed**: a monocular view came out as binoculars, so repeat "one round image" in several sections; a dust reveal cleared too fast, so give its density over time (100→70→50→30%); tighten blink counts.
- **When a state change won't stick, add an asset, not more words.**
- **Retarget performance**: describe the intended emotion (dismissive disbelief, not loud shouting) and force effects to complete (a dissolve must finish).
- **Camera discipline**: lock the camera and repeat one identical single for a character's lines.

## 8. Dialogue and audio

- Write each line in quotes inside the action and again in the audio section, with delivery direction.
- Give each character a voice spec in its reference line (age, texture, emotion).
- Script gags precisely: echoes, phonetically spelled long screams whose volume fades in sync with the picture.
- For crowds or extras, ask for wordless rough phrases with no clear language.
- Diegetic, chronological sound; one beat of silence before a big hit; no music.
- Time off-screen sounds to the second.

## 9. Assembly

- Beats of ~4–16 s chain together; multi-part scenes hand over geography and end state to the next part.
- Build transitions into generations: end inside dust or fog, open from black.
- Slow motion only after a hard cut; music, titles and the final cut happen in the edit.

## 10. Numbers

- FOV 8 / 12 / 29 / 47 / 63 / 84 / 107°; Dutch 15°.
- Handheld 1–2 cm breath, 2–3 cm shake, 3 cm blast kick; operator walk < 2 km/h; dolly ~5 km/h.
- Speeds: scurry ~10 km/h, sprint 12–20 km/h, fast animals 40–60 km/h with at least three strides per second, storm front ~80 km/h, crane rise ~6 m/s.
- Light: practicals 3200K, daylight 5600K, doorway daylight ~3 stops over interior, storm dims the sun 20–40%, staged haze densities, jungle fog ~50% with ~20 m visibility.
- Salience caps and exact-N locks on people, ships, explosions, blinks.
- Props measured in cm, with button travel in mm and an audible click; hex-exact signature colour.
- Readable in-world text is one static line, identical in every frame.
- Repeat every hard constraint at least twice (body + locks), phrased positively.

## Key takeaways

1. Script → still assets → a Claude skill expands short briefs into full Seedance prompts.
2. A fixed 16-section skeleton ending in positive locks.
3. Scope every reference: what is locked and what is not inherited.
4. Engineer sheets for identity: three panels, mid-grey, soft light, small asymmetries as anchors; a crew sheet for extras.
5. Lenses in degrees, camera moves in physical units, camera on the shadow side.
6. Physics text prevents artifacts and pins outcomes.
7. Named positive locks with exact counts, sizes and positions.
8. Iterate with numbered fixes and annotated frames; add a variant asset when a state won't stick.
9. Dialogue = classical coverage in text, with voices specified per character.
10. Generate real time and music-free; speed effects and score in the edit.


=== FILE: higgsfield-film/references/courses/cinematic-realism-4k.md ===
# Seedance native 4K, cinematic realism — technique notes

> הערה: הקורס צולם על Seedance 2.0. בסקיל הזה הכל מבוצע ב-Seedance 2.5 (עד 30 שניות, עד 4K).

Source course: `cinematic-realism-4k` (8 lessons), Higgsfield Academy. These are our own technique notes, written after studying the course; they contain no prompts copied from it. For the course itself, see higgsfield.ai/academy.

Subject: a genre-by-genre stress test of Seedance's native 4K output, judged at 4K rather than 1080p. The genres: realism and hyper-detail, wide crowds, VFX on real footage, 2D cartoon, 3D CGI, ads with sharp text, game trailers, and high-speed action.

## 1. Pipeline

1. **Idea → prompt with Claude and a prompt-building skill.** Describe the idea; Claude expands it into a controlled Seedance prompt. No hand-engineering is needed.
2. **References only where needed**: pure text-to-video for a crowd epic; image-to-video from one reference frame for a game trailer (the frame is the master look and UI reference); several references for an ad (characters + a product line-up); a real clip for VFX.
3. **Generate at native 4K.** Strong results often come on the first or second try.
4. **Export at High bitrate** to keep the 10-bit colour.
5. **Judge at 4K** on the largest screen the work might reach.

## 2. What native 4K changes

- **Busy frames hold**: many moving parts no longer morph or freeze.
- **Crowds work**: thousands of figures stay separate even with camera movement.
- **VFX on real footage becomes usable**: the plate's other details stay untouched.
- **Text and logos stay sharp** through fast cuts, the biggest change for ad work.
- **Skin keeps pores and grain** instead of a plastic sheen.
- **10-bit colour**: over a billion colours instead of ~16 million, so smoke and gradients don't band. Needs High-bitrate export.
- **Weight**: large bodies move with mass rather than floating.
- **Depth**: high-speed depth-heavy shots stay coherent; for these, 4K is a necessity.
- Verdict: worth it in every style tested.

## 3. Image models for assets

- **Soul Cinema** for characters, locations and keyframes: cinematic by default, large batches per credit.
- **GPT Image** when the job needs text, storyboards or motion frames.
- Reference conventions: numbered image handles, each with a one-line description; video handles for source plates; named entity handles; an active-references list; a master style reference that must be matched but extended (a style reference, not a keyframe).

## 4. Video settings

- Native 4K; 15 s is the standard shot, 10 s for some, and VFX shots match the source duration.
- 16:9 by default; 21:9 for crowd epics.
- 24 fps for film, 30 for a game-style oner, 60 for arcade racing; speed ramps written as fps changes (e.g. 24→240→24); 180° shutter.
- Declare the shot structure inside the prompt: one shot, a sequence of N cuts without timecodes, or timed sections.

## 5. Three prompt dialects

**A. Tag-list oner.**
1. A line of comma-separated style tags (single continuous take, photoreal, high detail, film grain, depth-of-field, a camera-feel tag such as steadicam, FPV or a game camera with HUD).
2. A dense scene paragraph: an original, non-franchise subject design, world, palette, the hook, the camera's identity, and where slow-motion beats land (at named seconds).
3. A beat-by-beat paragraph narrating the whole camera path.
4. A footer: total length / number of shots / aspect.

**B. Labelled sections.** STYLE · LIGHTING · COLOR (60/30/10) · CAMERA (optics + how the camera's energy changes per beat; never static) · MATERIAL · ACTING · PHYSICS (mass, fluid behaviour, explicit spatial bans) · CHARACTER DESIGN (original) · CONTINUITY (same entities across cuts) · TECHNICAL · AUDIO (diegetic only, no music) · SCENE CONTEXT · ACTIVE REFERENCES · FORMAT MODE (cut grammar, plus at most one named transition at an exact time) · OPTICS (per-cut shot size + FOV in degrees) · ACTION (per cut or timed section) · HUD (for game shots: exact UI inventory, colour, positions, flat screen-space, pinned) · SUBJECT / LOCATION · SHOT blocks with time ranges · CONSTRAINTS · POSITIVE LOCKS (a closing restatement of what must stay true: entities, exact logo spelling, colours, cut grammar, the one transition at its time).

**C. Video-to-video VFX.**
- Style header with explicit negatives (no render/game look; practical creature-effects realism).
- **INPUT LOCK**: the source clip is preserved unchanged, with an itemised inventory of everything in the plate (objects, light, grade, the handheld move) and a ban on regrading, retiming, smoothing or reframing; then a list of the only additions.
- SUBJECT: the effect or creature design.
- ACTION: timed shots; transformations built piece by piece in a stated order.
- CAMERA: inherit the source move exactly; the effect is parallax-locked to the scene with correct occlusion.
- AUDIO: itemised SFX.
- CONSTRAINTS: aspect, source duration, footage unchanged, a screen acting as a physical portal rather than a flat decal, no slow motion.
- Short variant: one line locking the plate (subject, face, pose, set, camera), a spec line, the effect paragraph, an SFX line. Swap only the effect paragraph to get alternative looks from the same plate.

There is also a minimal preset-style dialect: one sentence asking for a fast product commercial of N cuts, plus one product handle.

## 6. Camera language

- Shot sizes with FOV: macro/ECU ~14–18°, MS ~47°, WS ~63°, EWS ~84°; over-the-shoulder for game framing.
- Optics: anamorphic flares, 24 mm wide POV, 35 mm film feel, 180° shutter, macro focus transitions, droplets on the lens.
- Moves: one continuous take; an FPV drone flying with the subject; orbit, including a frozen bullet-time orbit; crash zoom; push-in; crane out to a huge wide; a small flinch on a scare; whips; low tracking; speed ramps at named seconds; a chase camera locked rigidly to a car.
- Edit grammar: hard match cuts on action; strobe montage cuts of ~0.3 s; one stylised transition of a few frames at an exact time.
- Vary the camera's energy per cut: eerie and slow, then explosive, then weighty; never static.

## 7. Physics

- Always its own instruction: mass, displaced water, collapse, drag, weighty drifts, contact shadows for debris.
- Spatial guardrails stop drift (creatures stay at the water surface; a large character's height capped in human heights).
- Ration slow motion to named beats; full speed for racing.
- Build transformations piece by piece rather than "it transforms."

## 8. How to judge results

Pause and check: texture realism, separation inside crowds, text legibility through fast cuts, HUD pinning, skin pores vs plastic, banding in gradients, weight of big motion, depth coherence at speed. Splashes, eye close-ups and one creature wrapping another are the hard cases.

## 9. Iteration

Little iteration was needed: a controlled prompt from Claude plus the skill; at most a second try. With a real plate, change only the effect paragraph for alternatives. Locks (input lock, positive locks, constraints) prevent defects rather than fixing them after.

## 10. Numbers

- 10-bit = over a billion colours vs ~16 million at 8-bit; export at High bitrate.
- Shots of 10–15 s; VFX at source length. 16:9 default; 21:9 for epics.
- 24 / 30 / 60 fps by genre; ramps to 240 fps; 180° shutter.
- An ad example: 15 s, eight timed sections, several references, 0.3 s montage cuts, one short transition at a fixed second, and logos that must read exactly as spelled.
- FOV 14–18° / 47° / 63° / 84°; 24 and 35 mm; 60/30/10 colour.
- Standing bans: no franchise IP, no readable text unless the shot is about text, no morphing, no plastic gloss, no eye glow, diegetic sound only.

## Key takeaways

1. Native 4K fixes the classic 1080p failures (busy frames, crowds, VFX plates, text, skin).
2. Let Claude and a prompt skill build controlled prompts.
3. Two main dialects: a tag-list oner and labelled sections ending in positive locks.
4. Video-to-video starts with an input lock and a list of the only additions.
5. Give optics in numbers and ration slow motion to named beats.
6. Direct colour with 60/30/10 and keep 10-bit with a High-bitrate export.
7. Write physics explicitly, with numeric scale caps.
8. References carry continuity; a style reference is not a keyframe.
9. Audio is itemised diegetic SFX, no music.
10. Choose the image model per job, and judge at delivery scale.


=== FILE: higgsfield-film/references/courses/direct-ai-fight-scenes.md ===
# Directing AI fight scenes through controlled iteration — technique notes

Source course: `direct-ai-fight-scenes` (5 lessons), Higgsfield Academy. These are our own technique notes, written after studying the course; no prompts or briefs are copied from it. For the course itself, see higgsfield.ai/academy.

Subject: the course breaks down one produced fight sequence (a tired hero against a giant monster with a bone blade, and an army rising from snow beneath a landmark tree) and teaches the discipline behind it. Lock references before any motion, hand short measured briefs to Claude or a prompt skill for expansion, read each batch as evidence, and correct exactly one level at a time.

## 1. Pipeline

1. **Watch the finished result as a continuity problem.** On a first watch, track three things: who owns the frame, where the threat comes from, and which way the next shot must face.
2. **Preflight: lock references** for the hero, the monster, the army and the location. Add a scene-specific hero sheet showing fatigue and pain, because that body state must hold through the whole sequence.
3. **Give each reference one continuity job** you can test later (§3).
4. **Lock geography with paired views**: one view facing the landmark, one deliberately empty reverse view, and a fog wall that limits depth. Readiness test: if the camera turned 180° now, which approved reference describes the frame? If none, geography isn't locked.
5. **Write a short, measured brief per shot**: a start point, a path, a timed state change and an end frame, with @handles. Let Claude or the skill expand it.
6. **Generate a batch** (about four takes) and read them together as evidence.
7. **Diagnose the level that failed** (asset, action, camera or roll) and make the smallest justified change.
8. **Reroll briefs that work; rewrite only the lock that failed.** Repeat shot by shot.

## 2. Model behaviour

- Batches contain structural failures (they repeat across takes, so the brief or references are at fault) and one-off defects (another roll fixes them).
- Negative bans ("no CGI", "not a game", "no handles") don't steer the model. Positive, visible instructions do.

## 3. Reference board (one job each)

- **Tired hero**: face, costume, body state, fatigue. A scene-specific sheet, separate from a generic one.
- **Monster**: scale (a set height in metres), skull-like head, and how the arm blade is built (bone growing from the elbow, no hand, no hilt).
- **Army**: one reusable reference at first. Split into heavy and light silhouette classes only after the first batch shows clones. Fix when the evidence demands it, not in advance.
- **Landmark view**: front direction and threat direction.
- **Empty reverse view**: what the camera sees when it turns back, so pull-backs and arcs don't invent new landscape.
- **Fog wall**: a bounded depth field.
- **A transformed state** as its own character reference.
- Preflight success isn't "many images". It's every recurring person, the crowd, and each camera direction having one stable visual source.

## 4. Video settings

- By default, one continuous 15 s take with no cuts. An impact moment is exactly two shots joined by one frame-accurate match cut. A climactic fight is split into four shots.
- Name the camera platform (e.g. FPV drone) and give an explicit direction ("pull straight back", not "dynamic").
- Choreograph time effects inside the brief: freeze before contact → slow 180° orbit → back to real time at the shatter.

## 5. Brief format

- **Header** naming the scene and sequence.
- **Coverage contract**: number of shots and continuity (one continuous take of N seconds; two shots with one match cut; N shots).
- **Beats in camera order**, each clause changing something you can locate or time.
- **@references** for who is present.
- **Locks**: feet planted, an empty formation centre, the hero absent from this shot, exact gaps between chargers.
- **Measurements** where scale matters: start distance and height → a half-circle arc → end distance and height; a state change in under half a second.
- **Behavioural comparisons instead of adjectives**: describe a transformation as mechanical and fast, like a weapon deploying, not a magical sequence. What carries it is the contrast (unarmoured → sub-second snap → armoured).
- **A defined end frame, then hold it.** Include any closing dialogue cue.
- For coverage: per-shot lens labels (50 / 24 / 85 / 35 mm) and no negative bans.

**Measurability test**: if you can't sketch the shot as start point → path → timed change → end frame, it isn't ready. You should be able to point to a layer, a distance, a duration and the held final composition before adding any style language.

## 6. Camera language

- Moves: a continuous FPV pull-back; a sideways track through ranks; dropping low and pushing through legs; a rising crane into a heroic wide; a half-circle closing arc with numeric start and end; a 180° slow orbit around a frozen instant.
- **Each framing has an information job**: an orbit maps geography and encirclement; a low angle magnifies mass (a blow hits the ground and sends a shockwave); a close-up makes a fast counter readable; a wide proves reach and consequence. Lens labels aren't decoration; each framing changes what the edit can prove.
- **Anti-pattern, game-like coverage**: one floating camera trailing behind the character, following without making new decisions. Test it: read only the camera plan without the action words. If every setup shows the same information, you still have one viewpoint split into cosmetic cuts.
- Two final checks: does each shot reveal something the previous one couldn't? Does the prompt describe the frame you want rather than repeat a label you don't want?

## 7. Action direction

- **Show scale with depth layers, not claims**: one sharp foreground figure + a dense middle formation + silhouettes fading into fog. Only a few figures need detail; the layers and limited visibility imply the rest.
- **Stage large actions in beats**, each one locatable and timed (climb out → track → low push → empty centre → everyone drops into stance at once → held freeze).
- **Transformations are timed state changes**: one abrupt sub-second change inside a numerically defined camera path, with before and after carried by separate references.
- **Impact cuts have three linked locks**: **pose** (the last frame of shot one equals the first frame of shot two), **time** (the orbit holds the near-contact instant and speed returns exactly at the break), **material** (state which surface meets which, and which one breaks). The frozen pose is a continuity asset in its own right.
- **Fight grammar**: attacks from every side, parries and counters, defeated enemies dissolving, heavy impacts with weight, all stated as visible images.
- **Reading order for an impact take**: end pose vs start pose → the blade gap through the orbit → the moment time speeds up and which material breaks.

## 8. Diagnosis

- A failure that repeats points to the brief or the references. A one-off defect after the movement works needs another roll.
- Separate locks from variables first: identity, environment and camera direction. If they held, don't rewrite them when something else fails.
- Complexity alone is no reason to rewrite. "Almost right" is not a diagnosis; name the failing lock (pose, time, material or image quality).
- Examples:
  - Figures emerge as a motion smear → the action lacks a clear visual progression → clarify the emergence, keep the scene.
  - The crowd looks cloned → a generic crowd has no silhouette classes → add distinct class references.
  - A pull-back stays flat → the path keeps one height and one framing idea → start on an extreme close-up and end in a raised wide.
- **The wrong body part keeps appearing** (a hand holding a weapon instead of a blade growing from the arm): repeating bans doesn't help. Give a positive, visible instruction instead: raise the arm so its construction faces the camera. That change made the take work.

## 9. Controlled iteration

- **Don't reward a bad result with a total rewrite.** Mark what already works and keep those instructions word for word.
- Three sorting questions: does it repeat across the batch? Does it point to a missing reference? Does it appear in only one roll?
- Fix at exactly one level: **asset** (add or split a reference), **action** (clarify a beat), **camera** (change path or framing), or **roll** (regenerate unchanged).
- A cleaner take from the same brief is a better roll, not evidence that the concept was wrong.
- **Replace every ban with a picture**: "not a game" → where is the camera and why does this shot exist; "no cheap effects" → what texture, light, debris and contact are visible; "not weightless" → what bends, stops, recoils or travels after the hit.
- Make corrections only when the evidence calls for them.

## 10. Numbers

- 15 s continuous takes; batches of ~4; a two-shot match cut; four-shot fight coverage.
- A giant at a fixed height; a weapon built into the body.
- A transformation arc with numeric start and end distance and height; a state change under 0.5 s.
- Lenses 50 / 24 / 85 / 35 mm, each with a job.
- 2 location views + 1 fog wall; the 180° turn test.
- 3 first-watch tracks, 3 impact locks, 4 diagnosis levels, 3 depth layers.
- Positive instructions only; every clause changes something you can locate or time; end frames defined and held.

## Key takeaways

1. Blueprint before motion: references for every recurring person, the crowd and every camera direction, including an empty reverse view and a fog wall.
2. One testable continuity job per reference.
3. Direct with measurements, not intensity words.
4. Show scale with depth layers and limited visibility.
5. Transformations: a sub-second mechanical change inside a measured camera path, with before and after references.
6. Impact match cuts: lock pose, time and material, and check them in that order.
7. Read batches as evidence; repeated failures mean the brief, one-offs mean another roll.
8. Fix at one level only: asset, action, camera or roll.
9. Replace bans with positive pictures.
10. Give every cut an information job, or the coverage is still game-like.


=== FILE: higgsfield-film/references/courses/santiago-cinematic.md ===
# Ultra-realistic 4K short drama — technique notes

Source course: `santiago-cinematic` (19 lessons), Higgsfield Academy. These are our own technique notes written after studying the course; they contain no prompts copied from it. For the course itself see higgsfield.ai/academy.

Subject of the course: a ~2-minute emotional sports drama built from 15-second Seedance generations, used to teach classical film craft (coverage, axis, Dutch angle, whip pan, speed ramp, match cut) expressed as prompt text.

## 1. Pipeline

1. **Script with Claude.** Give premise, hero, ending and format limits (each shot at most 15 s, about 2 minutes total). Ask for story beats and a shot plan before any prompt.
2. **Character sheets** in Soul Cinema (still images).
3. **Empty location stills, shot from a three-quarter angle** so two walls show and the space has depth.
4. **Prop sheets** for anything the camera will study (ball, trophy, kit).
5. **Prompt-builder skill → first Seedance run** (15 s, 21:9).
6. **Read the failed takes** before rewriting anything; diagnose what broke.
7. **Scene-by-scene craft**: each scene adds one directing tool (Dutch angle, match cut, haze and flares, one-off characters, realistic hands, speed ramp, whip pan, aging for flashback, voice-over, dialogue pacing, final sequence).
8. **Assemble**, combine the best parts of several takes, finish in post.

## 2. Assets before video

- **Three-panel character sheet**: full-body front, full-body back, head-and-shoulders close-up; plain mid-grey backdrop, thin dividers, soft even neutral light (~5600K), visible skin texture. Write an identity block (age, build, height, face geometry, eyes, hair, facial hair), the full outfit, then a short lock list: one identical person in all panels, feet visible, same backdrop and light, sharp photographic look.
- **Younger version for a flashback**: same sheet format, child proportions and height, inherited markers (eye colour, hair, skin tone) plus age-only traits. Let the wardrobe tell story; when text must appear on clothing, state the exact string and how it was made (e.g. hand-painted, uneven, not printed).
- **Location stills**: fully art-directed (furniture, materials, distances, light quality, film grain), always empty: no people, no text.
- **Kit / costume via edits**: generate a uniform prop sheet, edit logo and number, then dress the character in it with an edit instruction. This yields a "before" version of the hero.
- **Prop sheet template**: SUBJECT / VIEW / BACKGROUND / LIGHTING / COLOR / STYLE / CONSTRAINTS. One object, three-quarter view, full object in frame, neutral studio sweep, soft key + fill + rim, fixed white balance. Lock the colour split at the asset stage (60/30/10). Ban render/game-engine looks.
- **Describe handmade props by how they were built** (bound with wire and rope, paint rubbed over rust, no welds). The construction method forces the right look better than adjectives.
- **Reference handles**: Higgsfield element ids or named handles; a suffix marks a replaced version of a reference.

## 3. Video settings

- Seedance on Higgsfield, 15 s per generation, internal cuts timed inside it (up to ~6 shots per generation).
- 21:9, 24 fps, 180° shutter motion blur, stated in every prompt.
- **Force real time.** Ban slow motion, speed ramps and time remapping in the generation; do the ramp or freeze in the edit.
- No seeds or negative fields; everything is prose plus a constraints block.

## 4. Prompt structure

1. **Reusable style header** (same in every prompt): photoreal, not CGI; a named cinematography reference; natural light only, backlit, camera on the shadow side, light haze; 60/30/10 colour; physical lens and 180° shutter; pore-level skin; restrained acting with micro-pauses and precise eyelines; real weight and contact shadows; thirds composition; no identity drift; 24 fps; diegetic sound only, no music, no subtitles.
2. **Context paragraph**: the beat, the emotion and the edit plan (number of shots, cut times, which side of the axis each person holds).
3. **References**: one line each. Characters get a full lock; locations get a scoped role (see §5).
4. **Optional layout block**: distances and positions in metres.
5. **Shot blocks** `[SHOT n] (t1–t2 s)` with SUBJECT (placement, deliberate lack of looking room, even face position as frame percentages), first-frame state (no empty establishing frame when action must start at once), timed ACTION beats, CAMERA (lens in mm with FOV, move budget in cm), per-shot light, and a clear hard-cut marker.
6. **Overall camera**: lens lock per shot.
7. **Scene style**: white balance in Kelvin, light logic, haze density in %, colour assignment.
8. **Constraints**: people count, positions, axis, lens recap, exact number of shots and cuts, aspect ratio.
9. **Sound**: room tone items, scripted lines with delivery, no music.

## 5. Reference scoping (three levels)

1. **Full lock** for characters and key props: must match the input; keep its own outfit, no recolouring.
2. **Location reference**: use look, materials, scale and layout; it is not a keyframe; do not copy its composition.
3. **Style reference**: the model extends the world and subjects move freely, not pinned to the input frame.

- **Override a reference in text** when it conflicts with the shot (e.g. the plate shows empty stands but the scene needs a full crowd: say so explicitly and say to ignore the plate on that point).
- **Prevent identity bleed** into one-off characters: give them no reference, describe them fully in prose, and state that they are a different person who must not share the hero's face; restrict the hero's reference to where he actually appears.
- **Avoid consistency work for extras**: keep them out of focus, or show the hero as a faceless silhouette or hands only.
- **Make a night crowd read as full**: rim-lit silhouettes, many phone lights and flashes, and a ban on empty seats.

## 6. Camera language

- **Lens ladder** with FOV: 24–28 mm wide, 35 mm close-and-wide, 50 mm (~47°), 85 mm (~29°), 100 mm (~18°), super-tele ~8° for a broadcast look. Lock the lens per shot; keep straight lines straight.
- **Handheld tiers in centimetres**: gentle breathing; documentary 1–2 cm tremor; heavy vérité 2–4 cm with searching reframes; extreme 3–6 cm with lagging whip-pans. Always a real operator, never digital jitter or a smooth gimbal.
- **Broadcast camera as a character**: anchored far away, only reframes from its spot, heavy compression.
- **Dutch angle** (~45°, mirrored per character) plus boxed-in framing for unease; return to level frames for sincere moments.
- **Whip pan recipe**: camera pivots between two people; hold A until ~0.3 s before, whip ~0.5 s with motion blur, B settled by ~1.4 s; add an air whoosh in the sound.
- **Coverage grammar**: very short high wide to orient seating (0.5–2 s); repeated singles with identical framing; mirrored over-the-shoulder pairs; hand inserts; rack focus from background to a foreground object; a slow vertical rise from lips to eyes inside one take; the subject running straight at and past the lens; asymmetric framing throughout. Declare the 180° line and repeat it in the constraints.

## 7. Iteration and fixing

- Treat reading failed takes as its own step, and build final scenes from the best parts of several takes.
- **Reference leaking into the plate** (empty stands appear): add an explicit override and a crowd-readability recipe; upgrade loose descriptions to tagged references; add fog and lens flares for depth.
- **Costume drift** (a kit gets recoloured): say the character wears the reference's own outfit, unchanged.
- **Sweat calibration**: a light sheen, damp roots, never dripping.
- **A single long shot that doesn't carry**: rebuild as wide + insert + close-up.
- **The model slows epic moments**: repeat the real-time rule several times.
- **The model improvises outcomes**: lock the result in text (who wins, what the shot ends on, which reactions not to show).
- **AI-perfect hands**: a dedicated hand insert written as a list of real-skin defects (veins, tendons, knuckle creases, hairs, pores, dry patches, small scars, uneven nails) under raking light.

## 8. Dialogue and audio

- Embed each scripted line with delivery direction; split long lines across shots and write pauses as events; say where the stress lands.
- Lock who may move their lips: only the speaker, only for the scripted line.
- **Voice-over**: generate a separate talking scene with vocal direction (pauses, self-reproach, a shaking voice), then lay the audio over other picture.
- **Emotional restraint as a rule**: breath before the line, hold after it, eyes wet but no tears falling.
- **Sound**: always diegetic, itemised room tone, a written crowd chant when needed, named foley hits, never music or subtitles.
- **Readable text**: put the exact words in quotes (notebook writing, shirt lettering); everywhere else ask for no text.

## 9. Assembly and post

- Each 15 s generation is pre-cut internally, so most of the rhythm is generated.
- Match cuts, speed ramps and freezes are done in the edit.
- Music is added in post; plates stay clean of subtitles.
- A video-to-video pass can polish or restyle afterwards.

## 10. Numbers

- ≤15 s per shot, ~2 min total, so about 8–10 generations.
- Move budgets: dolly-in 12–15 cm over 9 s; close-up push ≤8 cm; tremor tiers 1–2 / 2–4 / 3–6 cm; whip pan ~0.5 s.
- White balance: interior ~4800K (soft window key ~3400K), floodlit night ~5000K, daylight street ~5500K, asset sheets ~5600K.
- Haze: interior ~10%; outdoor ground fog ~20–25%, thicker far away.
- Colour: 60/30/10 named per scene and locked at the prop stage.
- Dutch ~45° for unease; level for sincerity.

## Key takeaways

1. Script → three-panel sheets → three-quarter empty locations → prop sheets → prompt skill → 15 s takes → read failures → combine takes → post.
2. A fixed style header in every prompt keeps the film consistent.
3. Shot blocks with time range, subject placement, timed action, lens + move budget, and explicit hard cuts.
4. Scope references (full lock / location only / style only) and override them in text when needed.
5. Write acting as small physical beats, with restraint as a rule.
6. Handheld is a tiered system measured in centimetres.
7. Classical grammar works as text: short orienting wides, a declared axis, repeated singles, Dutch vs level, timed whip pans.
8. Sidestep consistency for extras: blur them, silhouette them, or describe one-offs in prose with anti-resemblance wording.
9. Quote any text that must be readable; ban all other text.
10. Generate in real time; do speed effects, voice-over placement and music in post.


=== FILE: higgsfield-film/references/courses/seedance-25-ai-filmmaking.md ===
# Course Notes: "How to evaluate AI filmmaking demos" (seedance-25-ai-filmmaking, 11 lessons)

Our own technique notes written after studying the course; no prompts are copied from it. For the course itself see higgsfield.ai/academy.

Instructor framing: this course is not about generating video — it is a reviewer's methodology for judging AI filmmaking demos (specifically a Seedance 2.5 showcase reel) so the verdict becomes a defensible production decision instead of a vibe. Every lesson takes one demo clip type (music video, dance, transformation, UGC ad, cinematic pullback, dialogue drama, surreal world) and teaches a targeted inspection pass for it.

## 1. THE PIPELINE ORDER (the review workflow)

The course's "pipeline" is an evaluation loop, not a generation loop:

1. **Watch once without stopping** — absorb the showcase as intended (it is designed to impress on first watch).
2. **Choose ONE review pass** — replay the clip with exactly one question in mind. Never judge camera, faces, bodies, lighting, and resolution in a single pass.
3. **Replay per pass** — one of six evidence categories (see section 8).
4. **Write an evidence note**, not an adjective — the required note format is two-part: "I saw ___, so I would ___." (first half records observable evidence; second half converts it into a decision).
5. **Judge at the intended delivery size** — re-review the output at the screen size/crop it will actually ship at.
6. **Issue a scoped verdict** using the four-row framework (Capability / Constraint / Context / Verdict) and the closing verdict template (section 10).

No image-generation, asset sheets, or prompting stages appear in this course — it is purely about reading finished video as evidence.

## 2. SEEDANCE 2.5 vs 2.0

- The demo's Seedance **2.5 examples are described as 720p**, and the **2.0 comparison footage as 4K**. The course explicitly says to treat those as claims made by this source and to verify the current product interface before planning a real job — model availability and output specs change.
- The central trade-off the course is built around: **a lower-resolution (2.5) result may handle motion better, while a sharper (2.0/4K) result may still lose identity or body continuity**. You are told to record both findings rather than force one score.
- Softness that is invisible on a phone becomes obvious on a TV or in a wide crop — so 2.5's 720p output is judged relative to delivery context, not in the abstract.
- Practically, the course teaches that 2.5's showcased strengths are complex camera trajectories, coordinated facial performance, choreography, transformations, and world coherence — and its visible limit is delivery resolution/sharpness. (Lesson 11 crystallizes this as "name the trade-off.")

## 3. ASSET / IMAGE GENERATION

Not covered in this course — no image models, sheets, or @handles are taught here. (Those appear in the companion generation courses.)

## 4. VIDEO PARAMETERS

Only mentioned as evaluation dimensions, not as settings you set:
- Resolution: 720p (2.5 demo claims) vs 4K (2.0 comparison); "intended resolution" is one of the six delivery-constraint checks.
- Crop / aspect: judge at the intended crop; wide crops magnify facial softness; one lesson audits a **vertical** (phone-format) UGC ad.
- Screen size and duration are part of the "delivery constraint" pass: judge the result at its intended resolution, crop, screen, and duration.

## 5. PROMPT ANATOMY

Not taught in this course. The only template it provides is a review-note pattern: state the delivery context you would use the result for, the context you would not, and the visible evidence that holds versus the specific constraint that fails.

## 6. CAMERA LANGUAGE (as reading vocabulary)

- Describe camera paths with **physical verbs**: push, rise, drop, orbit, whip, settle. If your best description of a camera move is "the shot changes," the edit is hiding something — inspect the cut again.
- A visible full trajectory (whip up → push toward face → drop → orbit) is stronger evidence than two views connected by a cut that skips the difficult connecting movement.
- Camera-motion verification trick: track **one detail on the subject** (scar, sleeve) and **one detail in the scene** (horizon, a light source); both must move consistently as the viewpoint changes.
- A long take is not automatically better — the question is whether the clip *shows* the movement or asks the edit to *imply* it.
- Lens behavior as evidence (music-video lesson): a real fisheye distorts face/hand/set by different amounts according to distance from the lens (depth response); a fake fisheye is a curved border around a comparatively flat subject — a filter imitating a lens.
- Pullback geography (lesson 8): near/middle/far layers must change scale in a way one physical camera could plausibly produce; accelerating pullbacks that compress depth and break distant detail are a failure signature.

## 7. ACTION / PERFORMANCE READING

- **Face under strain** (lesson 4): mute the clip first. A convincing scream lives in the whole face and neck: (1) open mouth and jaw — the lower face changes as one structure, not just lips; (2) neck and throat — visible tension matching the effort; (3) eyes and brow — the upper face commits to the same beat instead of holding a neutral mask. Then re-watch in motion looking for preparation → peak effort → release; one frozen strained face held for the whole sound is a fail-tell. If the face is too small to inspect, mark it **inconclusive** — never convert missing evidence into a pass or fail.
- **Choreography** (lesson 5): repeated moves are the best test material because the same move appears several times and two bodies must agree. Inspect one repeated move at three moments — **Entry** (plausible balance and joint positions), **Contact** (arms/legs stay separate through the fastest overlap), **Recovery** (body continues naturally rather than resetting). Check the floor reflection at the same three moments — it is a second rendering of the movement, so body/reflection disagreement is hard evidence. If the edit cuts exactly at contact, replay one beat before and after it — that is where hidden resets live.
- **Transformation** (lesson 6): a transformation is more than a reveal frame — setup, changing body, damage to the scene, and return to the original must connect as one event. Track continuity anchors (identity: face/glasses; location: garage, pillars, wet floor, overhead lights) and, critically, **consequences**: embers must settle into rubble and the rubble must still be there after the character returns. Forms switching across hard cuts while the environment flickers = outcomes shown without a continuous transformation. List the stable details before judging the creature design.
- **UGC / handheld** (lesson 7): audit **contact points** where body meets object (fingers on glasses, straps on hand, phone set down on a rock) — these frames must explain position and weight and expose errors fastest. Check that handheld wobble precedes placement, the frame settles after placement, and pans follow plausible wrist motion. Log face/lip-sync/coverage issues separately; keep each pass single-purpose.
- **Drama / dialogue** (lesson 9): at every reverse shot check three things — eyelines preserve who faces whom; light source (candlelight) keeps plausible direction and flicker; each reaction develops the argument instead of resetting to neutral. Also check that the edit actually reaches the dramatic beat it builds toward (the weak version had the setup but no final beat). Separating these tells you whether a problem is performance, screen direction, lighting, or edit timing.

## 8. EVALUATION CRITERIA (the six review passes — the heart of the course)

1. **Camera trajectory** — trace position, scale, and direction through the hardest movement.
2. **Edit continuity** — follow one performer, costume detail, or prop across every cut.
3. **Facial performance** — check whether mouth, jaw, eyes, throat, and timing act together.
4. **Body choreography** — track limbs, posture, weight, and reflections through repeated motion.
5. **World coherence** — keep landmarks, perspective, light, and background motion logically connected.
6. **Delivery constraint** — judge the result at its intended resolution, crop, screen, and duration.

Per-pass checks taught across lessons:
- Cut auditing: pause at every cut and ask what the camera or subject *would have had to do next*. Cuts cluster at body crossings, sharp perspective changes, and moments needing more depth. One cut proves little; a repeated pattern of cuts hiding the same difficulty is meaningful evidence.
- Nested-screen checksum (lesson 8): monitors/screens inside the shot must show the same event consistently at two scales — a demanding continuity detail that works as a built-in integrity check.
- Impossible worlds (lesson 10): spectacle does not excuse spatial questions. Freeze the busiest frame and ask ordinary questions: Is this still the same person? Where is the ground plane? Which way is the machinery moving? What lights the face? Complexity counts only if elements keep a stable role; the anchor rule is **one person, one object, one movement, one light source**.

## 9. ITERATION & FIXING

This course's version of "fixing" is fixing the *review*, not the clip:
- Replace adjectives with evidence another reviewer can find and challenge (e.g. lens distortion that varies with depth, a performer who stays recognisable across sets, highlights that follow movement).
- A result can pass one test and fail another — record both instead of averaging into a single score.
- Inconclusive is a legitimate verdict when the subject is too small/distant to inspect.
- The reviewer's output feeds production decisions: an evidence note can guide an edit, a model choice or a reshoot.

## 10. NUMBERS & RULES OF THUMB

- 6 review passes; exactly 1 pass per replay.
- 3-moment choreography check (entry / contact / recovery); replay 1 beat before and after a contact cut.
- 3 facial zones for strain (mouth+jaw / neck+throat / eyes+brow); watch muted first.
- 3 reverse-shot checks in drama (eyeline / light direction+flicker / developing reaction).
- 4-row verdict framework: Capability = passed stress test; Constraint = visible limit; Context = intended screen and crop; Verdict = safe and unsafe use.
- 2.5 demo = 720p claim; 2.0 comparison = 4K claim; verify in the current product before promising a delivery format.
- Anchors for surreal worlds: 1 person, 1 object, 1 movement, 1 light source.
- Note format: "I saw ___, so I would ___."
- Verdict pattern: usable for [delivery context], not for [failure context], because [visible evidence] holds while [specific constraint] does not.

## KEY TAKEAWAYS

1. Review one kind of evidence per replay — six defined passes (camera trajectory, edit continuity, facial performance, body choreography, world coherence, delivery constraint); never all at once.
2. Ban adjectives; every note must be falsifiable evidence in the form "I saw ___, so I would ___."
3. Describe camera moves with physical verbs (push, rise, drop, orbit, whip, settle); if you can only say "the shot changes," the edit is hiding the hard part.
4. Track one subject detail plus one scene detail through any camera move — both must move consistently.
5. Pause on every cut and ask what would have had to happen next; a repeating pattern of cuts at the same difficulty (body crossings, perspective jumps) is the real tell.
6. Judge faces muted first, and demand whole-face coordination (mouth/jaw, throat, eyes/brow) plus preparation-peak-release motion; too-small-to-inspect = inconclusive, not pass or fail.
7. For choreography, audit one repeated move at entry/contact/recovery and use reflections as a free second render of the truth.
8. Transformations and impossible worlds are continuity problems: anchors (identity, location, light) and consequences (damage that persists) matter more than the spectacle.
9. Always evaluate at the intended delivery resolution, crop, and screen size — Seedance 2.5's 720p motion strengths vs 2.0's 4K sharpness is a trade-off you must name per use case, and specs must be re-verified in the product before promising delivery.
10. Scoped verdicts beat scores: state capability, constraint, context, and safe/unsafe use — a clip can legitimately pass one test and fail another.


=== FILE: higgsfield-film/references/seedance-25/SEEDANCE-25-OS.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/SEEDANCE-25-OS.md)

=== FILE: higgsfield-film/references/seedance-25/capabilities.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/capabilities.md)

=== FILE: higgsfield-film/references/seedance-25/editing.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/editing.md)

=== FILE: higgsfield-film/references/seedance-25/long-video.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/long-video.md)

=== FILE: higgsfield-film/references/seedance-25/prompt-recipes.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/prompt-recipes.md)

=== FILE: higgsfield-film/references/seedance-25/prompting.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/prompting.md)

=== FILE: higgsfield-film/references/seedance-25/references.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/references.md)

=== FILE: higgsfield-film/references/seedance-25/safety.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/safety.md)

=== FILE: higgsfield-film/references/seedance-25/troubleshooting.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/troubleshooting.md)

=== FILE: higgsfield-film/references/seedance-25/white-model-storyboard.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/white-model-storyboard.md)
