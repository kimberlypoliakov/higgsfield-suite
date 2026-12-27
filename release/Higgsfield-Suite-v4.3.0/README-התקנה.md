# Higgsfield Suite: מדריך התקנה

## מה בחבילה
**12 סקילים:** מנצח אחד ו-11 מומחים, עם אייג'נט לכל אחד.

| סקיל | אייג'נט | מה הוא עושה |
|---|---|---|
| **higgsfield-master** | higgsfield-director | **המנצח.** מבין מה ביקשת, שואל "פרומפטים או הפקה", מתכנן, מעביר למומחה, ושומר שאף קרדיט לא יוצא בלי אישור שלך. |
| higgsfield-prompt-engineer | higgsfield-prompt-engineer | בוחר מודל וכותב פרומפט מדויק לאותו מודל, לפי כרטיסי מודל ממקורות רשמיים. |
| higgsfield-film | higgsfield-film-director | סרט, סצנה, ריאליזם קולנועי, דרמה קצרה, אנימציה, Cinema Studio. |
| higgsfield-characters | higgsfield-asset-artist | קרקטר שיטים, Soul ID, AI Influencer, לוקיישנים, מוצרים, מפלצות, 3D. |
| higgsfield-image | higgsfield-image-artist | יצירה ועריכה של תמונות, Inpaint, Relight, Upscale, סגנונות Soul. |
| higgsfield-marketing | higgsfield-marketer | UGC, פרסומות, Ads Studio, Marketing Studio, צילומי מוצר, אמזון, נדל"ן. |
| higgsfield-brand-graphics | higgsfield-brand-designer | מיתוג, לוגו, פוסטרים, גרפיקה לרשתות, thumbnails. |
| higgsfield-shorts-social | higgsfield-shorts-producer | Shorts Studio, Content Factory, Faceless, Musical Cards. |
| higgsfield-vfx-edit | higgsfield-vfx-editor | עריכת וידאו קיים: Katana, Genjutsu, Isekai, Editing Room, Enhance. |
| higgsfield-audio | higgsfield-sound-designer | קריינות, שיבוט קול, דיבוב ותרגום, SFX, מוזיקה, דמות מדברת. |
| higgsfield-agentic | higgsfield-agentic-engineer | GPU, אתרים ומשחקים, After Effects, Premiere, Blender, DaVinci. |
| higgsfield-updater | higgsfield-researcher | עדכון שבועי ולמידה מהעבודה שלך. |

**חשוב:** החבילה הזו **מחליפה** את הסקילים הישנים `higgsfield-video-director`, `seedance-25` ו-`seedance-shotlist-director`. כל מה שהיה בהם נמצא כאן, מעודכן. **מסירים אותם לפני ההתקנה**, אחרת יש שני סקילים שמתחרים על אותה בקשה.

---

## אפשרות 1: Claude Code (הכי חזק: סקילים, אייג'נטים, הפקה ישירה ועדכון אוטומטי)

**א. הסרת הישנים.** בתוך Claude Code:
```
/plugin
```
ב-Installed מסירים את higgsfield-video-director, seedance-25 ו-seedance-shotlist-director (אם הותקנו כפלאגין). אם הותקנו כתיקיות, מוחקים אותן מ-`~/.claude/skills/`.

**ב. התקנה.** הדרך המומלצת: מהריפו, כדי לקבל עדכונים אוטומטיים (`WEEKLY-UPDATE-SETUP.md`). בלי ריפו, מהתיקייה שבחבילה: פורסים את ה-ZIP ואז:
```
/plugin marketplace add "<הנתיב לתיקייה>/1-Claude-Code/higgsfield-suite"
```
```
/plugin install higgsfield-suite@higgsfield-suite
```
אחרי ההתקנה מפעילים מחדש את Claude Code. כל 12 הסקילים ו-12 האייג'נטים נטענים יחד.

**ג. חיבור Higgsfield (בשביל הפקה ישירה).** ב-higgsfield.ai ← MCP ← Claude Code, ומעתיקים את פקודת החיבור. אם לא מוצאים אותה, בטרמינל: `claude mcp add --transport http higgsfield https://mcp.higgsfield.ai/mcp`, ואז ב-Claude Code מקלידים `/mcp` ומתחברים לחשבון. בלי החיבור הסקילים עובדים במצב "פרומפטים מוכנים".

**ד. בדיקה.** כותבים: "תעשי לי פרסומת UGC לקרם פנים". המנצח אמור לשאול "פרומפטים או הפקה", להציע תבנית UGC ולהציג תוכנית עם מחיר. שום דבר לא רץ לפני שאת מאשרת.

---

## אפשרות 2: claude.ai (דפדפן ואפליקציה)
1. **הגדרות ← Capabilities:** מפעילים Code execution ו-Skills.
2. **מסירים** את הסקילים הישנים (higgsfield-video-director, seedance-25, seedance-shotlist-director).
3. **מעלים** את 12 קבצי ה-ZIP מתיקייה `2-claude.ai/`, אחד-אחד (Upload skill). **כולם**, כי המנצח מעביר עבודה לשאר.
4. **חיבור Higgsfield:** ב-Connectors מוסיפים את Higgsfield. אם הוא לא ברשימה: Add custom connector עם הכתובת `https://mcp.higgsfield.ai/mcp` (או לפי ההוראות ב-higgsfield.ai ← MCP ← Claude). בלי החיבור עובדים במצב פרומפטים.
5. **יומן למידה:** יוצרים Project בשם "Higgsfield", ומעלים אליו את `LEARNINGS-template.md` בשם `LEARNINGS.md`. בסוף משימה Claude ייתן בלוק "📒 לשמירה ביומן", ומוסיפים אותו לקובץ.

---

## אפשרות 3: ChatGPT (Custom GPT) או Gemini (Gem)
1. **יוצרים GPT או Gem חדש:**
   - ChatGPT: Explore GPTs ← Create ← Configure.
   - Gemini: Gems ← New Gem.
2. **Instructions:** מדביקים את כל התוכן של `3-ChatGPT-Gemini/00-INSTRUCTIONS-להדבקה.txt` (פחות מ-8,000 תווים).
3. **Knowledge:** מעלים את 8 הקבצים `01-…` עד `08-…`. אפשר להוסיף גם `LEARNINGS.md`.
4. **ב-ChatGPT:** מפעילים Code Interpreter. ה-GPT הזה תמיד עובד במצב "פרומפטים מוכנים": הוא כותב פרומפט והגדרות, ואת מריצה ב-higgsfield.ai ורואה שם את המחיר. הוא לא מריץ ג'נרציות בעצמו, גם אם יש לך חיבור Higgsfield ל-ChatGPT.

---

## אפשרות 4: Codex או Cursor
- **Codex:** מעתיקים את התיקיות מ-`4-Codex-Cursor/skills/` אל `~/.codex/skills/`.
- **Cursor:** אם הגרסה שלך תומכת ב-Agent Skills, מעתיקים אל `.cursor/skills/` בפרויקט. אם לא, מצרפים את `higgsfield-master/SKILL.md` כ-Rule.
- **אייג'נטים:** הקבצים ב-`4-Codex-Cursor/agents/` הם תיאורי תפקיד. מדביקים אותם כ-custom agents או modes, אם הכלי תומך.
- **חיבור Higgsfield:** ב-higgsfield.ai ← MCP ← CLI.

---

## איך עובדים עם זה
- **פשוט מבקשים במילים שלך:** "סרט קצר על…", "קרקטר שיט לדמות…", "10 תמונות מוצר לאמזון", "לוגו לעסק", "תערכי את הסרטון הזה", "מה חדש בהיגספילד?".
- **שום ג'נרציה לא יוצאת בלי אישור שלך,** ולפני כל ריצה מוצג מחיר.
- **אחרי 5 ניסיונות שלא הצליחו** באותו שוט, Claude עוצר ומציע כיוון אחר.
- **הכל מתעדכן כל שבוע:** ההגדרה החד-פעמית נמצאת ב-`WEEKLY-UPDATE-SETUP.md`.

## אם משהו לא עובד

| בעיה | פתרון |
|---|---|
| הסקיל לא נטען | בודקים ששם התיקייה זהה ל-`name` ב-SKILL.md, ושהסקילים הישנים הוסרו. |
| "אין חיבור להיגספילד" | מחברים את ה-MCP. עד אז עובדים במצב פרומפטים. |
| מחיר שונה ממה שכתוב בסקיל | המחיר החי הוא הנכון. הסקיל תמיד מריץ הצעת מחיר לפני ריצה, והעדכון השבועי מתקן את הטקסט. |
