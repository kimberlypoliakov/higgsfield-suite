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
