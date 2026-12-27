# עדכון שבועי אוטומטי ולמידה מהעבודה: הגדרה חד-פעמית

## איך זה עובד
```
כל שבוע (בענן, בלי שתצטרכי לעשות כלום):
  סשן Claude Code מתוזמן ← פותח את ריפו החבילה ← מפעיל את higgsfield-updater
  ← בודק בהיגספילד: מודלים, מחירים, workflows, סטודיואים, גלריות
  ← קורא באתר: Blogs, Academy, Community, Creators, Generate
  ← מכניס לסקילים לקחים מאושרים מהיומן שלך
  ← מנקה מידע ישן, בונה ובודק את כל הסקילים, ו-push לריפו
  ← דוח קצר בעברית: מה חדש, מה השתנה, מה נלמד, מה מומלץ לנסות
אצלך ב-Claude Code:
  הפלאגין מתעדכן מהריפו, והלקחים שלך עולים לריפו.
```
העדכון **לא מייצר שום דבר ולא מוציא קרדיטים**. הוא רק קורא.

## שלב 1: ריפו ב-GitHub (דקה אחת, פעם אחת)
1. ב-GitHub: **New repository**. שם: `higgsfield-suite`. **Private**. בלי README.
2. כותבים ל-Claude בסשן הזה: "יצרתי את הריפו". Claude מעלה אליו את החבילה ומגדיר את המשימה השבועית.

## שלב 2: המשימה השבועית (Claude מגדיר אותה בשבילך)
- רצה פעם בשבוע בענן, בסביבה שיש בה גישה ל-higgsfield.ai ול-Higgsfield connector.
- אפשר לשנות יום ושעה, להשהות או להריץ עכשיו: בכתיבה ל-Claude ("תריצי עדכון עכשיו", "תעבירי ליום ראשון").

## שלב 3: במחשב שלך (Claude Code)
הריפו פרטי, ולכן המחשב צריך הרשאת GitHub. הכי פשוט: בטרמינל `gh auth login` (מתקינים קודם את GitHub CLI), ופועלים לפי ההוראות. בלי זה שתי הפקודות למטה ייכשלו בשגיאת הרשאה.

אחרי שהריפו קיים, מריצים פעם אחת:
```
/plugin marketplace add <שם-המשתמש-שלך>/higgsfield-suite
/plugin install higgsfield-suite@higgsfield-suite
```
- **עדכון אוטומטי:** ב-`/plugin` ← Marketplaces ← higgsfield-suite ← Enable auto-update. אם לא מופעל: `/plugin marketplace update higgsfield-suite`.
- **היומן שלך** (כדי שהלקחים מהעבודה יגיעו לעדכון השבועי). בטרמינל, פעם אחת:
```
git clone https://github.com/<שם-המשתמש-שלך>/higgsfield-suite ~/.claude/higgsfield
```
  מעכשיו כל לקח נכתב ל-`~/.claude/higgsfield/learnings/LEARNINGS.md`. אחרי שאת מאשרת, הוא עולה לריפו.

## ב-claude.ai, ChatGPT או Gemini
אין שם עדכון אוטומטי של קבצים.
- הדוח השבועי אומר אילו סקילים השתנו. ב-claude.ai מוחקים את הגרסה הישנה של הסקיל ומעלים את ה-ZIP החדש מ-`release/Higgsfield-Suite-v<גרסה>/2-claude.ai/` בריפו. ב-ChatGPT או Gemini מחליפים את קבצי הידע ואת ההוראות מ-`release/Higgsfield-Suite-v<גרסה>/3-ChatGPT-Gemini/`.
- את בלוקי "📒 לשמירה ביומן" שמקבלים שם מדביקים בסשן Claude Code ("תוסיפי ליומן"), או ישירות ל-`learnings/LEARNINGS.md` בריפו.
