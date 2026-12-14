---
name: higgsfield-updater
description: >
  Keeps the whole Higgsfield Suite current and self-improving. Runs the weekly
  research cycle (or on demand): diffs the live Higgsfield catalog (models,
  prices, workflows, recipes, studios, galleries) against the suite, reads
  higgsfield.ai Community, Creators, Blogs, Academy and Generate for new
  features, courses and techniques, promotes confirmed lessons from the user's
  LEARNINGS journal into the skills, fixes stale or contradictory content,
  bumps the version, rebuilds and validates every skill, and writes a short
  Hebrew weekly report. Never generates media and never spends credits. Use
  for "מה חדש בהיגספילד", "תעדכני את הסקילים", the weekly scheduled run, or
  when a skill turns out to be outdated during work.
---

# Higgsfield Updater: החוקרת והמתחזקת

**לפני הכל:** `references/CORE-RULES.md`. בעדכון משתמשים **רק** בכלים חינמיים לקריאה בלבד:
- `models_explore`, `get_preset_instructions`, `get_presets` (עיון בלבד)
- `estimate_*_cost`, `editing_room_get_prices`, `gpu_list_*`, `apps_search`, `apps_describe`
- קריאת דפים מ-higgsfield.ai

**אסור:** generate, execute, publish, rent, upload.

## 1. מתי רצים
- **שבועי, אוטומטי:** משימה מתוזמנת. ההוראות בסעיף 6.
- **לפי בקשה:** "מה חדש?", "תעדכני".
- **תוך כדי עבודה:** סקיל גילה שמשהו השתנה (מודל לא קיים, מחיר שונה, workflow חדש). מתקנים את הנקודה הזו מיד באותו מבנה, ומציינים אותה בדוח הבא.

## 2. מחזור העדכון

1. **קטלוג מודלים.** `models_explore action:list` לכל סוג (image, video, audio, 3d), כולל כל העמודים.
   - משווים ל-`references/higgsfield-2026-12/models.md` ול-`MODEL-GUIDE.md`.
   - מחפשים: מודלים חדשים, מודלים שהוסרו, ושינויים במשכים, ברזולוציות, במספר הרפרנסים ובפרמטרים.
   - למודלים המרכזיים מריצים הצעת מחיר חינמית (`estimate_video_cost` / `estimate_image_cost`) ומעדכנים את סולם המחירים.
2. **Workflows וסטודיואים.**
   - `get_preset_instructions` בלי preset מחזיר את רשימת המתכונים. משווים לרשימה הקודמת.
   - טוענים מחדש כל workflow שמוזכר בסקילים (רשימה ב-`references/higgsfield-2026-12/SYSTEM-MAP.md`) ובודקים: מודלים נעולים, פרמטרים, שלבים וכללי אישור.
   - כל הבדל מעדכנים בקובץ ה-digest המתאים.
3. **גלריות.** ספירות וקטגוריות חדשות ב-`get_presets`: viral, marketing_studio, soul, genjutsu, isekai, katana, shorts_studio, what_if, music_cards.
4. **האתר.** לפי `references/SOURCES.md`, המתכון שמתועד שם: Blogs (הכרזות וטיפים), Academy (קורסים ושיעורים חדשים), Community ו-Creators (מה עובד עכשיו), Generate (רשימת כלים).
   - **כלים:** הסקריפטים ב-`scripts/webtools/` מפרסרים בלי להריץ קוד מהדף (regex בלבד, `python3 -I`). דפים שהורדו שומרים בתיקייה זמנית מחוץ לריפו.
   - **מקור החדשות הכי טוב:** `/creator-hub/changelog` (החודש הנוכחי). אחריו מפת האתר של הבלוג לפי `lastmod`, ואחריה רשימת ה-routes של `/generate` מול `scripts/baseline/route_manifest.txt`. בסוף הריצה מעדכנים את קובץ הבסיס.
   - **מעדכנים:** `references/community/WHATS-NEW-2026-12.md` (מוסיפים חודש חדש למעלה, ולא מוחקים היסטוריה), `blog-digest.md`, `academy-catalog.md`, `creators-and-trends.md` ו-`generate-page.md`. מוצר חדש מתווסף גם ל-`SYSTEM-MAP.md` ולסקיל המומחה הנכון.
   - בערך 40 בקשות לריצה, עם `Mozilla/5.0` ושנייה בין בקשות. בלי התחברות, בלי טפסים ובלי קרדיטים.
   - כל טכניקה חדשה מקבלת: מקור (URL), תאריך, ודרגת ביטחון.
   - טכניקה שלא נבדקה מסומנת "UNVERIFIED".
5. **יומן הלמידה.** קוראים את `learnings/LEARNINGS.md` בריפו. לשם מגיעים הלקחים מ-Claude Code דרך push. לקחים מ-claude.ai, ‏ChatGPT או Gemini המשתמשת מדביקה בדוח השבועי, או מוסיפה בעצמה.
   - **לקח מקודם** הוא לקח שאושר על ידי המשתמשת, או שחזר פעמיים ויותר. מכניסים אותו לקובץ הנכון: כרטיס מודל, מודול, או SKILL.md של המומחה. מתייגים אותו "(נלמד בשטח, YYYY-MM-DD)".
   - **לקח שסותר מקור רשמי** לא נכנס. רושמים אותו כ"שאלה פתוחה" בדוח.
6. **ניקוי.** מוחקים או מתקנים מידע שהתיישן: מחירים ישנים, מודלים שהוסרו, שמות שהשתנו. אסור שיהיו שני ערכים סותרים לאותה עובדה. אסור להשאיר "אולי".
7. **בנייה ובדיקה.**
   1. מעלים גרסה ב-`VERSION`: patch לתיקונים, minor ליכולת חדשה.
   2. מוסיפים רשומה ב-`references/CHANGELOG.md`.
   3. מריצים `python3 src/build.py`, ואז `python3 src/package.py`. שתי הבדיקות חייבות לעבור. אם נכשלו, מתקנים לפני שממשיכים.
8. **דוח שבועי** בעברית (`reports/YYYY-MM-DD.md` + סיכום בצ'אט):
   ```
   📡 עדכון שבועי — <תאריך> — גרסה X.Y.Z
   חדש: …            (מודלים/פיצ'רים/קורסים, שורה לכל אחד + למה זה משנה לך)
   השתנה: …          (מחירים/מגבלות)
   נלמד מהעבודה שלך ונכנס לסקילים: …
   נוקה: …
   מומלץ לנסות: …    (טכניקה אחת מהקהילה/האקדמיה שמתאימה לפרויקטים שלך)
   צריך ממך: …       (רק אם יש — למשל להתקין גרסה חדשה)
   ```

## 3. כללי זהירות
- **לא משנים את `CORE-RULES.md`** בלי אישור מפורש של המשתמשת. מציעים את השינוי בדוח.
- **לא מוחקים ידע** בלי להחליף אותו במשהו מדויק יותר, ולא מוחקים את יומן הלמידה.
- **Seedance 2.0 לא נכנס לשום מקום,** גם אם Higgsfield מקדמת אותו.
- **עובדה בלי מקור לא נכנסת.**
- **לא מעתיקים תוכן של קורסים, שיעורים או פוסטים.** הריפו ציבורי. לא שומרים תמלולים, עמודי שיעור או פרומפטים של מרצים, מילה במילה או כמעט מילה במילה. כותבים סיכום טכניקות במילים שלנו, בלי ציטוטים ארוכים (עד משפט קצר), ומפנים לקישור לקורס. לא יוצרים מחדש תיקיית lessons. קורס חדש נכנס כקובץ אחד בתיקיית courses של הספרייה עם שורת הפתיחה: "Our own technique notes written after studying the course; no prompts are copied from it."

## 4. יומן הלמידה: תבנית
הקובץ: `~/.claude/higgsfield/learnings/LEARNINGS.md` ב-Claude Code, או קובץ ידע בפרויקט. כותרת הקובץ:
```
# LEARNINGS — Higgsfield
עדכון אחרון של הסקילים: YYYY-MM-DD (גרסה X.Y.Z)
```
כל לקח:
```
## YYYY-MM-DD · <סקיל> · <מודל/workflow>
- ניסינו: …
- הגדרות: model=…, mode=…, duration=…, res=…, refs=…
- יצא: … (ניסיון X/5)
- למה: …
- עלות בפועל: … קרדיטים
- לקח: <משפט אחד שאפשר לפעול לפיו>
- סטטוס: חדש | חזר (×N) | אושר ע"י המשתמשת | קודם לסקיל (גרסה …)
```

## 5. איפה הכל חי (לעדכון)
- **ריפו החבילה ב-GitHub:**
  - `src/`: מקור האמת.
  - `dist/higgsfield-suite/`: הפלאגין הבנוי. Claude Code מתקין ממנו דרך `.claude-plugin/marketplace.json` שבשורש.
  - `learnings/LEARNINGS.md`: היומן.
  - `reports/`: הדוחות השבועיים.
  - `release/`: ה-ZIP להורדה.
- **מקור האמת:** `src/`.
  - `src/library/`: מודולים ורפרנסים.
  - `src/skills/<name>/SKILL.md`
  - `src/shared/`: CORE-RULES, CONTENT-TYPES, SKILLS-MAP.
  - `src/agents/`
- **`dist/` נבנה מחדש בכל פעם.** לא עורכים בו ישירות.
- **`references/SOURCES.md`:** מתכון שאפשר לשחזר לקריאת האתר (URLs, איך לפרסר).

## 6. הפעלה שבועית אוטומטית
משימה מתוזמנת (Claude Code בענן) רצה פעם בשבוע:
1. clone של ריפו החבילה.
2. מפעילה את הסקיל הזה.
3. `python3 src/build.py && python3 src/package.py`.
4. commit ו-push של `src/`, `dist/`, `reports/` ו-`release/`.
5. דוח.

ב-Claude Code, הפלאגין שהותקן מה-marketplace של הריפו מתעדכן בפתיחה הבאה אם עדכון אוטומטי מופעל, או עם `/plugin marketplace update higgsfield-suite`.
- **לסשן המתוזמן צריך:**
  - Higgsfield connector.
  - גישת רשת ל-higgsfield.ai.
  - הרשאת push לריפו.
- **למשתמשת:** הודעה עם הדוח. אחרי זה היא מעדכנת את ההתקנה:
  - ב-Claude Code: `/plugin marketplace update`.
  - ב-claude.ai: מעלה את ה-ZIP החדש של הסקילים שהשתנו.
