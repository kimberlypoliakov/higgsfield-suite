# מפת הסקילים — מי מחזיק מה

> כל סקיל בחבילה עומד בפני עצמו, אבל הידע מחולק ביניהם.
> אם קובץ, סעיף או workflow לא נמצא בסקיל שבו את עובדת, הטבלה הזו אומרת איזה סקיל להפעיל.
> - **Claude Code:** מפעילים את הסקיל בשם המלא, או מעבירים לאייג'נט שלו (`agents/`).
> - **claude.ai:** כל הסקילים מותקנים יחד, ו-Claude טוען את הנכון לפי השם.

## הסקילים

| סקיל | תפקיד | אייג'נט |
|---|---|---|
| `higgsfield-master` | **המנצח.** מסווג את הבקשה, שואל "פרומפטים או הפקה", מתכנן, מנתב לסקילים, אוכף אישורים ואת חוק 5 הניסיונות, ומנהל את יומן הלמידה. | `higgsfield-director` |
| `higgsfield-prompt-engineer` | כתיבת פרומפטים לכל מודל: כרטיסי מודל, תבנית 16 הסקשנים, רפרנסים, בנק תנועות מצלמה, Seedance 2.5, בחירת מודל ופרמטרים. | `higgsfield-prompt-engineer` |
| `higgsfield-film` | סרט, סצנה, טריילר, ריאליזם קולנועי, דרמה קצרה, אנימציה, Cinema Studio, פריוויז, פוסט ו-QA. כל הצנרת מסקריפט ועד מסירה. | `higgsfield-film-director` |
| `higgsfield-characters` | דמויות, קרקטר שיטים, Soul ID, AI Influencer, לוקיישנים, מוצרים ואביזרים כנכסים נעולים. Monsters ו-3D מתמונה. | `higgsfield-asset-artist` |
| `higgsfield-image` | כל עבודת תמונה: יצירה, עריכה, Inpaint, Relight, Upscale, Soul Moodboard, Mangaka, גלריות סגנון. | `higgsfield-image-artist` |
| `higgsfield-marketing` | UGC, פרסומות, Ads Studio, Marketing Studio, Click to Ad, Ad Multiplier, צילומי מוצר, אמזון, Property Studio, Virality. | `higgsfield-marketer` |
| `higgsfield-brand-graphics` | מיתוג, לוגו, ברנדבוק, פוסטרים, באנרים, גרפיקה לרשתות, אריזה, תמונות ממוזערות. | `higgsfield-brand-designer` |
| `higgsfield-shorts-social` | Shorts Studio, Content Factory, Faceless Studio, ערוצים, מסבירים, Musical Cards. | `higgsfield-shorts-producer` |
| `higgsfield-vfx-edit` | עריכת וידאו קיים: Edit Video, Editing Room, Katana, Genjutsu, Isekai, Enhance, Upscale, מונטאז', VFX על פוטג' אמיתי. | `higgsfield-vfx-editor` |
| `higgsfield-audio` | Text to Speech, Voice Change, Translate, דיבוב, SFX, מוזיקה, דמות מדברת וליפסינק. | `higgsfield-sound-designer` |
| `higgsfield-agentic` | Supercomputer ("Agentic" בתפריט), GPU, Higgsfield Canvas, Agentic Apps, App Builder, משחקים, Playables ואתרים. פלאגינים: After Effects, Premiere, Blender, DaVinci, Photoshop (Figma, Minecraft, Telegram: באתר בלבד, לא נמצא ב-MCP). לקוחות MCP, ‏CLI ו-API. | `higgsfield-agentic-engineer` |
| `higgsfield-updater` | מחקר שבועי: מה חדש במודלים, בפיצ'רים, באקדמיה ובקהילה. קידום לקחים מהיומן, עדכון ובנייה מחדש של כל החבילה. | `higgsfield-researcher` |

## איפה נמצא כל סעיף (מספרי הסעיפים מהסקיל המקורי נשמרו)

| סעיף | נושא | סקיל · קובץ |
|---|---|---|
| 1 | קליטה, סקריפט, סיווג פרויקט | film · «modules/01-intake-and-script.md» |
| 2 (2.1–2.5) | נכסים: פנים, קרקטר שיט, תלבושות, לוקיישן, מוצר | characters · «modules/02-assets-characters-locations-products.md» |
| 3, 3.B | שוטליסט, שוטליסט HTML | film · «modules/03-shotlist.md» |
| 4 (4.1–4.7) | פרומפט וידאו: 16 סקשנים, עדשות, תאורה, פיזיקה, משחק | prompt-engineer, film, marketing · «modules/04-video-prompt-writing.md» |
| 5 (5.1–5.2) | בחירת מודל ופרמטרים | prompt-engineer, film · «modules/05-model-selection-and-parameters.md» |
| 6 | פרוטוקול הרצה | כל סקיל הפקה · «modules/06-generation-run-protocol.md» |
| 7 (7.1–7.5) | אבחון ותיקון, עריכה והארכה | כל סקיל הפקה · «modules/07-diagnose-and-repair.md» |
| 8, 13 | פוסט, QA ומסירה | film, vfx-edit · «modules/08-post-qa-delivery.md» |
| 9 | פרסומות | marketing · «modules/09-ads.md» |
| 10 | VFX על פוטג' | vfx-edit · «modules/10-vfx-real-footage.md» |
| 11 | אנימציה | film · «modules/11-animation.md» |
| 12 | ערוץ ו-Faceless | shorts-social · «modules/12-channel-faceless.md» |
| 14 | פריוויז 3D | film, agentic · «modules/13-previz-3d.md» |
| 15 | דמות מדברת ודיאלוג | audio · «modules/14-talk-dialogue.md» |
| 16 | Cinema Studio | film · «modules/15-cinema-studio.md» |
| 17 | הערות שטח | film · «modules/16-field-notes.md» |
| כרטיסי מודל | פרומפט לכל מודל | prompt-engineer (וכל סקיל שמייצר) · «modules/17-model-prompt-cards.md» |

## ספריית העומק — איפה כל דבר

| חומר | סקיל |
|---|---|
| קורסי קולנוע (Santiago, Blockbuster 4K, Cinematic Realism, Fight Scenes, Seedance 2.5 Filmmaking, Animated Short) ותמלולי השיעורים | film |
| קורסי פרסום (Cinematic Ad, 3-Step Ad, Brand Visuals, Car Commercial, AI Ad Agency) ותמלולים | marketing (Brand Visuals גם ב-brand-graphics) |
| קורסי ערוץ (Faceless Channel, Automate Faceless Niche) ותמלולים | shorts-social |
| קורסי VFX (AI VFX on Real Footage, Mix AI with Real Footage) ותמלולים | vfx-edit |
| `prompt-bank.md`: 46 תנועות מצלמה | prompt-engineer, film |
| `seedance-25/`: המדריך המלא | prompt-engineer, film (עריכה, הארכה ותקלות גם ב-vfx-edit) |
| `MODEL-GUIDE.md`, `models.md`: הקטלוג המלא | prompt-engineer וכל סקיל שבוחר מודל |
| הסקילים הרשמיים של Higgsfield (playbooks) | לפי התחום: brandkit ו-thumbnail ב-brand-graphics · product-photoshoot, marketplace ו-generate ב-marketing · faceless ו-explainer ב-shorts-social · soul-id ב-characters |
| `SYSTEM-MAP.md`: כל פריט בתפריטי האתר ונקודת הכניסה שלו | master, updater |
| חדשות, קהילה ואקדמיה («references/community/») | master |
