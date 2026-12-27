# 07-vfx-edit-audio.md — Higgsfield Suite v4.3.0
> קובץ ידע. כל קטע מתחיל ב-'=== FILE: <skill>/<path> ==='. הפניה לנתיב (`references/...`, `modules/...`) = הקטע עם הנתיב הזה בקבצי הידע.

=== FILE: higgsfield-vfx-edit/SKILL.md ===
---
name: higgsfield-vfx-edit
description: >
  Higgsfield video editing and VFX specialist for EXISTING footage: Katana
  (edit supplied footage to a brief or remix a reference edit), Genjutsu
  (motion transfer, object replacement, named restyle looks), Higgsfield Isekai
  (model cameo — replace the people in a video with consenting users' photos),
  Editing Room (scene cuts; relight, camera move, new angle, swap person,
  change location, brush on a time range; free export), generative edits
  (Seedance 2.5 video_edit / extension, Kling 4.0 video-edit), Enhance Video
  (Kling 1:1 to 1080p), upscale, reframe, montage, captions, Higgsedit motion
  graphics, VFX on real footage. Built on 2 Academy VFX courses. Triggers:
  יש לי סרטון, תערכי, תחליפי, VFX, אפקט, ריסטייל, העברת תנועה, Katana,
  Genjutsu, Isekai, Editing Room, אפסקייל, כתוביות, מונטאז'.
---

# Higgsfield VFX & Edit: העורכת

**לפני הכל:** `references/CORE-RULES.md`. קובץ שהמשתמשת צירפה מאשר לבדוק אותו, לא להריץ ג'נרציה בתשלום.

## 1. איזה כלי

| הבקשה | כלי | קובץ |
|---|---|---|
| "תערכי לי את החומר לפי בריף", "תעשי כמו העריכה הזו" | **Katana** | `references/higgsfield-2026-12/workflows/katana.md` |
| העברת תנועה מסרטון לדמות, החלפת אובייקט | **Genjutsu**: `hf_mult_motion_control` / `hf_mult_replace_object` דרך `generate_video` | `references/higgsfield-2026-12/workflows/genjutsu.md` |
| "תהפכי את הסרטון שלי ל-…" (סרוג, טון, שמן…) | **Genjutsu Styles**: `get_presets source:genjutsu category:genjutsu-styles` | `references/higgsfield-2026-12/workflows/genjutsu.md` |
| "תכניסי אותי או אותנו לסרטון" | **Isekai** (`model: cameo`). **רק בהסכמה**, 1–10 תמונות, סרטון של 4–30 שניות, כ-2.5 קרדיטים לשנייה | `references/higgsfield-2026-12/workflows/isekai.md` |
| שינוי בטווח זמן: אור, זווית, תנועת מצלמה, החלפת אדם, לוקיישן, מכחול | **Editing Room** (`open_editing_room`). חיתוכים, קיצוץ וייצוא חינם; רק הג'נרציות בתשלום | `references/higgsfield-2026-12/workflows/editing-room.md` |
| שינוי תוכן בקליפ שלם | Seedance 2.5 `video_edit` (מחיר לפי אורך המקור), Kling 4.0 `video-edit` (‏HDR רק ב-1080p או 4K) | `references/seedance-25/editing.md` |
| הארכת טייק קדימה או אחורה | Seedance 2.5 `video_extension` | `references/seedance-25/long-video.md` |
| "Higgsfield Enhance" או שדרוג 1:1 ל-1080p | `/higgsfield-enhance-video` (Kling video edit, פרומפט עם תזמון ששומר כל שוט). **לא** `upscale_video` | `references/higgsfield-2026-12/workflows/enhance-video.md` ו-`enhance-video-brief.md` |
| אפסקייל פשוט | `upscale_video`: bytedance עד 4K, או topaz עד 2160p. ‏fps מעל 30 מכפיל את המחיר. אין תצוגת מחיר מראש | — |
| שינוי יחס או הרחבה | `reframe`, עד 60 שניות, `get_cost: true` | — |
| הרכבה, חיתוך, מוזיקה, כתוביות על קבצים גמורים | `/video-montage` | `references/higgsfield-2026-12/workflows/video-montage.md` |
| גרפיקה בתנועה בפרויקט Higgsedit | `/video-editing` | `references/higgsfield-2026-12/workflows/video-editing.md` |
| VFX על פוטג' אמיתי (שילוב AI בצילום) | — | `modules/10-vfx-real-footage.md` |

## 2. עקרונות
- **תיקון נקודתי, לא ג'נרציה מחדש:** Editing Room או `video_edit` על הטווח הבעייתי בלבד.
  - מפת התיקון הרשמית: מוצר, רקע או קצוות ← Edit video. אור ← Relight. מצלמה ← מייצרים מחדש עם תנועה אחת. סאונד ← מייצרים מחדש עם תיאור הסאונד. פנים או אדם ← Genjutsu Objects swap.
  - אם שתי בדיקות יציבות או יותר נכשלו, מייצרים מחדש. מקור: `references/community/blog-digest.md`.
- **אחרי כל עריכה:** משווים למקור. ‏`export_editing_room view:"split"` מייצא השוואה לצד המקור, בחינם.
- **Isekai:** לא משלבים סרטון משלך ותבנית באותה ריצה. לא שולחים פעמיים. לא ממציאים `preset_id`.
- **פוסט ו-QA לפני מסירה:** `modules/08-post-qa-delivery.md`.
- **תקלות:** `references/seedance-25/troubleshooting.md` ו-`modules/07-diagnose-and-repair.md`.

## 3. קורסי האקדמיה
- `references/courses/ai-vfx-real-footage.md`
- `references/courses/mix-ai-real-footage.md` (כולל עבודה בפרמייר)


=== FILE: higgsfield-vfx-edit/modules/06-generation-run-protocol.md === (זהה ל-higgsfield-film/modules/06-generation-run-protocol.md)

=== FILE: higgsfield-vfx-edit/modules/07-diagnose-and-repair.md === (זהה ל-higgsfield-film/modules/07-diagnose-and-repair.md)

=== FILE: higgsfield-vfx-edit/modules/08-post-qa-delivery.md === (זהה ל-higgsfield-film/modules/08-post-qa-delivery.md)

=== FILE: higgsfield-vfx-edit/modules/10-vfx-real-footage.md ===
# מודול 10 — VFX על פוטג' אמיתי

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 10. מודול VFX — פוטג' אמיתי (Video-to-Video)

מהלך אחד: קליפ אמיתי כ-`@source` → שינוי אחד בשמו → כל השאר נעול.

**שלד הפרומפט:**
```
@source: [factual description of the clip — subject look, action, setting, light,
camera rig/move, performance beats with timestamps].
Preserve his identity, face, wardrobe, performance and the exact framing, lens and
camera motion, unchanged throughout, frame-for-frame. Change only [X].
Do not re-frame, re-time, re-light or re-cut.
[optional] @ref — appearance, scale-texture and color reference only; ignore its
background and lighting.
Photoreal. 16:9. [N]s. [grade summary]. NON-IP. SFX only.
Continuous with the source: [the change — trigger at an exact second, spread
direction, pace, completion state; the new world in concrete physical nouns].
Integration: same key direction and softness as the source; the new element throws
light back onto the subject, casts soft contact shadows, sits behind edges; matches
grain, DoF and color temperature — never crisper than the plate.
Face and identity unchanged; camera identical frame-for-frame; only [X] is new.
No on-screen text or watermark.
SFX only: [diegetic list synced to beats]. No music.
```

**בחירת כלי (2026-12):**

| משימה | כלי |
|---|---|
| שינוי אחד בפוטג' (עולם, אש, יצור) — הנוסחה שלמעלה | Seedance 2.5 `video_edit` · Kling 4.0 `video-edit` (מקבל גם אש/קרבות ש-FLUX חוסם) · Kling 3.0 Omni Edit (עד 4 רפרנסים) |
| עריכת סרט שלם לפי בריף / רימיקס עריכה מרפרנס | **Katana** (`/katana`, `workflows/katana.md`) |
| החלפת אובייקט מתמונות | Genjutsu `hf_mult_replace_object` |
| העתקת תנועה מהפוטג' לדמות | Genjutsu `hf_mult_motion_control` |
| סגנון חדש על הפוטג' עם שמירת התנועה | Genjutsu Styles (`get_presets` category `genjutsu-styles`) |
| הסרת רקע / מסכה / עומק | `sam_3_video` · `video_background_remover` · `depth_anything_video` |
| תאורה / זווית חדשה לטייק | Editing Room Relight / Camera Move |
| גרין-סקרין לתוך רקע | Seedance 2.5 `omni_reference` — `seedance-25/editing.md` |

**חמשת הכללים:** עוגן אמיתי אחד בפריים · שים לב לקצוות · כבד את הפרלקסה · שנה דבר אחד בכל פעם · צלם ל-4K.
+ טריגר בשנייה מדויקת ("on his snap at ~2.2s") · אלמנט חדש מקבל רצון משלו (לא מחקה את הגוף) · יצור ספציפי מעוצב קודם ב-GPT Image 2.6 (או `/monsters` ליצור פוטוריאליסטי) · אפשר לבקש פתיח-מצלמה שלא צולם אם הוא "snaps back to a 100% match of the source framing".

**עריכת פוטג' בפרמייר — Quixel Plugin** (Window → Extensions → Quixel Plugin, דורש התחברות):
- **Edit Video** — פרומפט על כל הקליפ: "remove the car", החלפת רקע בשם הנוף + שעת היום.
- **Draw to Video** — מציירים מסכה על האזור (למשל בגד) ומחליפים רק אותו.
- **Video Generation** — פריים פתיחה + פריים סיום → ה-AI ממציא את המעבר ביניהם.
- **Reframe** — מרנדר כמה יחסים בבת אחת (9:16 / 4:3 / 21:9) להשוואה זה-לצד-זה; **Upscale** — בלי פרומפט בכלל.
- הוספת אדם לפריים = רפרנס דף-דמות + פרומפט של 3 מילים ("add an old man") — הספציפיות ברפרנס, לא בפרוזה.
- מולטי-קאם מטייק אחד: "create a multi shot with two different camera angles" (צד שמאל + לואו-אנגל), תמיד עם דרך חזרה לזווית האמיתית.

---


=== FILE: higgsfield-vfx-edit/modules/17-model-prompt-cards.md === (זהה ל-higgsfield-prompt-engineer/modules/17-model-prompt-cards.md)

=== FILE: higgsfield-vfx-edit/references/community/blog-digest.md ===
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


=== FILE: higgsfield-vfx-edit/references/higgsfield-2026-12/MODEL-GUIDE.md === (זהה ל-higgsfield-master/references/higgsfield-2026-12/MODEL-GUIDE.md)

=== FILE: higgsfield-vfx-edit/references/higgsfield-2026-12/models.md === (זהה ל-higgsfield-prompt-engineer/references/higgsfield-2026-12/models.md)

=== FILE: higgsfield-vfx-edit/references/higgsfield-2026-12/workflows/editing-room.md ===
# Editing Room (`open_editing_room` + `editing_room_*`) — digest

**What it is.** Higgsfield's web video editor ("Videoshop" job types) over ONE of the user's videos: automatic scene cuts at shot changes, then per-range generative edits on the timeline — **relight**, **camera move**, **angle** (new camera position), **swap person**, **change location**, **brush** (masked prompt edit) — plus cuts, trims, visibility, export. Free operations: create project, cuts, trims, save trim, render/export MP4. Paid: the generations.

**When to use (signals).** "Open my video in the editor", relight / change camera angle / camera move / swap the person / change the location / brush-edit a part of an existing video, re-cut scenes, compare edit vs original. For finished-file assembly/soundtrack/captions use `/video-montage` (see `video-montage.md`); for Higgsedit motion graphics use `/video-editing` (see `video-editing.md`).

## Entry tools
| Tool | Purpose / key params |
|---|---|
| `open_editing_room` | Open ONCE to browse projects or open a confirmed video (`video_input_id`) / saved project (`project_id`). Optional `name`, `autocut` (default true), `relight` draft `{prompt,start_ms,end_ms}`, or one `action`. Removals need confirmation in the editor. |
| `prepare_editing_room` | `operation:"send"` → Generate a saved edit in the OPEN editor (`project_id`, `editor_session_id`, `request_id` uuid, `action:{kind:"generate",edit_id,batch_size 1–4,max_credits?}`). Only when the user asks to generate. Queued ≠ submitted. `operation:"poll"` is for the editor. |
| `inspect_editing_room` | No args: list 24 projects (`cursor`). `project_id`: saved cuts, edit ids, ranges, version statuses. `catalog:"camera_moves"`. `project_id`+`export_job_id`: export status + MP4 URL. Unsaved editor changes invisible. |
| `export_editing_room` | Export saved timeline to MP4 **at no credit cost**; `view: "final"` or `"split"` (compare with original). Each call = new render. |
| `editing_room_create_project` | Project over `video_input_id`; scene detection unless `autocut:false`; poll `editing_room_get_project` while `scenes_status` pending (or `take_status` `conforming`). |
| `editing_room_set_cuts` | Replace scene cuts with `cuts_ms` (≤500); refused while video is still being cut. |
| `editing_room_save_trim` | Save a window (`in_ms`/`out_ms`) of a video or generation as a new video. No credits. |
| `editing_room_get_timeline` / `editing_room_save_timeline` | Read / replace timeline (schemaVersion 3: edits, versions, nextEditNumber, optional trim) with `base_revision` + `save_id`; conflict returns stored state. |
| `editing_room_render_timeline` | Render clips (≤200) into one MP4 at no cost; with `layout` (`side_by_side`/`stacked`) + `input_clips` = split view; poll `editing_room_get_results`. |
| `editing_room_get_results`, `editing_room_get_project`, `editing_room_list_projects` | Read helpers. |
| `editing_room_get_prices` | Price table (free read). |
| `editing_room_list_presets` | `catalog`: `angles`, `camera_moves`, `relight` (free read). |

## Action kinds (open_editing_room `action`)
- `relight`: `prompt`, `reference_image_ids` (exactly 1), `resolution`, `start_ms`/`end_ms` (≤600000 ms), `edit_id` to update.
- `camera_move`: `move_id` (from camera_moves catalog), `resolution`, range.
- `angle`: `azimuth` 0–359, `elevation` −30..90, `shot` `auto|ws|ms|cu`, or `text` (user's own camera words).
- `swap_person` / `change_location`: `prompt`, `reference_image_ids` (1–10).
- `brush`: `prompt` + `strokes` (≤32; points normalized 0–1, ≤512; `size` 0–1).
- `cut` / `remove_cut` (`at_ms`), `trim` (`start_ms`,`end_ms`), `set_edit_visibility`, `remove_edit`, `select_edit`.
- `resolution` enum: `480p`, `720p`, `1080p` (4k appears in price table only).

## Prices (from `editing_room_get_prices`, credits per second of edited range; version 918b70ad…) (לא אומת 13.12.2026)
| job_set_type | 480p | 720p | 1080p | 4k |
|---|---|---|---|---|
| `videoshop_genjutsu` | 2 (orig 3) | 7 | 12 (orig 20) | — |
| `videoshop_relight` | 3 | 7 | 16 | 34 with video / 28 without; +1.5 image credits |
| `videoshop_camera_move` | 3 | 7 | 16 | 34 with video / 28 without |
| `videoshop_edit` | 3.5 | 7.5 | 20 | 34 |
"with_video"/"without_video" = whether the original video is kept as input (as labelled in the table).

## Preset catalogs (free reads)
- **Camera moves** (18): `dollyin`, `dollyout`, `pushin`, `crashin`, `slowzoom`, `vertigo`, `craneup`, `cranedown`, `orbitleft`, `orbitright`, `orbit360p`, `orbitwalk`, `overhead`, `dutchpush`, `barrelroll`, `handheld`, `fpv`, `roboarm` (method `prompt` or `preset`; preset ones have `guide_seconds` 7–15).
- **Angles** (16): `front`(0/0), `q3l`(315/0), `q3r`(45/0), `profl`(270/0), `profr`(90/0), `back`(180/0), `ots`(150/10), `ots_left`(210/10), `low`(0/−25), `high`(0/45), `top`(0/90), `high_q3l`, `high_q3r`(±45/30), `low_q3l`, `low_q3r`(±45/−20), `rear_q3r`(135/0).
- **Relight** (16): Bold `bold-01`…`bold-10` (e.g. Golden hard Rembrandt, Red cyan hard cross, Luminous white beauty), Basic `golden`, `studio`, `moon`, `neon`, `rim`, `fire`. Each = lights with color/az/el/brightness/diffuse.

## Pitfalls
- Open the editor once; follow-ups reuse `project_id`. Generate only on explicit user request (`prepare_editing_room send`).
- Export/render use only saved, visible, placed, ready versions.
- Max range 600 s (600000 ms).

Source: Higgsfield MCP tool descriptions (`open_editing_room`, `prepare_editing_room`, `inspect_editing_room`, `export_editing_room`, `editing_room_*`) + free reads `editing_room_get_prices`, `editing_room_list_presets` (angles/camera_moves/relight), 2026-12-13.


=== FILE: higgsfield-vfx-edit/references/higgsfield-2026-12/workflows/enhance-video-brief.md === (זהה ל-higgsfield-film/references/higgsfield-2026-12/workflows/enhance-video-brief.md)

=== FILE: higgsfield-vfx-edit/references/higgsfield-2026-12/workflows/enhance-video.md === (זהה ל-higgsfield-film/references/higgsfield-2026-12/workflows/enhance-video.md)

=== FILE: higgsfield-vfx-edit/references/higgsfield-2026-12/workflows/genjutsu.md ===
# Higgsfield Genjutsu (`/genjutsu`) — digest

Source: `/genjutsu` (read 2026-12-13). No bundled references listed. Related Genjutsu rules from Katana (`generation.md` G10) noted at the end.

## What it is
Browse/choose Genjutsu presets, apply a named **Genjutsu Style** to the user's video, animate an existing AI Influencer character, recreate a selected video (Home "Recreate"), **transfer motion**, or **replace a subject/object**. Routes through `generate_video` / `execute_preset`; `genjutsu` is NOT a model id.

## Entry paths (alternatives, not steps)
- **Bare `/genjutsu`** or "browse presets": `get_presets({source:"genjutsu", category:"genjutsu"})` once and stop. Widget collects refs, shows settings + price, generates only when the user clicks Generate. Don't ask for media first.
- **Trending/top/popular**: `get_presets({source:"genjutsu", category:"genjutsu-trending"})` (community ranking, user-generated). User must select a specific preset; then resolve exact `preset_id`, keep that preset's model and driving video, check `execution.available`, input schema, readiness, price; `execute_preset` only once refs and budget exist.
- Curated examples: `category:"genjutsu"`; new community presets: `category:"genjutsu-new"`.
- **AI Influencer character sheet, no motion chosen**: `get_presets({source:"genjutsu", category:"genjutsu", initial_inputs:{character_sheet:[{id:"<sheet job UUID>", type:"image_job"}]}})` and stop. Don't build another sheet; don't call generate after opening.
- **Specific preset id, open settings**: `get_presets` with `source:"genjutsu"`, `preset_id`, `initial_inputs`; stop for review (opening ≠ generating).
- **Home Recreate** (`media_reference` video URL + optional `genjutsu_request` title/model/mode): use that video as source/driving reference; example id is a catalog card, not media. Ask for the user's reference images (never use the example's characters). No `open_home`. Import the URL once via `media_import_url`.
- Never infer a new generation from prefilled form state; never duplicate a widget-generated job.

## Genjutsu Styles (restyle every frame; motion/camera/framing kept)
1. Find: `get_presets({source:"genjutsu", category:"genjutsu-styles", query:"<style name>"})` (user's custom styles first, then Higgsfield catalog). Examples: Knitted Yarn World, Rounded Toy CGI, Expressive 2D Animation. Several matches -> ask; none -> browse without query.
2. Collect the user's video, **4–30 seconds**; up to **5 optional reference images** (characters, products, clothes) + optional prompt.
3. Price: `get_presets` with `preset_id:"genjutsu-style:<id>"`, `initial_inputs:{video:["<uuid>"], references:[...], resolution:"720p"}` -> `execution.cost_credits`.
4. Generate only when asked: `execute_preset({source:"genjutsu", preset_id:"genjutsu-style:<id>", inputs:{video, references, resolution, prompt}})`. Never twice; a refused style returns no job.

## Direct motion transfer / replacement (`generate_video`)
- Copy/mimic motion, actions, gestures, dance or **camera motion** from a driving video onto reference-image subjects -> **`hf_mult_motion_control`**.
- Replace/swap an object, product, garment or character in a source video using reference images -> **`hf_mult_replace_object`**.
- User's requested operation overrides the catalog example's original model.
- Params: `model`, `prompt` (user's brief), `medias`: reference images with role `image` + **exactly one** source/driving video with role `video`. Read `models_explore get` for current params first.
- Price-only: `estimate_video_cost` with confirmed media. Full prep: include all refs + the one video, read `input_check` (presence only), reuse `prepared_params`.
- Submit once, `jobs_wait` with `timeout_seconds:15`; widget auto-updates.
- `use_free_gens` NOT available for Genjutsu on this connector. `use_unlim` honored if explicitly requested.
- Multiple independent edited variants of one clip -> `/ad-multiplier` only when asked.
- Unconfirmed attachments: `media_upload_widget` (type `auto`, multiple true) as the only tool that turn; URLs via `media_import_url`.

## Practical Genjutsu notes (from Katana `generation.md` G10 / failure table)
- Prompt: one short sentence, max two, ≤40 words — the media carry identity, appearance, style and choreography. Empty prompt only when a preset contract allows it.
- Motion transfer pricing (historical): ~11 / 7 / 3 cr per second of driving video (1080p / 720p / 480p) (לא אומת 13.12.2026).
- Driving input under ~4 s -> HTTP 422 / rejected: export at 24 fps then ping-pong pad to 96 frames.
- Non-whole-second inputs -> truncated or extended with invented shots: freeze-pad to ceil(seconds).
- 25/30/50/60 fps cuts billed 1.25–2.5× and slowed: re-time to 24 fps before padding.
- Bare photo as image -> background pulled from the photo; prepare a source-aligned still.
- Burned text in driving video -> garbled caption copies; drive shorter parts cut at the reference's cuts.
- Two performers -> second may become a faceless mannequin or roles swap; check roles every take.
- Strobe/1-frame cuts -> shots reordered/merged; drive per cut and assemble in code.
- Wardrobe drift unless the clothing is prepared in the input image.
- Genjutsu is not a moderation bypass; never re-route a refused request.


=== FILE: higgsfield-vfx-edit/references/higgsfield-2026-12/workflows/isekai.md ===
# Higgsfield Isekai (`/isekai`, model `cameo`) — digest

**What it is.** Replaces the people in a video with the people from the user's photos, keeping the video's motion, camera, framing and sound. Runs on the user's own video or on a gallery template. Model id **`cameo`** (display name "Higgsfield Isekai") via `generate_video`; never pass `isekai` as a model id. Tags: video-to-video, character-replacement, reference. `supports_free_gens: true`.

**When to use (signals).** "Put me/us into this video", "swap the people in this clip with my photos", couple/family/friends story templates, bare `/isekai`.

## Consent (mandatory)
Only photos the user owns or has permission to use. Ask when other real people appear and permission is unclear; refuse non-consenting people; never take faces from search results or catalog examples.

## Entry paths (alternatives)
| Path | Call |
|---|---|
| Bare `/isekai` / browse | `get_presets {"source":"isekai"}` once; say the user can pick a template or send own video + photos; stop. Widget collects photos, shows price, generates on Generate click. |
| Kind of template | categories `isekai` (All), `isekai-individual`, `isekai-couple`, `isekai-family`, `isekai-friends`, `isekai-community` (user-generated; user picks). |
| Gallery template (`isekai:<id>` / `isekai:community:<id>`) | `get_presets {"source":"isekai","preset_id":"isekai:<id>","initial_inputs":{"media":{"<photo field>":["<image uuid>"]}}}` and stop; `execute_preset` only when user asks to generate (never after the widget already submitted). |
| Own video | `generate_video {"params":{"model":"cameo","medias":[{"role":"input_video","value":"<video>"},{"role":"images","value":"<photo1>"},…],"prompt":"<optional ≤2000 chars, @image1…>"}}` — video **4–30 s**, **1–10 photos**, one per person. Without prompt the model decides who replaces whom. |
| Template UUID supplied outside gallery | `generate_video` with `model:"cameo"`, `preset_id`, 1–10 photos, `slots` (`s1`,`s2`… per photo, in order) for templates with roles; community templates take no `slots`; no video, no prompt. Never invent a `preset_id`. |
Never mix own video and template in one run. Read `models_explore {"action":"get","model_id":"cameo"}` before first submission. Wait with `jobs_wait` (`timeout_seconds: 15`); don't submit twice.

## Price
- Run cost = source video length in seconds (rounded up; for a template, the template video's length) × **MAGI-2 per-second credit rate**.
- Free quote (`estimate_video_cost`, model `cameo`, no media): duration 10 → **25 credits**; duration 20 → **50 credits** ⇒ ~**2.5 credits/s** (2026-12-13).
- Gallery template price = `execution.cost_credits` in its `get_presets` detail; absent = unknown, not free. Template descriptions state length, e.g. "Little Reminder" 34 s, "Mirror Swap" 16 s, "Before the Ramen" 100 s, "The Red Riders" 120 s.
- Free generations: only on explicit request and when `free_gens` shows `cameo` left; pass `use_free_gens: true`; source ≤ 30 s; never falls back to credits.

## Gallery snapshot (2026-12-13)
134 templates total. Examples: Little Reminder, Soft Life, First Choice (solo); Mirror Swap, Fire and Calm, The Splash Guard, To Love and Be Loved In Return, They Call This Love, Her, Before the Ramen, Ginkgo Lake Date, Hanok Rain, Poppy Hill Drive, Race Down the Shore, Paris Skate Date (couple: "You, Your partner"); The Ice Wall (Mom, Son), Time-Out for Two (Mom, Son, Dad); Magic Brush, The Red Riders, Fallen Angel (solo).

Source: Higgsfield MCP `get_preset_instructions {"preset":"/isekai"}`, `get_presets {"source":"isekai"}`, `models_explore get cameo`, `estimate_video_cost` (cameo), 2026-12-13.


=== FILE: higgsfield-vfx-edit/references/higgsfield-2026-12/workflows/katana.md ===
# Katana (`/katana`) — digest

Source: `get_preset_instructions /katana` + references `generation`, `creative-quality`, `stills` (read 2026-12-13).

## What it is
Editing workflow for (a) creative edits of **supplied footage** to a brief, and (b) **reference remixes**: study a reference edit (TikTok/Reels/Shorts-style) frame-by-frame and author a NEW edit for the user's subject in its visual language (rhythm, energy, textures, typography, transitions, music relationships). Not for: analysis alone, standalone subject swap / restyle / motion transfer, ad variants (-> `/ad-multiplier`), or adapting only an ad's persuasive structure.

## Entry / task selection
- Bare `/katana` with no media/brief -> open `get_presets({source:"katana"})` and stop (no question, no generation).
- `/katana/<slug>` = same workflow with that preset's published video as the reference + its CMS prompt as additive context. User request takes precedence. Never guess a slug; unnamed preset -> open gallery so the user picks.
- Explicit Katana + reference video + subject image = full production request even with no text brief (video = edit reference, image = output hero).
- Supplied media + editing brief ("make a sigma edit out of it") = creative edit of the footage itself, not a reference remix.
- Brief with neither reference nor footage -> discover a reference autonomously (TikTok Creative Center, YouTube Shorts search; shortlist up to 3, actually inspect full playback; record popularity evidence with date).
- Attachments with no requested result -> inspect/describe only. Analysis-only stays analysis-only.

## Core rules
- **Every reference deliverable is a remix**, never shot-for-shot rebuild or hero-swap inside the reference footage — even if user says "copy 1:1". Locks (song, opening shot, title, wording) apply only to the locked element.
- Save `analysis/task-contract.json` (`explicit_locks`, `creative_freedoms`, `references`) before planning.
- **Hero wears the clothing from the user's own image in every scene** unless user asks otherwise. Never the reference performer's outfit, never an invented one.
- **Fully autonomous**: no questions, no consent/credit confirmations, no choice menus, no font requests, no "want me to continue?" endings. Progress messages are statements.
- All processing in the Higgsfield sandbox (`sandbox_exec`, engine at `$HF_WORKFLOWS/katana/scripts`, start with `source "$HF_WORKFLOWS/katana/scripts/rr.sh"`). Never local ffmpeg. If sandbox unavailable: free prep only, end with one declarative line.
- One tool search at chat start loading all needed tools (sandbox_exec, get_preset_instructions, get_presets, media_upload/confirm/import_url, generate_image/video (+_batch), estimate_image/video_cost, jobs_wait, show_generations, balance, transactions, get_preferences, create_project, remove_background, show_result). Never search again.
- Context budget: open each reference file once, only when needed (compositing.md at assembly; qa-delivery.md after first full render). After each durable stage run `rr_save` and post `RESUME katana slug=<slug> state=<STATE_URL> stage=<stage> jobs=<id>:<status>,...`. A new chat restores with `rr_restore` and never re-pays listed jobs.

## Spend / budget
- Read budget.md before any paid op. Free analysis first, then a finite plan with quotes via `estimate_image_cost` / `estimate_video_cost` (the `get_cost` quote: no job, no charge). A `generate_*` call is never a price probe.
- One finite cap for the whole workflow (`ledger.py cap`) before the first paid job; never raised automatically. Downstream jobs keep `"<result of LINE>"` placeholders until upstream completes.
- Canary per family first; then remaining independent jobs of one kind in one `generate_*_batch` call (≤12), within plan concurrency (`balance` gives plan; "Rate limit reached: max N concurrent job(s)" gives N).
- Attempts: max 3 per still (registered takes + one documented re-roll per take; a one-take line has 2), one corrective retry per failed video job. Reconcile timeouts against jobs/transactions before retrying (never auto-resubmit after transport timeout: double charge risk).
- Never buy credits/top-up/subscribe.

## Reference analysis (mandatory gate before any paid step)
- Every reference video read **frame by frame**: `analyze_ref.py`, `energy.py map` (-> `analysis/energy.json`: cuts, flashes, shake bursts, camera moves, hits with rates per second), `viewproof.py stamp` + log every page; ledger refuses paid steps until `viewproof.py status` passes.
- Drawn/stylised cuts: `style.py census`; record each cut's medium and the **style owner frame** in `analysis/style.json` (a drawn cut showing a character's face — never a title card or opening frame).
- Records required: `analysis/coverage.json`, `seconds.json` (per-second notes incl. final partial second), `breakdown.json` (format_lock: measured fps, frame count, PTS, audio offset), `motion-reviews.json`.
- Per cut/second: content, subject visibility, camera & subject motion, cadence, text (wording, glyphs, spacing, animation), effects (start/peak/end, direction, intensity, easing, layer order), transitions, audio events. Correct auto cut detection incl. one-frame inserts.
- Don't normalize/crop/transcode the reference master. `output_target` chosen separately in `plan/creative-plan.json`.

## Creative plan
- Concept, causal arc or visual motif, setup/payoff, intentional visual rhymes. Don't force conflict/plot onto product/abstract edits.
- `plan/creative-plan.json`: concept, `output_target` (dims, aspect, fps, duration, audio interval), shot roles (hook, context, hero, action, detail, contrast, payoff...), intended actions & cameras, reusable assets, reference evidence, text & sound plan, and `energy` (where reference's flashes/shakes/moves/hits land on output timeline).
- Routing priority: suitable existing footage / whole-plate editing -> image prep (source frame + supplied identity) -> **Seedance 2.5** when genuinely new motion is needed. Motion transfer only where a specific performance/camera path is required. A still + code can suffice for holds/pans.
- **Energy**: keep the reference's flashes, shakes, punch-ins, zooms, whips, glitches at similar rate/intensity. Generated plates come back calmer (~1/3 of reference camera movement) — put the rest into the EDL as camera work (`shake`, `handheld`, `pan`, `punch`). Also write the energy into prompts with magnitude ("fast handheld push-in", "whip pan left", "hard shaky tracking").

## Model locks
- **New video footage: only `seedance_2_5`** (drafts, retries, extensions too). Never Kling/Veo/Wan/other Seedance to save credits. Only exception: `hf_mult_motion_control` (Genjutsu motion transfer) for a shot needing particular source motion, or a verified Genjutsu preset.
- Location plates: **photoreal look -> `soul_cinematic`** (quality `1.5k`/`2k`, ≤1 input image, ~0.12 cr/image; quote `credits` rounds to 1); **stylised look -> `gpt_image_2_6_flare`** (quality high, 2k; style owner `@image1`, location evidence `@image2`; plan line `"location_plate": true`).
- Every distinct location of a newly generated scene needs its own environment-only plate (no people), reused across shots. Passed to Seedance as separate `role:"image"` media. Never let Seedance invent location from text alone.
- **People check on plates**: Soul Cinema drew a person into 6 of 8 measured plates despite "no people", and ignored cartoon styles (2/2). `faces.py detect` is a free first filter; then visual check. Soul Cinema plate lines register `takes: 2`.
- Photoreal identity input to Seedance = user's photo as supplied or a G1 character sheet (`seedream_5_5` / `soul_2`) — **never a generated hero still or hero-in-location composite** ("slop input"). Stylised identity = accepted keyframe.
- Stills/keyframes: `gpt_image_2_6_flare` (stylised default) or `gpt_image_2_6` "Sunburst" (identity-first); `nano_banana_2_1` cheap secondary fallback; `seedream_5_5` only photoreal identity-first. Explicit `quality: high`, `resolution: 2k`.
- Genjutsu prompts: one sentence, max two, ≤40 words; references carry appearance/motion.

## Seedance 2.5 `omni_reference` (G7/G8) — tested facts
- Params: `model: seedance_2_5`, `mode: omni_reference`, `duration` (integer 4–30), `resolution`, `aspect_ratio`, `bitrate_mode: "high"` (free), `generate_audio: false` (model default is TRUE), `medias` with `role:"image"` entries (composition/style/keyframe, identity, location plate). `start_image` role exists (in omni_reference treated as a reference; pick in-points from returned frames). Default if unset: t2v, 720p, 5 s, 16:9, audio on. `t2v` rejects all reference media.
- **Never send audio refs** to Seedance (audio ref + generate_audio:true -> nsfw 4/4; it re-speaks audio refs).
- Price (live quote 2026-12-13): **16 / 7 / 3 cr/s at 1080p / 720p / 480p** (4k: 28), same for t2v/omni/extension; audio, bitrate, aspect, ref count don't change price. Verified: 10 s 720p 4:3 = 70 cr.
- Output 24 fps. 720p 4:3 = 1112×834 H.264; 1080p 4:3 = 1664×1248 HEVC Main10. 10 s plate = 241 frames.
- Multi-shot plate duration = Σ slots, slot = clamp(2 × needed screen seconds, 2, 4). Continuous routine: ceil(1.6–2 × routine length), must-have beats in first half. Don't pad to 15 s (a past project generated 11× what it used).
- Prompt shape: header (what each `@imageN` is + exhaustive identity/garment inventory "in every shot"), optional prop line, style & scene line, `Shot n (a-bs): role, framing, action`, closing line. Timecodes are **ordering hints** — gestures arrived 1.5–2.7× late in some plates, on time in others; pick in-points from contact sheets.
- Selfie/UGC plate skeleton: capture device; hero (identity ref, user's clothing); location; light; camera/framing; action routine; timestamped beat list; expression & cut structure. Don't ask for "repeat the same routine".
- Avoid backlit silhouettes, specular glints, props into lens, low-angle faces under a threshold/xerox look. "Barely visible smirk" -> coy grin.
- **Draft mode**: `draft: true` bills 480p rate (3 cr/s), output 752×560, finalize within 7 days via `draft_job_id`, finalize always 1080p and full price -> draft+finalize ≈ 1.19× direct 1080p; only pays if >~16% of direct takes would be rejected.
- Re-roll a failed shot as single-shot job of max(4, ceil(2 × slot)) s.

## Stills (keyframe-first, star topology)
1. S1 primary hero keyframe: style owner frame `@image1` + user photo `@image2`. Nothing else generated first.
2. Judge (`prodcheck.py styleframes`, verdict `match`/`rewrite` in `qa/styleframes.json`).
3. S3 secondaries all use the accepted keyframe as `@image1`, photo `@image2`, optional composition frame `@image3`, location plate `@image4`. Never chain secondary->secondary.
- Keyframe prompt order: (1) style owner sentence with 9 concrete descriptors (outline, shading, eyes, nose & mouth, skin, hair, proportions, palette & light, background) — "anime style" teaches nothing; (1b) stylisation lock (likeness via face shape, hair, skin tone, build; construction from the reference; "a drawing, not a photo, not a 3D render"); (2) exclude reference performer's named items; (3) identity owner: photo's face, hair, exactly the visible garments (hidden garments stay unobserved, never named); (4) the shot in 1–2 sentences; (5) rendering lock repeated at end; (6) exclude photo's background/lighting/accessories (earphones, cables...); (7) "No text or lettering anywhere; signs are blank shapes"; (8) no face blending.
- Measured (2026-10-13): gpt_image_2_5 flare best style adherence & repeatability (3/3), obeys text lock; nano_banana_2_1 generic face, composition moves; seedream_v5_pro best likeness but drifts; ideogram_4_5 violates no-text, copies reference character traits; flux_3_image ~7 min per image. Aliases: `nano_banana_pro` served as `nano_banana_2`; `nano_banana_2` served as `nano_banana_flash`.
- A good likeness in the wrong medium is a `rewrite`; right medium + weaker likeness is acceptable.
- Verified: accepted cartoon keyframe + flare beach plate -> one seedance_2_5 omni 720p 5 s shot kept style, design and plate geometry (35 cr).

## Never change faces with code
No crop/paste faces, landmark warps, local face-swap/beauty/restoration, face-only grades. Code may: time, move/scale the whole plate, composite complete generated subjects, whole-shot grades, separate text/graphics. Face fixes only via model regeneration within the plan.

## Typography, music, SFX
- Text planned before generation, rendered as a separate final overlay; choose fonts by glyph geometry; verify glyph coverage. Never ask for fonts. Locked source text: reuse its pixels/outlines.
- Use real recorded music (keep source track if it fits; else a TikTok/stock track). **Never synthesize music/beats/SFX in code.** SFX from bundled CC0 library first (`sfx.py bed`). Lyrics: preserve supplied lyrics/timing as a separate text pass; never fetch protected lyrics.
- Three motion reviews (rhythm/timing; spatial motion & continuity; distinctive detail & polish) before generation, on previews, and on final render — internal, not paid takes.

## Assemble / QA / deliver
- Before final render: `energy.py check` and `prodcheck.py ranges` must pass (no source frame placed twice unless reference repeats; no placement in logic bad ranges; every generated clip has a logic verdict — `prodcheck.py logic`: whole frame every 0.5 s at ≥960 px; hands, props, merging, identity, stray text).
- Before first Seedance job of a family compare accepted stills with reference frames (`prodcheck.py styleframes`).
- Inspect the full output per second; deliver the size-capped file from `deliver.py` (not the near-lossless master); display with `show_result` action `"katana"` (media_id or url). Report actual spend, unresolved deviations; label partial results; end without questions.


=== FILE: higgsfield-vfx-edit/references/higgsfield-2026-12/workflows/video-editing.md ===
# Video Editing / Higgsedit (`/video-editing`, v1.0) — digest

Source: `/video-editing` + references `motion-language`, `title-animation`, `assembly` (read 2026-12-13). Other refs: compose, clip-geometry, animation-contract, caption-titling, caption-systems, workflows, editor-measured, provenance, shot-blueprints, failure-modes.

## Scope
Edit supplied footage or author **file-backed motion graphics** with **Higgsedit** (native Node CLI): cuts, trims, soundtrack changes, native layouts, animated text, shaders, overlays, title cards. NOT for: analysis/summaries/critique of a video, footage generation, generative restyling, transcription, subtitle translation/review, ordinary speech-caption burning (-> `/video-montage`).

## Runtime
- Targets native CLI **v0.14.0** only (pinned release `f39e3bc5882b` in `/opt/fable/VERSION.json`). Authority: `higgsedit --help` and `types/fable.d.ts`. Mismatch -> report; don't install/substitute.
- Project = `project.json` + `media/` + `renders/`. Project size/fps fixed at creation.
- `sandbox_exec` is ephemeral: reserve output with `media_upload`, then download inputs + build + render + verify + `curl -f -X PUT` in ONE sandbox call; `media_confirm` only after HTTP 200. Deliver the confirmed URL — **no MCP tool publishes an editable project or hosted editor link**; no browser visual-editor sync.

## Capabilities
| Area | Features |
|---|---|
| Media | import images/video/audio; trims, cuts, fitting, audio mixing |
| Layout | persistent frames: column, row, equal-column grid, absolute; fill/hug sizing |
| Graphics | text, shaped fonts, rectangles, gradients, paths, Lucide icons, masks, mattes |
| Motion | raw keyframes, frame choreography, shared counters, token text, transitions, 2.5D camera |
| Effects | standard filters, shadows, motion blur, custom GLSL, image textures, animated uniforms |
| Output | PNGs, contact sheets, MP4/MOV/MKV, H.264, H.265/HEVC Main10, AV1, target bitrate, editable projects |

## Script API (JSX/TSX, no React/DOM/HTML)
- `await project({dir, size, fps, background})`; `await p.add(file)` -> handle; `p.cut(handle, {from, dur, at, fit})` (from = source s, at = timeline s; omitted `at` appends); `p.compose(nodes, {at, dur, name, camera})`; `p.duration()`, `await p.read()`; `await p.frame(time, out)`; `await p.render(out, {draft, depth, codec, bitrate, accel, shards, concurrency, lossless})`.
- Commands: `higgsedit build edit.jsx` (replaces the timeline), `inspect PROJECT --id ID --at 1.2`, `frame PROJECT 1.2 --out`, `sheet PROJECT --times 0.1,1,1.8`, `render PROJECT --depth 10 --codec hevc --bitrate 8M --out`, `do PROJECT VERB --help`, `probe`, `check`, `doctor`, `fonts list|add`, `icons QUERY`, `--range START:END`.
- Existing/shared/human-edited projects: inspect fresh and use bounded `do`/`ops`, never a whole-script rebuild.

## Assembly rules
- Composed `media` nodes are **picture-only** (`muted`/`volume` add no audio) — keep audio on the spine via `p.cut`, or mux/mix after render. Audio can't share a track with visual clips; extra beds via `duck` verb or ffmpeg.
- Export: default depth 8 = H.264; depth 10 = HEVC Main10 or AV1; lossless -> FFV1 in MKV/MOV. `bitrate` integer bps (CLI `8M`/`8000k`); a target, not CBR; incompatible with lossless. Render reports flag 8-bit compositor fallbacks; GLSL pixels are RGBA8.
- Unsupported: HTML scenes, runtime animation callbacks, native LUTs, shader adjustment nodes. Browser shader previews ≠ native output.

## Motion mappings (native features, not presets)
Entrance/hold/exit = frame `motion.enter`, `settle`, end-anchored `exit`; pop/overshoot/spring = choreography easing or raw scale keys; staggered cards = `motion.timeline.stagger` (`each`); word/char/line arrival = text `motion.by`; wipe/highlight = frame `clip` + `reveal` or animated mask; counter & bar = timeline leaf with `targets` + `counter`; state replacement = timed siblings / opacity / sequence transitions; repeated movement = finite `animate` chain with `repeat`; connector morph = mask wipe or `d`/`morphTo` + `morphProgress`; camera move/parallax = parent frame transforms or compose camera with top-level `z`; particles/glitch = finite generated shapes + deterministic keyframe tables. Mask wipe ≠ stroke draw; shaped glyphs support `textDrawProgress`.

## Title animation primitives
Move/scale/rotate/fade (`animate` or frame `motion`); blur & color (raw `animate`); token entrance (`text.motion` by char/word/line); wipe (`reveal` or mask `maskWidth/maskHeight`); outline/draw-on (`strokeColor`/`strokeWidth`, `textDrawProgress`, path stroke); reflowing resize (animate frame width/height); 2.5D camera (`z` + `compose(..., {camera})`); effects with `property:"effectParam"`, `effectIndex`; motion blur `motionBlur: true` or `{samples, shutter}`.
Timing: animation times local to node; keyframe times strictly increasing, within node lifetime; children fit parent's half-open lifetime; components compile at local time zero. Easing: named curves or cubic-bezier; choreography also steps, overshoot, bounded spring. Text uses flat `strokeColor`/`strokeWidth`; `path()` accepts M/L/H/V/C/Q/Z.


=== FILE: higgsfield-vfx-edit/references/higgsfield-2026-12/workflows/video-montage.md === (זהה ל-higgsfield-film/references/higgsfield-2026-12/workflows/video-montage.md)

=== FILE: higgsfield-vfx-edit/references/courses/ai-vfx-real-footage.md ===
# AI VFX on real footage — technique notes

> הערה: הקורס צולם על Seedance 2.0. בסקיל הזה הכל מבוצע ב-Seedance 2.5 (עד 30 שניות, עד 4K).

Source course: `ai-vfx-real-footage` (11 lessons), Higgsfield Academy. These are our own technique notes, written after studying the course; they contain no prompts copied from it. For the course itself, see higgsfield.ai/academy.

Core idea: big VFX shots from ordinary camera clips, with no green screen, rotoscoping or tracking. It's one move repeated, video-to-video in Seedance, at three levels of difficulty.

## 1. Pipeline

1. **Shoot a real clip** already knowing what it will become. That planning happens on set.
2. **Give the clip to Claude.** Claude reads it as frames, so it knows the person, the movement, the light and the camera move.
3. **A Seedance prompting skill writes the prompt**: a keep-list (everything that must stay exactly as shot) plus one change instruction, including the second the effect starts. The human's job is to say clearly what should change.
4. **Optionally design a reference image** (e.g. a creature) in GPT Image and attach it.
5. **Run in Seedance** with the clip attached as the video input, at native 4K.
6. **Crop**: at 4K, one generation can yield 2–3 sharp shots.
7. **Iterate one change at a time.** When a look drifts, attach a mood reference image instead of adding more words.

Three levels:
- **Level 1, swap the world** around an untouched performer.
- **Level 2, change one element** (head on fire, a hand becomes a snake, creatures behind you).
- **Level 3, handheld showcase**: moving camera, where angle, parallax and shake all change at once.

## 2. Real-footage input

- The clip keeps everything that makes the shot yours (walk, timing, clothing movement); only what you name changes.
- **Source block**: tag the clip (`@source` or a video tag), then write one dense factual paragraph about what's in it: appearance details, action, location, light, camera rig and move, and key performance beats with timestamps.
- **End the source block with a preserve/change contract**: preserve identity, face, wardrobe, framing, lens and camera motion; change only X; do not reframe, retime, relight or recut; carry the source over one-to-one.
- **Good source footage** has a clear real anchor near the camera (face, hands, dashboard), a performance beat to hang the effect on (a snap, a turn, quickening steps), and a move that already suits the destination world (e.g. monkey bars that can become temple rungs, stairs that can become a ship deck).
- **One sentence at a time**: the human instruction is one blunt sentence; the skill expands it into the full keep-list. To learn, copy a working prompt and change one thing.

## 3. Techniques

### World swap, near-static camera
- The keep-list locks identity, wardrobe, gesture, framing, lens and handheld motion.
- Keep the real world for the first beat, then flip on a named trigger. A sun flare blooming to white works as a wipe that hides the transition.
- The new world keeps the same key light direction, adds only plausible bounce light, matches lens, depth of field and grain, and gives the subject a soft contact shadow so he isn't pasted in.

### World swap, moving camera (driving)
- The keep-list grows: subject, car, seatbelt, rig framing, camera position and driving motion preserved; replace only the background.
- Because the model works from your plate, the new world inherits the real motion, so parallax comes out right automatically.
- The generated world relights you for free (neon across paint, lava glow under the chin).
- One locked plate, many worlds: rerun the same keep-list with different world paragraphs; declare a time-of-day change up front.

### One element on yourself (fire)
- One sentence; everything else locked.
- Video-to-video makes the effect ride the head as it turns.
- **The effect must light the subject**: firelight on face, neck and nearby glossy surfaces. Fire that doesn't light the face always looks like a sticker.
- Details: ignition point and spread direction; hair keeps its shape; heat haze warps the background; embers die in the air. Native 4K keeps fine particles clean.

### Body-part transformation (hand → snake)
- Hands are universally known, so the fix is restraint: change only that arm; lock everything else including the spoken performance.
- Tie the morph to a spoken line, state its pace (quick, but neither abrupt nor slow), and give an end state (no hand remains).
- **Give the new thing its own will**: it moves independently and never mirrors the other hand, or it reads as a graphic.
- **Match the daylight**: same key and softness, contact shadow where it meets the sleeve, matched haze, depth of field, lens and grain; never crisper or a different colour temperature. Ban the CGI/plastic/game look.

### Add a creature with a reference image
- Design it first and attach it, scoped to appearance, texture and colour only; ignore the photo's background and light.
- **Request coverage you never shot**: a short telephoto opening (~300 mm look) that snaps out to land exactly on the original framing, after which your take plays with lip-sync intact. One generation, two shots.
- Anchor it: claws on ledges, soft contact shadows, same key direction, matched haze and depth of field so it sits at the right distance.

### Full handheld reskin
- Motion-transfer clause: action, stance, timing, expression and the full camera path stay exactly as shot; only wardrobe, environment, grade and audio change.
- **Let the model add physics you didn't shoot**: slipstream in hair and clothes, propeller blur, banking, clouds in parallax. This invented physics sells the shot.
- **Reskin = one-to-one object mapping**: each real object is named with its new identity (ladder rig → old iron rungs in stone; ground → chasm; handrails → rigging). Wardrobe and grade change in the same pass.
- Rule: lock the motion, rebuild the world. The more your real move stays put, the more the world can change.

### Living giants
- Lock them into your light (same overcast daylight, grade, mist, rain, aerial perspective, wet contact shadows, reflections).
- Hide them in your atmosphere: behind mist and trunks, never fully crisp, long-lens shallow focus, rain between camera and animal.
- **Weight sells size**: slow, heavy, minimal motion (neck sway, blink, breath, heavy steps); never fast, floaty or looping. Skin: wrinkled, cracked, matte, muddy.
- Time the scare to the performer's own beat (the creature moves as he turns).
- Several creatures: declare one species and build for all, then describe the anatomy once in detail.

### Maximum chaos with a full relight
- An ordinary walk down stairs can become fleeing across a storm-hit ship: reskin mapping + wardrobe + night storm relight.
- **Scale is in the light**: everything shares the same cold storm light and the same lightning flashes; wide framing, haze and strong foreground/background separation.
- Scale devices: tentacles bigger than the mast, some far in the background only for scale, never the full body, water pouring off, detail revealed only in flashes.

## 4. Assets

- One still in the whole course: the creature reference, designed in GPT Image and scoped to appearance only.
- Naming: the video as `@source` or a video tag; images as id tags or an inline handle.
- Environment stills come back as a fix: if a graded mood drifts, attach one environment image as a mood-only reference.

## 5. Video settings

- Seedance video-to-video on Higgsfield, native 4K (real resolution, not an upscale).
- In every prompt, as text: realism flag, 16:9, a duration in seconds (5–12 s in the course), an audio policy (SFX only / SFX + source dialogue), no music, a no-real-brands line, and no on-screen text or watermark.
- Why 4K: at 1080p fine detail warps, text garbles and lip-sync drifts when cropping.

## 6. Prompt skeleton

1. **Source block** with a factual description and the preserve/change contract.
2. **Reference block(s)** (optional), each with a scope sentence.
3. **Spec line**: realism, aspect, duration, grade summary, a one-line preserve/replace recap, the no-brands line, audio mode.
4. **Shot/action body**: a continuous shot matching the source frame for frame; what the subject keeps doing; the change with trigger time, direction, pace and end state; the new world in concrete physical nouns; how added elements behave.
5. **Integration/lighting paragraph**: same key direction and softness, the new element graded into the plate, contact shadows, matching exposure, colour temperature, lens, bloom, grain, depth of field and haze; never pasted or crisper.
6. **Lock-down recap**: identity, performance and camera identical; only X is new; no text or watermark.
7. **Audio**: diegetic sounds synced to the beats; no music.

Units: trigger times in tenths of a second, lens looks in mm, hex codes for design colours, grading vocabulary (teal/amber, crushed blacks, bloom, grain, anamorphic falloff).

## 7. Camera language

- Describe the camera twice: factually in the source block, and as a lock in the body (same move, framing, scale and shake, frame for frame).
- Handheld shake is preserved, never smoothed; it is part of the realism.
- You can prepend invented coverage, as long as it returns to an exact match of the original framing.
- On a moving camera, specify that new world elements share the camera's parallax direction and speed.

## 8. Iteration

- One change per run.
- **Looks pasted on**: add light spill, contact shadows and occlusion behind edges.
- **An added limb copies your gestures**: give it independent behaviour.
- **Too crisp or wrong colour**: grade it into the plate and hide it in atmosphere.
- **Night relight**: face drift is more likely, so check the face on the first take.
- **Mood drifts**: attach a mood-only reference image rather than more prose.
- **A creature looks CG**: ask for documentary realism, a wet matte hide, slow heavy motion and living eyes.

## 9. Numbers and rules

- Five rules: keep a real anchor; watch the edges; respect parallax; change one thing at a time; shoot for 4K.
- Trigger timing to tenths of a second; a prepended opener of about 1 s.
- 5–12 s, 16:9, native 4K; 2–3 usable crops per generation.
- Never show a whole creature crisp.
- First attempt: add something behind you.

## Key takeaways

1. It's one move: video-to-video, the same shot out with only the named part changed.
2. Claude reads the clip and writes the prompt; you supply one clear sentence.
3. The keep-list is the trick, and it grows with camera movement.
4. Always keep a real anchor in frame.
5. One change reads as a transformation; many changes read as a glitch.
6. Tie every effect to a performance trigger at an exact second.
7. Integration is lighting: lit by the scene, lighting the subject back, shadowed, behind edges, never crisper.
8. Design specific looks as scoped reference images; re-attach mood references when a look drifts.
9. You can ask for coverage and physics you never shot.
10. Generate at native 4K for detail, lip-sync and crop room.


=== FILE: higgsfield-vfx-edit/references/courses/mix-ai-real-footage.md ===
# Mixing AI with real footage on the timeline: technique notes

> הערה: הקורס צולם על Seedance 2.0. בסקיל הזה הכל מבוצע ב-Seedance 2.5 (עד 30 שניות, עד 4K).

Source course: `mix-ai-real-footage` (10 lessons), Higgsfield Academy. These are our own technique notes, written after studying the course. No prompts are copied from it. For the course itself, see higgsfield.ai/academy.

Subject: the other half of AI video, editing footage you already shot. The course does it directly on a Premiere Pro timeline through an AI plugin panel, so each edit stays inside the edit instead of a separate render pipeline. The quality bar is a real-or-AI guessing game: in a finished edit, nobody can tell which part of a frame was filmed and which was repainted.

## 1. Pipeline

1. **Install and connect the plugin**: download it from the provider, run setup, open it from Premiere's extensions menu, and sign in inside the panel. It can't generate without a signed-in account.
2. **Eight timeline edits**, roughly from easiest to most creative:
   1. Remove an object.
   2. Add a person or element.
   3. Change clothing.
   4. Swap the background.
   5. Build a transition.
   6. Generate new camera angles.
   7. Reframe for social.
   8. Upscale old footage.
3. **Each result drops back onto the timeline** in place of the original clip.

The plugin has four modes: edit-video (a prompt applied to the whole clip), draw-to-video (paint a mask, then prompt), video generation (bridge a start frame to an end frame), and the reframe and upscale buttons. Choosing the right mode for the job is the real skill.

## 2. Real-footage input

- The input is any clip already on the timeline, including flaws you only noticed after the shoot. Don't reshoot; erase.
- In edit-video mode, pick the clip and say what's wrong or what to add. There's no manual tracking.
- In draw-to-video mode, localise the change by painting a mask instead of describing where it is. Everything outside the mask stays untouched.
- The performance, framing and lighting of the plate stay locked. Only the named or masked element changes.
- Prompts are usually one sentence. References and masks carry the specifics.

## 3. The eight edits

- **Remove an object**: edit-video mode, a plain sentence naming the object, generate, then drop the result back. Same shot and performance, object gone.
- **Add a person**: the same mode, plus a character-sheet reference for the likeness (e.g. an older version of the presenter walking behind). With the reference attached, the prompt needs only a few words. The pass adds to the scene rather than replacing it.
- **Change clothing**: draw-to-video. Paint over the body, name the new outfit, and generate. The swap holds for the whole clip, and nothing outside the mask changes. Wardrobe is a localised edit, so masking beats describing.
- **Swap the background**: edit-video mode, not masking. Describe the new setting and name **the view and the time of day**. Environment and lighting change; subject, pose, gestures and framing carry over. A long-form background swap follows the same structure as the VFX course: source description with a preserve/change contract, spec line, the new world, a relight paragraph that blends the original key light with the new world's light, an identity lock, and diegetic SFX.
- **Build a transition**: instead of hiding an abrupt cut, generate it. Video-generation mode takes the outgoing shot's last frame and the incoming shot's first frame, plus a one-line description of the transition, and invents the motion between them.
- **New camera angles**: one request for a multishot with two extra angles (e.g. from the side and from lower down), both generated from a single take. You can always switch back to the filmed angle.
- **Reframe**: generate several aspect ratios in one run (e.g. 9:16, 4:3, 21:9), compare them side by side, and choose by eye. In the demo, the vertical version felt too narrow, so the editor kept widening until the cinematic wide read best. Reframing is a creative choice, not a mechanical crop.
- **Upscale**: select the clip and press the button. No prompt, reference or frame needed.

## 4. Assets

- **A character sheet** carries the look of any person you insert.
- **Transitions** use frames from your own edit: the last frame of the outgoing shot and the first frame of the incoming one.
- No image-model workflow is taught here; references are simply attached in the panel.

## 5. Settings

- **No model choice or manual parameters.** Choosing the mode replaces parameter tuning.
- **Reframe** targets several aspect ratios per run.
- **Upscale** has no parameters.

## 6. Prompting

1. **Timeline register**: short imperative sentences aimed at one change. Specificity lives in references and masks.
2. **Long-form register** for world swaps: the full Seedance-style structure with a source block, spec line, continuous-shot body, relight paragraph, identity lock and SFX.

## 7. Camera

- **Angle vocabulary**: from the side, from lower, a multishot with N angles.
- **Reframe vocabulary**: aspect ratios as nouns.
- **Treat the filmed camera as sacred by default.** Generated coverage (angles, transitions) is additive, and you can always cut back to the real take.

## 8. Iteration

- **A fast, non-destructive loop**: generate, drop the result on the timeline, judge it in context, and revert if needed.
- **Compare and choose**: request several candidates in one run and pick by eye.
- **Fix at the right layer**:
  - wrong object → remove it;
  - wrong likeness → attach a character sheet rather than writing more prose;
  - wrong area changed → paint a better mask;
  - abrupt cut → generate a bridge;
  - low quality → upscale rather than regenerate.

## 9. Numbers and rules

- 8 edits, all on the timeline; 4 modes, matched to the job.
- A few words are enough when a reference or mask carries the detail.
- 2 frames define a transition; 2 extra angles come from one take; 3 aspect ratios come from one reframe run.
- Always name view and time of day in a background swap.
- A masked wardrobe change holds for the whole clip.
- Upscale needs no input.

## Key takeaways

1. Editing existing footage can happen entirely inside your editor's timeline.
2. The quality bar: nobody can tell which part of the frame is real.
3. Choosing the mode is the craft: whole-clip prompt, mask, two-frame bridge, or one-click buttons.
4. Erase mistakes instead of reshooting.
5. Insert people with a character sheet and a short prompt.
6. Mask wardrobe changes rather than describing them.
7. Background swaps need a view and a time of day.
8. Generate transitions instead of hiding cuts.
9. One take can become multi-angle coverage, and you can always revert.
10. Finish with reframe (compare formats) and upscale.


=== FILE: higgsfield-vfx-edit/references/seedance-25/SEEDANCE-25-OS.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/SEEDANCE-25-OS.md)

=== FILE: higgsfield-vfx-edit/references/seedance-25/capabilities.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/capabilities.md)

=== FILE: higgsfield-vfx-edit/references/seedance-25/editing.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/editing.md)

=== FILE: higgsfield-vfx-edit/references/seedance-25/long-video.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/long-video.md)

=== FILE: higgsfield-vfx-edit/references/seedance-25/prompt-recipes.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/prompt-recipes.md)

=== FILE: higgsfield-vfx-edit/references/seedance-25/prompting.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/prompting.md)

=== FILE: higgsfield-vfx-edit/references/seedance-25/references.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/references.md)

=== FILE: higgsfield-vfx-edit/references/seedance-25/safety.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/safety.md)

=== FILE: higgsfield-vfx-edit/references/seedance-25/troubleshooting.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/troubleshooting.md)

=== FILE: higgsfield-vfx-edit/references/seedance-25/white-model-storyboard.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/white-model-storyboard.md)

=== FILE: higgsfield-audio/SKILL.md ===
---
name: higgsfield-audio
description: >
  Higgsfield audio specialist: text to speech (Seed Audio 1.0 default, Seed
  Audio 1.5, Eleven v4 multi-voice dialogue / v4 Turbo, Qwen Audio 3.0, TTS V2
  engines incl. MiniMax and Seed Speech), voice cloning, voice change on a
  video, video translation and dubbing (/dubbing, Seed Audio 1.5
  video_translation, ElevenLabs audio_dubbing), stems, sound design (/sfx,
  Epidemic Sound library), music (ElevenLabs Music v2 / v2.5), talking
  characters and lip-sync (Intone, Sync Lipsync, Seedance 2.5 audio
  references). Triggers: קריינות, קול, הקראה, דיבוב, תרגום, החלפת קול, שיבוט
  קול, אפקטים, סאונד, מוזיקה, שיר, דמות מדברת, ליפסינק, דיאלוג.
---

# Higgsfield Audio: מעצבת הסאונד

**לפני הכל:** `references/CORE-RULES.md`. מחיר בודקים עם `estimate_audio_cost`: הוא מחזיר `quote_ref`, ומייצרים עם `params:{"ref":"<quote_ref>"}`. אם שולחים קובץ לא תקין, הג'נרציה לא נשלחת אוטומטית מחדש.

## 1. דיבור (TTS)
פירוט מלא: `references/higgsfield-2026-12/workflows/audio-studio.md`.

| צורך | מודל |
|---|---|
| ברירת מחדל (אם לא ביקשו מנוע) | `seed_audio` (Seed Audio 1.0) |
| דיאלוג עד 10 קולות, 10,000 תווים | `elevenlabs_v4` (`dialogue[]`) |
| קול אחד, מהיר | `elevenlabs_v4_turbo` |
| קול עם הוראות רגש, דיאלקט וקצב (עד 128 תווים) | `qwen_audio_tts` |
| ElevenLabs, MiniMax, Seed Speech, Vibe Voice, Cozy Voice | `text2speech_v2` + `variant` |
| Seed Audio 1.5: סגנון קול, ריבוי קולות, ‏30 שפות | `seed_audio_1_5` |

- **קולות:** `list_voices`.
- **שיבוט קול:** `create_voice` (widget), או `create_voice_from_confirmed_audio` (אודיו של 10 שניות עד 3 דקות). השיבוט נגבה בקרדיטים. משתמשים בקול רק כשהסטטוס הוא `completed`.
- **מילים לשנייה:** בערך 3 מילים לשנייה. כשהתזמון קריטי (למשל Faceless: ‏20–23 מילים לבלוק של 10 שניות), כותבים לאורך המדויק.

## 2. וידאו קיים
| צורך | כלי | קובץ |
|---|---|---|
| להחליף את הקול בסרטון | `voice_change` (אין תצוגת מחיר מראש) | — |
| לתרגם או לדבב סרטון גמור | `/dubbing` (Seed Audio 1.5) | `references/higgsfield-2026-12/workflows/dubbing.md` |
| תרגום ישיר | `seed_audio_1_5 mode:video_translation`, עם `glossaries` או SRT | — |
| דיבוב אודיו בלבד | `audio_dubbing` | — |
| הפרדת ערוצים | `separate_stems`: שני ערוצים או ארבעה | — |
| עיצוב סאונד לווידאו (פולי, וושים, אימפקטים) | `/sfx`: ספריית Epidemic Sound (`search_sound_effects`) או ג'נרציה ב-`mirelo_text_to_audio`, מיקס ומאסטרינג לפלטפורמה | `references/higgsfield-2026-12/workflows/sfx.md` |

## 3. מוזיקה
- `elevenlabs_music_v2_5`, או `v2` הזול יותר. אורך 3–600 שניות. מילים מותאמות עד 120 שניות. `force_instrumental` לגרסה בלי שירה.
- הצעות מחיר מ-13.12.2026, ל-30 שניות: v2.5 = ‏4.36 קרדיטים, v2 = ‏1.92.
- `sonilo_music` ו-`inworld_text_to_speech` מיועדים לצנרת משחקים בלבד.
- ברכה מושרת לאדם: Musical Cards (`references/higgsfield-2026-12/workflows/musical-cards.md`).

## 4. דמות מדברת וליפסינק
`modules/14-talk-dialogue.md`:

| צורך | כלי |
|---|---|
| 1–2 דמויות מהקלטה | Intone |
| ליפסינק לטייק קיים | Sync Lipsync |
| דיאלוג בתוך סצנה | Seedance 2.5 עם `audio_references` |

**כללי דיאלוג:**
- השורה מילה במילה במירכאות, עם הנחיית קול.
- "lips move only for the scripted line".
- מי מדבר מתי, לפי חותמות זמן.

הפנים של הדמות (Soul ID או קרקטר שיט) מגיעים מסקיל `higgsfield-characters`.


=== FILE: higgsfield-audio/modules/06-generation-run-protocol.md === (זהה ל-higgsfield-film/modules/06-generation-run-protocol.md)

=== FILE: higgsfield-audio/modules/07-diagnose-and-repair.md === (זהה ל-higgsfield-film/modules/07-diagnose-and-repair.md)

=== FILE: higgsfield-audio/modules/14-talk-dialogue.md ===
# מודול 14 — דמות מדברת ודיאלוג

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 15. מודול TALK — דמות מדברת ודיאלוג (חדש)

| מצב | כלי | הגדרות |
|---|---|---|
| 1–2 דמויות מדברות מהקלטות קול | **Intone** (`intone`) | `character_images` (1–2, הדמות הראשונה משמאל), `location_image` אופציונלי, `audio_references` 1–6 קבצים (2–30s סה"כ). פרומפט שמבקש אקשן/מצלמה = עד 5 שוטים. 21:9–9:16, עד 1080p |
| ליפסינק לטייק קיים | **Intone** עם `video` + אודיו אחד · או **Sync Lipsync 3** (`sync_so`: `segments`, `active_speaker_detection`) | |
| דיאלוג בתוך סצנה קולנועית | Seedance 2.5 עם `audio_references` (קול לכל דמות) + השורה מילה-במילה ב-ACTION וב-AUDIO | "lips move only for the scripted line"; לכל דמות בעלים קולי אחד, "never swap voices" |
| קול | `create_voice` (שיבוט) / `list_voices` | |


=== FILE: higgsfield-audio/modules/17-model-prompt-cards.md === (זהה ל-higgsfield-prompt-engineer/modules/17-model-prompt-cards.md)

=== FILE: higgsfield-audio/references/higgsfield-2026-12/MODEL-GUIDE.md === (זהה ל-higgsfield-master/references/higgsfield-2026-12/MODEL-GUIDE.md)

=== FILE: higgsfield-audio/references/higgsfield-2026-12/models.md === (זהה ל-higgsfield-prompt-engineer/references/higgsfield-2026-12/models.md)

=== FILE: higgsfield-audio/references/higgsfield-2026-12/workflows/audio-studio.md ===
# Audio (Text to Speech, Voice Change, Translate, Music, SFX) — digest

**Entry tools.** `generate_audio` (one request) / `generate_audio_batch` (2–12 independent lines); price with `estimate_audio_cost` (free; returns `quote_ref`, then generate with `params:{"ref":"<quote_ref>"}`). Voices: `list_voices` (preset + user's own; `voice_id` + `voice_type` `preset|element`, `preview_url`). Clone: `create_voice` (widget, record/upload tab; creates the voice end-to-end) or `create_voice_from_confirmed_audio` (confirmed audio 10 s–3 min; charges the voice-clone credit cost; clone is async — use only when `status: completed` and `is_audio_eligible: true`). `voice_change` and `separate_stems` below.

**Defaults (tool description).** DEFAULT speech model is **`seed_audio`** (Seed Audio 1.0) unless the user names another engine. Named engines via `model:"text2speech_v2"` + `variant`. SFX: `mirelo_text_to_audio`. `sonilo_music` and `inworld_text_to_speech` are **game pipeline only** — never for standalone audio. `get_cost` is not accepted by `generate_audio`. `use_unlim` omitted → may return `unlim_choice` (no job). Billing rejection ends with a `Recovery:` line → call `show_plans_and_credits`. Transport timeout → don't auto-resubmit.

## Models (from `models_explore list type:audio`, 2026-12-13)
| Menu name | Model id | Key params / limits |
|---|---|---|
| Seed Audio 1.5 | `seed_audio_1_5` | `mode`: `generate` (default) / **`video_translation`** / `stem_separation`; `voice_type`+`voice_id`, `voice_style` (≤500 chars) or `voices[]`; `target_language` (zh, en, ja, ko, de, fr, pt-BR, th, id, vi, ms, fil, it, ru, nl, pl, tr, sv, es-ES, es-MX, ar, pt-PT, fi, da, no, cs, hu, el, ro, hi); `glossaries[]` {source,target}; `custom_subtitle` (target-language SRT URL, segments ≤15 s, not with glossaries); `include` (subtitle files); `dialogue_enhancement` off/low/medium/high; format wav/mp3/pcm/ogg_opus; speech/loudness rate −50..100, pitch −12..12; `batch_size` 1–4 (non-generation modes require 1). Media: `audio_references` ≤6 (selected voices count), `video_references` ≤1. Used by `/dubbing` (see `dubbing.md`). |
| Seed Audio 1.0 | `seed_audio` | TTS with optional voice; format; sample_rate 8k–48k (default 24000); speech_rate, loudness_rate, pitch_rate; media `audio_references` ≤3 (@Audio 1–3; with a voice ≤2 clips at @Audio 2/3) or `image_references` ≤1 (exclusive). `supports_unlim`. |
| Eleven v4 | `elevenlabs_v4` | `dialogue[]` {text, voice_type, voice_id}, up to **10 voices**, **10,000 characters** total; `stability`, `similarity_boost` 0–1; `batch_size` 1–4. |
| Eleven v4 Turbo | `elevenlabs_v4_turbo` | Same, **one voice** only. |
| Qwen Audio 3.0 | `qwen_audio_tts` ("Qwen Audio 3.0 TTS Flash") | required `voice_type`+`voice_id` (preset or cloned element); `instruction` ≤128 chars (emotion/dialect/speed/style); `language` (zh,en,fr,de,ja,ko,ru,pt,th,id,vi,it,ms); format default mp3; volume 0–100; speech_rate/pitch_rate 0.5–2; seed; batch 1–4. |
| MiniMax Speech 2.8 HD | NOT FOUND as a standalone id — MiniMax TTS is reachable only as `text2speech_v2` `variant:"minimax"` (version not stated). |
| Seed Speech | `text2speech_v2` `variant:"seed_speech"` | `text2speech_v2` variants: `elevenlabs`, `minimax`, `seed_speech`, `vibe_voice`, `cozy_voice`; required `voice_type`+`voice_id`. `supports_unlim`. |
| ElevenLabs Music v2 / v2.5 | `elevenlabs_music_v2`, `elevenlabs_music_v2_5` | required `duration` 3–600 s; custom `lyrics` ≤120 s; `force_instrumental`; `batch_size` 1–4. (Musical Cards: lyrics > 30 lines fail.) |
| Translate / dubbing (ElevenLabs) | `audio_dubbing` | Dub ONE source audio (media role audio/image/video, max 1) into `target_language` (BCP-47, ≤35 chars); optional `source_language`, `transcript`+`translations` (ElevenLabs Enterprise), `keyterms`. Returns WAV. |
| Property Studio voice | `realtor_studio_voice` | Only inside `/property-studio`. |
| Game-only | `sonilo_music`, `mirelo_text_to_audio` (also general SFX per `generate_audio`), `inworld_text_to_speech` | |

## Free quotes (estimate_audio_cost, 2026-12-13)
- `elevenlabs_music_v2_5`, 30 s → **4.36 credits**; `elevenlabs_music_v2`, 30 s → **1.92 credits**.
- `elevenlabs_v4`, one ~50-char line → **0.46 credits** (לא אומת 13.12.2026).
- `seed_audio_1_5` generate, one short line → **0.24 credits**.

## Voice Change — `voice_change`
Replace the spoken voice in a video keeping timing and visuals; re-merges audio. `params`: `video_id` (confirmed upload or video job), `voice_id`, `voice_type` `preset` (default) | `element`. No prompt/count; output dims from source. Price: NOT FOUND (no preflight).

## Translate
- Video translation keeping speakers: `seed_audio_1_5` `mode:"video_translation"` + `target_language` (+ glossaries / custom SRT / dialogue enhancement). Full redub workflow: `/dubbing` (`dubbing.md`).
- Audio-only dub: `audio_dubbing`.
- `/translate` slash command: NOT FOUND (generic fallback).

## Stems — `separate_stems`
Sandbox file (≤60 min audio/video) → FLAC stems; `mode` `two` (vocals / no_vocals) or `four` (vocals, drums, bass, other); background status file read via `sandbox_exec`; cancel by creating `cancel_path`.

## Sound effects
`search_sound_effects` (Epidemic Sound catalog; `preview_sound_effect`, `download_sound_effect`) or generated `mirelo_text_to_audio`. Full SFX workflow: `sfx.md`. TikTok trending music: `tiktok_music_trending` (needs a connected TikTok `connector_id`; DIRECT_POST only; no keyword search).

## Musical cards
See `musical-cards.md`.

Source: Higgsfield MCP `models_explore list/search type:audio`, tool descriptions (`generate_audio`, `list_voices`, `create_voice*`, `voice_change`, `separate_stems`, `search_sound_effects`, `tiktok_music_trending`), `estimate_audio_cost`, 2026-12-13.


=== FILE: higgsfield-audio/references/higgsfield-2026-12/workflows/dubbing.md === (זהה ל-higgsfield-film/references/higgsfield-2026-12/workflows/dubbing.md)

=== FILE: higgsfield-audio/references/higgsfield-2026-12/workflows/musical-cards.md === (זהה ל-higgsfield-shorts-social/references/higgsfield-2026-12/workflows/musical-cards.md)

=== FILE: higgsfield-audio/references/higgsfield-2026-12/workflows/sfx.md === (זהה ל-higgsfield-film/references/higgsfield-2026-12/workflows/sfx.md)

=== FILE: higgsfield-audio/references/seedance-25/SEEDANCE-25-OS.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/SEEDANCE-25-OS.md)

=== FILE: higgsfield-audio/references/seedance-25/capabilities.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/capabilities.md)

=== FILE: higgsfield-audio/references/seedance-25/editing.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/editing.md)

=== FILE: higgsfield-audio/references/seedance-25/long-video.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/long-video.md)

=== FILE: higgsfield-audio/references/seedance-25/prompt-recipes.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/prompt-recipes.md)

=== FILE: higgsfield-audio/references/seedance-25/prompting.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/prompting.md)

=== FILE: higgsfield-audio/references/seedance-25/references.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/references.md)

=== FILE: higgsfield-audio/references/seedance-25/safety.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/safety.md)

=== FILE: higgsfield-audio/references/seedance-25/troubleshooting.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/troubleshooting.md)

=== FILE: higgsfield-audio/references/seedance-25/white-model-storyboard.md === (זהה ל-higgsfield-prompt-engineer/references/seedance-25/white-model-storyboard.md)
