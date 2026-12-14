# המשך העבודה על Higgsfield Suite: הוראות לסשן Claude Code החדש

> להעתיק את כל הטקסט מכאן ועד הסוף ולהדביק בסשן Claude Code חדש (בענן, ב-claude.ai/code), יחד עם הקובץ `higgsfield-suite-repo.zip` כקובץ מצורף.

---

את ממשיכה עבודה שהתחילה בסשן אחר. המשתמשת מדברת עברית ופונים אליה בגוף נקבה.

## מה זה
`higgsfield-suite-repo.zip` הוא ריפו git מוכן (כולל היסטוריה) של חבילת סקילים ל-Higgsfield. יש בה סקיל מנצח, 11 סקילים מומחים ו-12 אייג'נטים, ועדכון שבועי אוטומטי.
- המקור נמצא ב-`src/`.
- `python3 src/build.py` בונה את `dist/higgsfield-suite/` (פלאגין Claude Code), ו-`.claude-plugin/marketplace.json` בשורש הריפו מצביע עליו.
- `python3 src/package.py` בונה את `release/`.

## כללים קבועים (לא לשבור)
- **אסור להוציא קרדיטים של Higgsfield.** לא להשתמש באף כלי generate, execute, run, invoke או train. מותר רק כלים חינמיים לקריאה: `models_explore`, `get_preset_instructions`, `get_presets`, `estimate_*_cost`, `editing_room_get_prices`, `gpu_list_*`, `apps_search` / `apps_describe`.
- לא ממציאים מזהי מודלים, מחירים או כללים. מה שלא ידוע מסומן NOT FOUND.
- לא משתמשים ב-Seedance 2.0.
- לא פותחים Pull Request. עובדים ישירות על `main` בריפו הפרטי.

## המשימות, לפי הסדר
1. **פריסה ובדיקה.** פורסים את ה-ZIP לתיקייה, נכנסים אליה, ומריצים `python3 src/build.py && python3 src/package.py`. שתי הבדיקות חייבות להחזיר BUILD OK ו-PACKAGE OK.
2. **ריפו.** יוצרים ריפו **פרטי** בשם `higgsfield-suite` בחשבון ה-GitHub של המשתמשת.
   - אם אין לך הרשאה ליצור ריפו, מבקשים ממנה ליצור אותו ב-github.com/new (Private, בלי README).
   - מחברים את הריפו לסשן (add_repo עם גישת push), מגדירים אותו כ-remote בשם `origin`, ודוחפים: `git push -u origin main`.
3. **סביבה.** סביבת הענן שבה ירוץ העדכון השבועי צריכה:
   - גישת רשת ל-`higgsfield.ai`.
   - את ה-connector של Higgsfield.

   אם חסר משהו, מציעים את השינוי בכלי הסביבה. אסור להכניס מפתחות או סודות לקבצים.
4. **משימה שבועית.** יוצרים משימה מתוזמנת שבועית שפותחת **סשן חדש בכל הפעלה**, עם הריפו כמקור וה-connector של Higgsfield.
   - **זמן:** יום ראשון בערב לפי שעון ישראל, בדקה לא עגולה. למשל `CRON_TZ=Asia/Jerusalem 37 20 * * 0`.
   - **התראת push:** מופעלת.
   - **הפרומפט של המשימה,** מילה במילה:

   ```
   את מריצה את העדכון השבועי של Higgsfield Suite בריפו הזה.
   1. קראי את src/skills/higgsfield-updater/SKILL.md ובצעי את מחזור העדכון שלו במלואו, לפי src/library/references/SOURCES.md, עם הסקריפטים ב-src/skills/higgsfield-updater/scripts/webtools/.
   2. כללים: אסור להוציא קרדיטים. מותר רק כלים חינמיים לקריאה: models_explore, get_preset_instructions, get_presets, estimate_*_cost, apps_search/apps_describe. אסור generate/execute/run. לא ממציאים. אין Seedance 2.0. שינוי ב-src/shared/CORE-RULES.md לא נכנס בלי אישור המשתמשת: רק מציעים אותו בדוח.
   3. מכניסים לסקילים לקחים מ-learnings/LEARNINGS.md לפי כללי הקידום שבסקיל.
   4. מעלים גרסה ב-src/VERSION ומוסיפים רשומה ב-CHANGELOG. מריצים python3 src/build.py && python3 src/package.py. אם אחת הבדיקות נכשלה: לא עושים push, ומדווחים על הכשל.
   5. כותבים reports/<YYYY-MM-DD>.md בעברית בגוף נקבה, בתבנית הדוח שבסקיל. עושים commit ו-push ל-main.
   6. מסיימים בסיכום קצר בעברית: מה חדש, מה השתנה, מה נלמד, מה מומלץ לנסות, ומה צריך ממנה.
   ```
5. **הרצת ניסיון.** מפעילים את המשימה פעם אחת עכשיו ובודקים שהיא עברה עד הסוף: נוצר דוח, היה push, ולא נעשה שימוש באף כלי בתשלום.
6. **הוראות למשתמשת.** בסוף נותנים לה בעברית את הפקודות המדויקות למחשב שלה (Claude Code), עם שם המשתמש שלה ב-GitHub. ההוראות נמצאות ב-`src/docs/WEEKLY-UPDATE-SETUP.md`:
   - `gh auth login`
   - `/plugin marketplace add <user>/higgsfield-suite`
   - `/plugin install higgsfield-suite@higgsfield-suite`
   - הפעלת auto-update
   - `git clone https://github.com/<user>/higgsfield-suite ~/.claude/higgsfield`

   מזכירים לה להסיר קודם את הסקילים הישנים: higgsfield-video-director, ‏seedance-25 ו-seedance-shotlist-director.

## מה מדווחים בסוף
- כתובת הריפו.
- מזהה המשימה השבועית, היום והשעה.
- תוצאת הרצת הניסיון.
- מה נשאר פתוח.
