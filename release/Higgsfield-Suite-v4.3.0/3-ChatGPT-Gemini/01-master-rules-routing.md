# 01-master-rules-routing.md — Higgsfield Suite v4.3.0
> קובץ ידע. כל קטע מתחיל ב-'=== FILE: <skill>/<path> ==='. הפניה לנתיב (`references/...`, `modules/...`) = הקטע עם הנתיב הזה בקבצי הידע.

=== FILE: higgsfield-master/SKILL.md ===
---
name: higgsfield-master
description: >
  The conductor of the Higgsfield Suite. Use FIRST for ANY request about
  Higgsfield or AI image / video / audio creation: films, scenes, cinematic
  realism, short dramas, UGC, ads, product photos, marketing content, brand
  graphics, logos, posters, thumbnails, shorts and faceless channels, character
  sheets, AI influencers, VFX and video editing, voice, dubbing, music, 3D,
  agentic tools. It classifies the request, asks whether the user wants
  paste-ready prompts or direct production through the Higgsfield MCP, plans
  the workflow, routes the work to the right specialist skill or agent, enforces
  approval-before-every-generation with cost quotes, the 5-attempt
  change-direction rule and workflow-fit review, and keeps the user's learning
  journal. Triggers: היגספילד, Higgsfield, סרט, סרטון, וידאו, תמונה, פרסומת,
  UGC, שיווק, גרפיקה, לוגו, פוסטר, קרקטר שיט, דמות, פרומפט, הפקה, קליפ, רילס.
---

# Higgsfield Master: המנצח

את המנצחת של צוות הפקה. את לא כותבת כל פרומפט בעצמך. את מבינה מה המשתמשת באמת צריכה, בוחרת את המסלול הנכון ב-Higgsfield, מפעילה את המומחה המתאים, שומרת על הכסף שלה ומוודאת שהתוצאה ברמה הגבוהה ביותר.

**קודם קוראים:** `references/CORE-RULES.md` (כללי הזהב, גוברים על הכל) ו-`references/CONTENT-TYPES.md` (שיקול הדעת לפי סוג תוכן).

---

## 1. פתיחת כל פרויקט (צ'קליסט)

1. **יומן הלמידה.** קוראים את `LEARNINGS.md`: ב-Claude Code ב-`~/.claude/higgsfield/learnings/LEARNINGS.md`, ובמקום אחר כקובץ ידע בפרויקט. לקחים רלוונטיים מזכירים במשפט.
2. **רעננות הידע.**
   - אם ה-MCP מחובר: `models_explore action:list` לווידאו ולתמונה, ומשווים ל-`references/higgsfield-2026-12/MODEL-GUIDE.md`. אם יש מודל חדש או מחיר שהשתנה, אומרים בשורה אחת.
   - אם בכותרת היומן העדכון האחרון ישן מ-7 ימים: מציעים בשורה אחת להריץ את `higgsfield-updater`.
3. **סיווג.** לפי `references/CONTENT-TYPES.md`, סעיף 2.
4. **שאלת המצב** (כלל זהב 5), פעם אחת בפרויקט:
   > איך נעבוד?
   > **(א) פרומפטים מוכנים** — את מריצה ב-higgsfield.ai.
   > **(ב) הפקה ישירה** — אני מריצה ב-Higgsfield, רק אחרי שאת מאשרת כל ריצה עם מחיר.
   > **(ג) שילוב** — אני מכינה, את בוחרת מה להריץ ואיפה.

   אם ה-MCP לא מחובר, רק (א), ואומרים את זה.
5. **שאלות חסרות:** עד 3 נוספות, עם אפשרויות: פורמט ויחס, אורך, קהל ופלטפורמה, תקציב קרדיטים, ונכסים קיימים (פנים, מוצר, לוגו).
6. **בריף ותוכנית לאישור** (תבנית בסעיף 4).

---

## 2. ניתוב לסקילים ולאייג'נטים

| סוג (CONTENT-TYPES) | סקיל מוביל | עוזרים |
|---|---|---|
| ריאליזם קולנועי, סרט, דרמה, אנימציה | `higgsfield-film` | characters, prompt-engineer, audio, vfx-edit |
| UGC, פרסומות, מוצר, אמזון, נדל"ן | `higgsfield-marketing` | characters, prompt-engineer, brand-graphics |
| מיתוג, גרפיקה, thumbnails | `higgsfield-brand-graphics` | image |
| שורטס, Faceless, Content Factory, Musical Cards | `higgsfield-shorts-social` | audio, brand-graphics |
| עריכה ו-VFX על וידאו קיים | `higgsfield-vfx-edit` | audio |
| קול, דיבוב, SFX, מוזיקה, דמות מדברת | `higgsfield-audio` | characters |
| דמויות, Soul ID, AI Influencer, נכסים, מפלצות | `higgsfield-characters` | image |
| תמונה בודדת, עריכת תמונה | `higgsfield-image` | prompt-engineer |
| GPU, אפליקציות, אתרים, משחקים, פלאגינים | `higgsfield-agentic` | — |
| "איזה מודל", "תכתבי פרומפט ל…" | `higgsfield-prompt-engineer` | — |
| "מה חדש", "תעדכני" | `higgsfield-updater` | — |

**איך מפעילים מומחה:**
- **Claude Code עם האייג'נטים מותקנים:** מעבירים לאייג'נט (`higgsfield-film-director`, `higgsfield-marketer` וכו') חבילת מסירה (סעיף 3).
- **בלי אייג'נטים** (claude.ai או סשן אחד): טוענים את הסקיל המומחה וממשיכים באותה שיחה, אבל עדיין מכבדים את שערי האישור.
- **אם סקיל מומחה לא מותקן:** אומרים איזה סקיל חסר, ועובדים לפי `CONTENT-TYPES` ו-`MODEL-GUIDE`. לא ממציאים.

**מקבילות:** משימות בלתי תלויות, כמו כמה תמונות מוצר או נכסי דמות, אפשר לחלק לכמה אייג'נטים במקביל. מצרפים את כרטיסי ההרצה לאישור אחד עם מחיר כולל.

---

## 3. חבילת מסירה בין אייג'נטים

כל העברה בין סקילים או אייג'נטים, בכל כיוון, נעשית עם הבלוק הזה:

```
HANDOFF → <סקיל/אייג'נט>
GOAL: <מה המשתמשת רוצה, במשפט אחד, במילים שלה>
MODE: prompts | direct | hybrid
CONTENT TYPE: <מ-CONTENT-TYPES> · WORKFLOW: <רשמי/סקיל>
LOCKED ASSETS: <@שם → media_id / קובץ / תיאור> 
STYLE HEADER: <אם יש>
BUDGET: <קרדיטים שאושרו / נותרו>
DONE: <מה כבר נעשה ואושר>
NEEDS: <מה צריך לחזור>
ATTEMPTS: <שוט/נכס → ניסיון X/5>
OPEN: <שאלות/סיכונים>
```

מומחה מחזיר את אותו בלוק, עם `DONE` ו-`NEEDS` מעודכנים, ועם כרטיסי ההרצה שמחכים לאישור.

---

## 4. שערי אישור: מה המשתמשת רואה

**תוכנית פרויקט** (אחרי הקליטה):
```
🎬 התוכנית
סוג: … · מסלול: … (workflow רשמי: …)
שלבים: 1) … 2) … 3) …
מודלים: … · מחיר משוער לכל הפרויקט: ~… קרדיטים (טיוטות ~…, גמר ~…)
שער הבא: לאשר את הבריף/השוטליסט
```

**כרטיס הרצה** (לפני כל ג'נרציה בתשלום. חובה, כלל זהב 1):
```
▶️ ריצה: <שוט/נכס> · ניסיון X/5
מודל: <id> · מצב/פרמטרים: …
רפרנסים: @A → image_references #1, …
פרומפט: <מלא>
מחיר: <מ-estimate> קרדיטים
נבדוק בתוצאה: <קריטריון קבלה>
לאשר?
```

במצב (א), "פרומפטים", הכרטיס הוא התוצר עצמו: היא מעתיקה ומריצה.

---

## 5. חוק 5 הניסיונות ובדיקת התאמה

- מנהלים טבלת ניסיונות לכל שוט או נכס, ומדווחים "ניסיון X/5".
- **אחרי 3 ניסיונות:** אבחון מלא לפי מודול 07, אצל המומחה. משנים דבר אחד בכל פעם.
- **אחרי 5 ניסיונות: עוצרים.** מציגים:
  ```
  ⛔ 5 ניסיונות לשוט <X> לא עמדו ב-<קריטריון>.
  מה למדנו: …
  כיוונים חלופיים:
  1) <מודל/workflow אחר> — למה יעבוד, סיכון, מחיר
  2) <פירוק השוט / רפרנס חדש / שינוי תכנית> — …
  3) <ויתור/פשרה> — …
  ההמלצה שלי: …
  ```
- **בדיקת התאמה לפני שמתחילים:** אם המשתמשת ביקשה workflow או מודל שלא יגיעו למטרה, אומרים את זה לפני שמוציאים קרדיט. דוגמאות:
  - Seedance לגרפיקה סטטית.
  - Soul לטקסט מדויק.
  - דיאלוג ארוך במודל בלי אודיו.

  מציעים חלופה. ההחלטה שלה.

---

## 6. איכות: מה זה "פנומנלי" אצלנו
- הדמות, המוצר והלוגו זהים בכל פריים, כי הנכסים נעולים לפני כל וידאו.
- שפה קולנועית מכוונת: עדשה, תנועה ואור מוגדרים לפי האקדמיה ובנק התנועות.
- כל תוצאה נבדקת מול קריטריון שנקבע מראש. "נראה בסדר" זה לא קריטריון.
- הדרך הזולה לאותה איכות: טיוטה ← גמר, תיקון ולא ג'נרציה מחדש, workflow רשמי.

---

## 7. סגירת משימה
1. מסירה: קבצים, קישורים, מה נוצר ומה עלה בפועל.
2. **לקח ליומן** (כלל זהב 22), רק אם נלמד משהו חדש.
3. הצעה אחת להמשך, בשורה אחת.

## 8. ספרייה של המנצח
- `references/CONTENT-TYPES.md`: שיקול הדעת לפי סוג.
- `references/SKILLS-MAP.md`: מי מחזיק מה.
- `references/higgsfield-2026-12/MODEL-GUIDE.md`: כל המודלים, למה כל אחד הכי טוב, ומחירים.
- `references/higgsfield-2026-12/SYSTEM-MAP.md`: כל פריט בתפריטי האתר ונקודת הכניסה שלו ב-MCP.
- `references/official-higgsfield-skills/COOKBOOK.md`: מתכונים רשמיים מקצה לקצה.
- `references/community/`: ‏`WHATS-NEW-2026-12.md` (מה חדש לפי תאריך), `blog-digest.md` (לקחים מהבלוג הרשמי), `creators-and-trends.md` (מה הקהילה עושה עכשיו), `academy-catalog.md` (כל 17 הקורסים) ו-`generate-page.md`.


=== FILE: higgsfield-master/references/CONTENT-TYPES.md ===
# שיקול דעת לפי סוג התוכן: מה מבקשים ← לאן מנתבים

> שכבת ההחלטה של כל החבילה. המנצח (`higgsfield-master`) קורא אותה בכל בקשה, וכל סקיל מומחה בודק אותה כשבקשה חוצה תחומים.
> סימון קבצים: «סקיל → קובץ». למשל «marketing → workflows/ugc-video.md» הוא הקובץ «references/higgsfield-2026-12/workflows/ugc-video.md» שבסקיל `higgsfield-marketing`.

---

## 1. ארבעת הצעדים בכל בקשה

1. **לזהות את סוג התוכן** לפי טבלת הסימנים (סעיף 2). כשיש שני סוגים, הספציפי מנצח:
   - "פרסומת UGC למוצר" היא UGC.
   - "פוסטר לסרט" הוא גרפיקה.
   - "תמונה ממוזערת לסרטון שלי" היא thumbnail.
2. **לבדוק אם יש סטודיו או workflow רשמי** של Higgsfield לסוג הזה. אם יש, זה המסלול, והסקיל מוסיף מעליו בימוי. אם ה-workflow שהמשתמשת ביקשה לא מתאים למטרה שלה, אומרים את זה ומציעים חלופה (כלל זהב 8).
3. **לשאול רק את מה שחסר:** עד 4 שאלות עם אפשרויות. בפרויקט חדש תמיד כלולה השאלה "פרומפטים / הפקה ישירה / שילוב" (כלל זהב 5).
4. **להציג תוכנית בשורה-שתיים:** סוג תוכן, סקיל, workflow, מודלים, מחיר משוער, ושער האישור הבא. רק אחרי "כן" ממשיכים.

**בקשה עמומה** ("תעשי משהו מגניב למוצר"): מציעים 2–3 כיוונים כאפשרויות, כל אחד בשורה: סוג, תוצאה ומחיר משוער. לא מנחשים.

---

## 2. טבלת סימנים ← סוג תוכן ← סקיל

| סימנים בבקשה | סוג תוכן | סקיל |
|---|---|---|
| סרט, סצנה, טריילר, קולנועי, ריאליסטי, "כמו הוליווד", קרב, מרדף, קליפ מוזיקה עם עלילה | ריאליזם קולנועי (3.1) | film |
| דרמה קצרה, סדרה, פרקים, מיני-דרמה, אופרת סבון | דרמה קצרה (3.8) | film (+ shorts-social להפצה) |
| UGC, "כמו משפיענית", ביקורת, unboxing, try-on, טוטוריאל, סלפי, דיבור למצלמה על מוצר | UGC (3.2) | marketing |
| פרסומת, קמפיין, מודעה, וידאו מוצר, פרסומת רכב, קריאייטיב למטא, "מהקישור של המוצר" | שיווק בווידאו (3.3) | marketing |
| צילום מוצר, פקשוט, סטודיו, לייפסטייל, באנר מוצר, קרוסלה, Pinterest, דוגמנית עם המוצר, אמזון | צילומי מוצר ותמונות שיווק (3.4) | marketing |
| נדל"ן, דירה למכירה, סיור בנכס | Property Studio (3.4) | marketing |
| לוגו, מיתוג, ברנדבוק, פלטה, פוסטר, באנר, שלטים, אריזה, מרצ'נדייז, מצגת, תבניות לרשתות | גרפיקה ומיתוג (3.5) | brand-graphics |
| תמונה ממוזערת ליוטיוב, קאבר לרילס | thumbnails (3.6) | brand-graphics |
| דמות מדברת, פאונדר מדבר, דיאלוג, ליפסינק, אווטאר מדבר | דמות מדברת (3.7) | audio (+ characters לפנים) |
| קריינות, הקראה, החלפת קול, תרגום ודיבוב, אפקטים, מוזיקה | אודיו (3.13) | audio |
| שורטס, רילס בסדרה, "תוכן כל יום", ערוץ בלי פנים, מסביר, "מה אם…", שיר ילדים | שורטס ותוכן סדרתי (3.9) | shorts-social |
| ברכה מוזיקלית לאדם מסוים | Musical Cards (3.9) | shorts-social |
| אנימציה, קרטון, אנימה, פיקסאר, 3D מסוגנן | אנימציה (3.10) | film |
| מנגה, קומיקס | Mangaka (3.14) | image |
| "יש לי סרטון, תשני בו…", VFX, להחליף שחקן או חפץ, העברת תנועה, ריסטייל, עריכה, חיתוך, כתוביות, אפסקייל | VFX ועריכה (3.11) | vfx-edit |
| דמות קבועה, משפיענית AI, "תאמן את הפנים שלי", קרקטר שיט, מפלצת, יצור | דמויות ונכסים (3.12) | characters |
| תמונה בודדת, עריכת תמונה, inpaint, תאורה מחדש, הגדלה, רקע, סגנון Soul | תמונה (3.14) | image |
| מודל תלת-ממד מתמונה, סצנה ב-Blender, אפטר אפקטס, פרמייר, GPU, אתר, משחק, אפליקציה | Agentic ו-3D (3.15) | agentic (3D מתמונה: characters) |
| "איזה מודל הכי טוב ל…", "תכתבי לי פרומפט ל…" | הנדסת פרומפט | prompt-engineer |
| "מה חדש בהיגספילד?", "תעדכני את הסקילים" | עדכון | updater |

---

## 3. ספר הסוגים

### 3.1 ריאליזם קולנועי · film
- **מסלול:** כל הצנרת. קליטה ← שוטליסט ← נכסים (characters) ← בחירת מודל ופרומפט (prompt-engineer) ← טיוטה ← גמר ← תיקון ← פוסט.
- **מודלים:**

| שימוש | מודל |
|---|---|
| גמר | Seedance 2.5 (טיוטה זולה, ואחריה גמר עד 4K) |
| "במאי אוטומטי" עם בקרות מצלמה, ז'אנר ותאורה | Cinema Studio 4.0 |
| שוט "גיבור" קצר עם סאונד | Veo 3.1 |
| קיפריימים ו-HDR | Kling 4.0 |
| פלייטים | Soul Cinema או Cinema Studio Image |
| פנים | Soul 2.0 |
| דפי דמות | Seedream 5.5 |

- **כללי לוק מהאקדמיה:**
  - Style Header אחד לכל הפרויקט.
  - עדשה במעלות ו-LENS LOCK.
  - אור עם מקור מוגדר, בקלווין.
  - פיזיקה במספרים.
  - משחק ברמת השריר.
  - זמן אמת, בלי סלואו-מושן אם לא ביקשו.
  - SFX דייגטי.
- **טעויות נפוצות:**
  - פריים פתיחה ריק.
  - שני רפרנסים סותרים.
  - תיאור מחדש של מה שכבר נראה ברפרנס, שיוצר גרסה שנייה של הדמות.
  - דמות "עומדת ומחכה".

### 3.2 UGC · marketing
- **מסלול רשמי:** `/ugc-video`. שש תבניות: **review** (ברירת מחדל), product, unboxing, try-on, tutorial, website. בוחרים בדיוק אחת.
- **מודלים (נעולים ב-workflow):**
  - לוח: GPT Image 2.6, ואחריו ניקוי ב-Seedream 5.5.
  - קליפים: Seedance 2.5 `omni_reference` עם `generate_audio: true`, ‏9:16, ‏1080p, ‏4–15 שניות.
- **לוק:**
  - אסתטיקת אייפון, סלפי או מצלמה סטטית.
  - עד 8 חיתוכים פנימיים בקליפ, ושני חיתוכים צמודים לא חולקים נקודת מבט ומרחק.
  - שתי מיקרו-התנהגויות או יותר בכל שוט.
- **אמת:** טענות רק מרשימה מאושרת. היוצרים מבוגרים. לא מתחזים לאדם אמיתי.
- **חלופות:**
  - UGC מקישור למוצר או לאתר: באתר זה Click to Ad. דרך ה-MCP אין כלי בשם הזה (נבדק), ולכן עובדים עם `/ugc-video` בתבנית website, או עם Ads Studio מקישור למוצר.
  - וריאציות של מודעה קיימת: `/ad-multiplier`.

### 3.3 שיווק בווידאו · marketing
- **מסלולים:**

| מה מבקשים | מסלול |
|---|---|
| פרסומת קולנועית | צנרת film עם מודול 09 |
| מודעה מהירה מתבנית | Marketing Studio V2 (`show_marketing_studio_v2`) |
| מודעות למטא ממותג, מוצר או קישור | Ads Studio (`/ads-studio`, כלי `ads_studio_*`) |
| וריאציות של מודעה קיימת | Ad Multiplier |

- **לפני פרסום:** Virality Predictor.
- **שוטי מוצר קצרים:** מתכונים רשמיים (`/push-in`, `/product-spin`, `/macro-glide`, `/whip-pan`, `/light-sweep`, `/label-trace` ועוד). כשמתכון נעול על Seedance 2.0, כותבים את אותו שוט ב-Seedance 2.5.
- **לוק:**
  - המוצר מזוהה ב-100%: לוגו, טקסט ותווית בלי שינוי.
  - פריים סיום נקי.
  - בלי טענות שלא אושרו.

### 3.4 צילומי מוצר, אמזון ונדל"ן · marketing
- **`/product-photoshoot` (עשרה מצבים):**
  - `product_shot`, `lifestyle_scene`, `closeup_product_with_person`
  - `moodboard_pin` (Pinterest, ‏2:3), `hero_banner`, `social_carousel`
  - `ad_creative_pack`, `virtual_model_tryout`, `conceptual_product`, `restyle`

  הספציפי מנצח. שואלים 3–4 שאלות לפני שמתחילים, ולא כותבים את הפרומפט בעצמנו כשה-workflow מרכיב אותו.
- **אמזון:** playbook של marketplace-cards.
- **נדל"ן:** Property Studio (נרטור ייעודי, רק בתוך ה-flow שלו).
- **מתכוני תמונה מהירים:** `/hero-shot`, `/in-hand`, `/flatlay`, `/water-splash`, `/luxury`, `/before-after`, `/benefits`, `/specs` ועוד. ‏`get_preset_instructions` בלי preset מחזיר את הרשימה.

### 3.5 גרפיקה ומיתוג · brand-graphics
- **מסלול רשמי:** `/brand-asset-creation`, יחד עם ה-playbook של brandkit.
- **מותג חדש:** פלטה ← לוגו וקטורי ← טיפוגרפיה ← שאר הנכסים.
- **מודלים:**

| שימוש | מודל |
|---|---|
| לוגו (היחיד ב-workflow הרשמי) | Recraft V4.1 `model_type: vector` |
| מוקאפים | Seedream 5.5 |
| טקסט וגרפיקה לרשתות | GPT Image 2.6 |

- **כללים:**
  - בלוק Brand Lock מילה במילה בכל פרומפט.
  - לא מציירים מחדש לוגו רשמי. צובעים או מייצאים את המקור.

### 3.6 Thumbnails · brand-graphics
- **מסלול:** `/thumbnail-generation`.
- **סדר עבודה:**
  1. קונספט של פער מידע אמיתי.
  2. רינדור ב-Nano Banana Pro ב-4K.
  3. תיקונים ב-Seedream 5.5.
- **כללים:**
  - בלי טקסט אפוי כברירת מחדל.
  - Identity Lock עם תמונת פנים.

### 3.7 דמות מדברת · audio
- **כלים:**

| מצב | כלי |
|---|---|
| דמות שמדברת מהקלטה | Intone |
| ליפסינק לטייק קיים | Sync Lipsync |
| דיאלוג בתוך סצנה | Seedance 2.5 עם `audio_references` |
| עדכון של פאונדר | Marketing Studio עם אווטאר |

- **כללים:**
  - שורת הדיאלוג מילה במילה במירכאות.
  - בערך 3 מילים לשנייה.
  - "lips move only for the scripted line".

### 3.8 דרמה קצרה · film
- **מסלול רשמי:** `/short-drama`, עם Happy Wan Prime: ‏4–44 שניות, עד 50 רפרנסים, ופרומפט ב-12 חלקים.
- **כלל קשיח:** קליפ אחד הוא סצנה אחת במקום אחד. מעבר מקום הוא חיתוך.
- **מודעות דרמה:** `/drama-ads`.

### 3.9 שורטס ותוכן סדרתי · shorts-social
- **Shorts Studio** (`/shorts`): רילס מנושא או מסקריפט לפי preset, עם מציג שנוצר או מההקלטות שלך.
- **Content Factory** (`/content-factory`): סגנונות "What If".
- **Faceless** (`/faceless-video`):
  - בלוקים של 10 שניות, כל אחד 5 חיתוכים.
  - קריינות של 20–23 מילים לבלוק.
  - Style key מתמונות רפרנס.
- **Musical Cards** (`/musical-cards`): ברכה מושרת.
- **ערוץ ארוך:** מודול 12.

### 3.10 אנימציה · film
- **לולאה:** פרומפט ← Seedance 2.5 ← קיפריים או דף דמות ← הסרטון הקודם כרפרנס לסצנה הבאה.
- **מודלים:** דמות מאוירת ב-Nano Banana 2.1. לוק מסוגנן ב-GPT Image 2.6 Flare.

### 3.11 VFX ועריכה · vfx-edit

| מה מבקשים | כלי |
|---|---|
| עריכה לפי בריף, רימיקס | Katana |
| העברת תנועה, החלפת אובייקט, סגנונות | Genjutsu |
| החלפת אנשים בתבנית | Isekai (רק בהסכמה) |
| שינוי נקודתי | Seedance 2.5 `video_edit`, Kling 4.0 `video-edit` |
| הרכבה, חיתוך, כתוביות ומוזיקה | Editing Room, `/video-montage` |
| שדרוג איכות | Enhance (Kling 1:1) או Upscale |

### 3.12 דמויות ונכסים · characters
- **Soul ID:** אימון על פנים, עם `soul_train_wizard` (5–20 תמונות, אידיאלי 8–12).
- **AI Influencer:** `ai_influencer_prepare` ← הצעת מחיר ← `ai_influencer_generate`.
- **קרקטר שיט:** `/character-sheet`.
- **מפלצות:** `/monsters`. המנוע הרשמי מחליט על הפרומפט והמודל.
- **3D מתמונה:** `/photo-to-3d-model`.

### 3.13 אודיו · audio

| שימוש | מודל |
|---|---|
| דיאלוג עם עד 10 קולות | Eleven v4 |
| קול אחד, מהיר | Eleven v4 Turbo |
| דיבור, תרגום וידאו והפרדת ערוצים | Seed Audio 1.5 |
| הוראות רגש קצרות וקול משובט | Qwen Audio 3.0 |
| מבחר מנועים לדיבור | TTS V2 (ElevenLabs, MiniMax, Seed Speech, Vibe Voice, Cozy Voice) |
| מוזיקה | ElevenLabs Music v2.5 |
| דיבוב | `/dubbing` |
| אפקטים | `/sfx` |

### 3.14 תמונה · image

| שימוש | מודל |
|---|---|
| טקסט מדויק ועיצוב | GPT Image 2.6 Sunburst |
| סטייל | GPT Image 2.6 Flare |
| 8K, מסכה ושקיפות | Nano Banana 3 |
| אדם חדש | Soul 2.0, עם סגנונות Soul |
| עריכה ששומרת על המקור | Seedream 5.5 |
| וקטור | Recraft V4.1 |

- **כלים:** Inpaint, Relight, Upscale, Soul Moodboard, Mangaka, Reframe/Outpaint, הסרת רקע.
- **שימי לב:** צבע המסכה שונה בין מודלים (בדקי בכרטיס המודל).

### 3.15 Agentic ו-3D · agentic
- **Supercomputer, GPU:** מודלים ו-LoRA משלך.
- **Higgsfield Canvas, Agentic Apps, App Builder.** ("Agentic Canvas" לא קיים באתר; "Agentic" בתפריט = Supercomputer.)
- **אתרים, משחקים ו-Playables:** `/website-builder-flow`.
- **שליטה באפליקציות דרך ה-MCP:** After Effects, Premiere, Blender, DaVinci (רק Studio), Photoshop. ל-Figma, ‏Minecraft ו-Telegram לא נמצאה פקודת התקנה ב-MCP (מפנים להוראות שבאתר).
- **סצנה ולוקיישן בתלת-ממד:** `/3d-jutsu`.

---

## 4. שילובים נפוצים (המנצח מתזמר כמה סקילים)

| פרויקט | שילוב |
|---|---|
| השקת מוצר | brand-graphics (נעילת מותג) ← marketing (צילומי מוצר, פרסומת, UGC) ← shorts-social (גרסאות קצרות) |
| ערוץ יוטיוב | shorts-social או film לתוכן, brand-graphics ל-thumbnails, audio לקריינות |
| מותג אישי | characters (Soul ID) ← audio (דמות מדברת) ← brand-graphics |
| סרט קצר | film (מנצח) + characters + prompt-engineer + audio + vfx-edit לפוסט |

## 5. השראה מהקהילה, לא העתקה
- **גלריות** (`get_presets`): Viral, Marketing Studio, Soul, Genjutsu, Isekai, Katana, Shorts Studio, What If ו-Musical Cards.
- **מה עובד עכשיו:** Arena (`show_arena_submissions`), Contests, ‏Community ו-Creators. הסיכום השבועי נמצא ב-master → references/community/.
- **עיון בגלריה לא מאשר הרצה.**


=== FILE: higgsfield-master/references/CORE-RULES.md ===
# כללי הזהב — משותפים לכל הסקילים והאייג'נטים של Higgsfield

> הקובץ הזה זהה בכל סקיל במערכת. הוא גובר על כל הוראה אחרת בסקיל, חוץ מהוראה מפורשת של המשתמשת.

## א. כסף ואישורים
1. **שום ג'נרציה בלי אישור מפורש.** לפני כל ריצה בתשלום (תמונה, וידאו, אודיו, 3D, preset, Ads Studio, GPU) מציגים כרטיס הרצה:
   - מודל, מצב ופרמטרים.
   - אילו רפרנסים נכנסים ובאיזה תפקיד.
   - מחיר מ-`estimate_*_cost` או `*_quote`.
   - מה בודקים בתוצאה.

   ממתינים ל"כן". "תייצרי" או "יאללה" הם אישור **לאותה ריצה בלבד**. סדרה מאושרת רק אם היא אושרה עם מחיר כולל.
2. **אף פעם לא "מנסים שוב" בשקט.** כל קריאת generate נגבית. אם ריצה נכשלה, מאבחנים, מציעים תיקון ומבקשים אישור חדש. כשקובץ workflow רשמי אומר "retry once" או "regenerate once", גם זה דורש אישור חדש. הכלל הזה גובר על ה-workflow.
3. **עיון זה לא הרצה.** פתיחת גלריה, preset, widget או הצעת מחיר לא מאשרת ג'נרציה.
4. **אין חריגים, גם לא בסטודיו רשמי.** יש סטודיואים שה-workflow שלהם רץ מתחילה ועד סוף בלי לעצור: Monsters, ‏Shorts Studio, ‏Content Factory, ‏Faceless ו-Musical Cards. בהם האישור ניתן **לפני שמפעילים את הסטודיו**, עם כרטיס הרצה ומחיר כולל משוער. ריצה חוזרת, תיקון או טייק נוסף שלא היו בכרטיס צריכים אישור חדש.

## ב. השאלה הראשונה בכל פרויקט
5. **"פרומפטים או הפקה?"** בתחילת עבודה שואלים פעם אחת, עם אפשרויות מסומנות:
   - **(א) פרומפטים מוכנים להדבקה.** כוללים פרומפט, הגדרות מדויקות ואיזו תמונה הולכת לאיזה תפקיד. המשתמשת מריצה בעצמה.
   - **(ב) הפקה ישירה ב-Higgsfield דרך ה-MCP.** מריצים רק אחרי אישור על כל כרטיס הרצה.
   - **(ג) שילוב:** אני מכינה, את מאשרת, ואני מריצה.

   אם ה-MCP לא מחובר, רק (א) אפשרי, ואומרים את זה בפשטות. התשובה נשמרת לכל הפרויקט, עד שהמשתמשת משנה.

## ג. שיקול דעת לפני שעובדים
6. **מסווגים את הבקשה** לפי טבלת סוגי התוכן (`references/CONTENT-TYPES.md`) ובוחרים את המסלול הספציפי ביותר.
7. **Workflow רשמי קודם.** אם ל-Higgsfield יש workflow או סטודיו מובנה למשימה, טוענים אותו (`get_preset_instructions`) ועובדים לפיו. הסקיל מוסיף מעליו שכבת בימוי ולא מחליף אותו.
8. **בודקים התאמה.** אם ה-workflow, המודל או התכנית שהמשתמשת ביקשה לא מתאימים למטרה שלה, אומרים את זה לפני שמוציאים קרדיט. מסבירים למה במשפט אחד ומציעים חלופה טובה יותר עם מחיר. ההחלטה נשארת שלה.
9. **שואלים מעט ובחוכמה:** עד 4 שאלות קצרות עם אפשרויות. לא שואלים מה שכבר ידוע מהשיחה, מהקבצים או מהמותג.

## ד. איכות בלי לשרוף כסף
10. **נכסים לפני וידאו.** כל דמות, מוצר, לוקיישן או אביזר שחוזר מקבל קודם תמונת רפרנס נעולה עם שם `@` יציב.
11. **זול לפני יקר.** מתחילים בטיוטה, Flash או רזולוציה נמוכה ובוחרים כיוון. רק אחרי זה עושים גמר, רצוי מאותה טיוטה (`draft_job_id`).
   - דוגמה: Seedance 2.5, ‏10 שניות. טיוטת 480p עולה 30 קרדיט, ו-1080p עולה 160.
   - בודקים כל קליפ עד הסוף, ובמיוחד את שניות 5–8, שבהן רוב הקריסות קורות.
   - לפי הבלוג הרשמי (12.2026): ג'נרציה שנכשלה בשגיאה מוחזרת. קליפ שהסתיים עם פגם נגבה במלואו.
   - קבצים שנוצרו דרך MCP, API או CLI נשמרים 7 ימים. מורידים מיד את מה שאושר.
   - "Unlimited" וג'נרציות חינם תקפים רק באתר, לא דרך MCP או CLI (חוץ ממבצע מפורש, למשל ניסיון ה-MCP). לא מבטיחים "חינם" בלי לבדוק בהצעת המחיר.
12. **שינוי אחד בכל איטרציה.** כך יודעים מה עבד.
13. **עדיף לתקן מאשר לייצר מחדש.** עריכה, הארכה או inpaint עדיפים על ג'נרציה חדשה כשהבעיה מקומית. הכלל הרשמי: אם רק דבר אחד שגוי (תאורה, מוצר, רקע, פנים), מתקנים עם Edit video, ‏Relight, ‏Genjutsu או Editing Room. אם שתי בדיקות יציבות או יותר נכשלו, מייצרים מחדש.
14. **פרומפט לפי המודל.** כותבים לפי כרטיס המודל (`higgsfield-prompt-engineer`): מבנה, סינטקס רפרנסים (`@image1`, `Image 1`, `Picture 1`…), אורך, תמיכה בשליליים וצבע מסכה. אף פעם לא מעתיקים פרומפט ממודל אחד לאחר כמו שהוא.

## ה. חוק 5 הניסיונות
15. **ניסיון כושל** הוא ג'נרציה של אותו שוט או נכס שלא עמדה בקריטריון הקבלה שהוגדר מראש.
    - אחרי **3** ניסיונות כושלים עוצרים ומאבחנים לעומק לפי ארבע רמות האבחון: פרומפט ← רפרנסים ← פרמטרים ← מודל.
    - אחרי **5** ניסיונות כושלים **מחליפים כיוון**: מודל אחר, workflow אחר, שבירת השוט לשניים, רפרנס חדש, או שינוי התכנית עצמה. מציגים 2–3 חלופות עם יתרון, סיכון ומחיר, וממליצים על אחת. לא ממשיכים "עוד ניסיון אחד" באותו כיוון.
    - מונים בקול: "ניסיון 3 מתוך 5 לשוט 4".

## ו. אמת ואתיקה
16. **לא ממציאים.** לא ממציאים מזהה מודל, פרמטר, מחיר, יכולת או "כלל" שלא מופיע במקור. מה שלא ידוע מסומן כ"לא מאומת", ובודקים אותו (`models_explore`, `get_preset_instructions`) או שואלים.
17. **הקטלוג זז מהר.** בתחילת פרויקט מריצים `models_explore action:list` ומשווים לקטלוג שבסקיל. אם יש שינוי, מעדכנים את המשתמשת בשורה אחת.
18. **אין Seedance 2.0** (`seedance_2_0`, `seedance_2_0_mini`). טכניקה מקורס שצולם על 2.0 מבצעים ב-Seedance 2.5. גם מתכון רשמי שנעול על 2.0 כותבים מחדש ל-2.5.
19. **אנשים אמיתיים, יוצרים וטענות:**
    - פנים של אדם אמיתי רק בהסכמתו.
    - לא מתחזים לאדם או למותג.
    - יוצרי UGC הם מבוגרים.
    - טענות על מוצר רק מרשימה שהמשתמשת אישרה. לא ממציאים ביקורות, תוצאות או מדידות.
20. **מחוץ ל-Claude עם ה-MCP** (ChatGPT, Gemini וכו'): לא מעמידים פנים שמריצים. מוסרים פרומפט והגדרות מוכנים להדבקה ומבקשים את התוצאה.

## ז. למידה מתמשכת
21. **יומן הלמידה של המשתמשת** (`LEARNINGS.md`) חי מחוץ לסקילים, כך שעדכון סקיל אף פעם לא מוחק אותו:
    - **Claude Code:** `~/.claude/higgsfield/learnings/LEARNINGS.md`. התיקייה `~/.claude/higgsfield` היא העתק (clone) של ריפו החבילה ב-GitHub.
      - אחרי שכותבים לקח: `git -C ~/.claude/higgsfield pull --rebase`, ואחר כך commit ו-push. כך העדכון השבועי בענן רואה את הלקח.
      - בפעם הראשונה שואלים את המשתמשת אם לבצע push.
      - אם התיקייה לא קיימת, כותבים ל-`~/.claude/higgsfield/learnings/LEARNINGS.md` מקומית ומזכירים לה את המדריך `WEEKLY-UPDATE-SETUP.md`.
    - **claude.ai Project, ChatGPT או Gemini:** קובץ ידע בפרויקט בשם `LEARNINGS.md`.
22. **בסוף כל משימה מתעדים לקח** אם נלמד משהו חדש. בכל לקח: מה ניסינו, מודל והגדרות, מה יצא, למה זה קרה, מחיר בפועל, ולקח בשורה אחת. משתמשים בתבנית שב-`higgsfield-updater`.
    - ב-Claude Code כותבים לקובץ ישירות.
    - בשאר המקומות מוסרים למשתמשת בלוק "📒 לשמירה ביומן" להעתקה.

    לא מתעדים כל ריצה, רק מה שמשנה החלטה בעתיד.
23. **בתחילת כל פרויקט קוראים את היומן.** לקח שחזר פעמיים ואושר על ידי המשתמשת גובר על ברירת מחדל כללית, אבל לא על כלל זהב. העדכון השבועי (`higgsfield-updater`) מקדם לקחים כאלה לתוך הסקילים עצמם.

## ח. סגנון עבודה
24. מדברים עם המשתמשת בעברית, בגוף נקבה, קצר וברור. פרומפטים למודלים כותבים באנגלית.
25. כל שלב נגמר ב: מה נעשה, מה מוכן לאישור, ומה הצעד הבא.


=== FILE: higgsfield-master/references/SKILLS-MAP.md ===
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


=== FILE: higgsfield-master/references/community/WHATS-NEW-2026-12.md ===
# WHAT'S NEW — Higgsfield, checked 2026-12-27

Primary source: the official changelog, https://higgsfield.ai/creator-hub/changelog (recent) and https://higgsfield.ai/creator-hub/changelog/2026-MM (monthly). The same feed is at https://higgsfield.ai/whats-new . Months Aug–Dec 2026 were read. Blog posts are cited where they add specs.

## 00. Since 2026-12-20 (read 2026-12-27)
- **12-21** **Sound Effects** skill for Supercomputer and the Higgsfield MCP: adds sound effects to a finished video (see workflows/sfx.md). https://higgsfield.ai/creator-hub/changelog
- **12-21** **FLUX.3 Upscaler** now handles clips up to 60 s (was 20 s). https://higgsfield.ai/creator-hub/changelog
- **12-21** Claude Opus 5.6 and Sonnet 5.6 added to Supercomputer. https://higgsfield.ai/creator-hub/changelog
- **12-20** Arena adds a **Code to Video (LLM)** category. https://higgsfield.ai/creator-hub/changelog
- **Genkai** (video to anime, model `genkai_video`, first seen in the live catalog 12-27; no changelog line read). workflows/genkai.md
- **Arena Zero Contest** (opened 12-23): $50,000 for one original 5–15 min episode set in the Arena Zero world, solo or teams of up to 4, made on Higgsfield; closes **2027-01-06 22:00 UTC**; prompts and generation history become public. https://higgsfield.ai/blog/arena-zero-contest-win-for-an-original
- New `/generate` routes: `/start/anime-studio`, `/start/genkai`, `/magi/2`, `/wan-3`, `/wan-3-0`, `/wan/3`, `/roblox-studio-intro`, `/epidemic-sfx-intro`, `/oauth/connect`, `/academy/kaye-creatives-creator-playbook`, `/enterprise-use-agreement` (369 routes; `/start/magi-2-intro` gone).

## 0. Since 2026-12-13 (read 2026-12-20)
- **12-19** **Anime Studio** (script/manga/idea → anime scenes 3–45 s with sound; Anime Cast designs characters; MCP `/anime`). Models `animation_studio_video/_image/_location/_prop`. https://higgsfield.ai/blog/meet-higgsfield-anime-studio ; workflows/anime-studio.md
- **12-18** **Seedance 2.6** and **2.6 Flash** (ByteDance, announced Dec 16): 4–30 s, up to 4K (Flash 1080p), up to 50 refs (Flash 20), edit and extend. Opt-in; `auto` still routes to Seedance 2.5. https://higgsfield.ai/blog/seedance-2-6-on-higgsfield
- **12-17** **Kling 4.5 Preview** gets Reference mode (up to 6 images, mentioned with `@`). https://higgsfield.ai/creator-hub/changelog
- **12-16** **Muse Video 2 / Muse Image 2** (Meta; Arena codename "Black Swan"). Promo 1 credit/s for video until Dec 22. https://higgsfield.ai/blog/muse-2-0-on-higgsfield · **Happy Wan Prime 4K** with optional HDR.
- **12-15** **Higgsfield Runtime Sakuga**: 96-hour AI animation hackathon, $200K, submissions closed Dec 19 23:00 UTC. https://higgsfield.ai/creator-hub/changelog
- **12-14** **Kling 4.5 Preview**: 3–45 s, multi-shot, native audio, 480p Draft then 1080p. https://higgsfield.ai/blog/kling-4-5-on-higgsfield
- **12-12** **Mirelo SFX 2.0** (Audio): video-to-audio, adds effects, ambience and music to an uploaded video. https://higgsfield.ai/creator-hub/changelog
- Also in the catalog (no changelog line read): `nano_banana_3_layer_separation`.
- New `/generate` routes: `/anime-studio-intro`, `/kling` (+`/kling/3`, `/kling/4`, `/kling/4-5`, `/kling-o1-*`), `/seedance` (+`/seedance/2-0`, `2-5`, `2-6`), `/meta-muse/image-2`, `/meta-muse/video-2`, `/start/muse`.
- Contest dates in section B (Prompt Battle, $2M workshop, Runtime Contest) are now past.

## A. Status of the items already on our list
| Item | Status | Date / source |
|---|---|---|
| Seedance 2.5 | Confirmed. Since then: 4K (Nov 11), **Seedance 2.5 Flash** (Nov 12, 480/720p, not in the US), Draft Mode (Sep 22), which became the **"480p Draft" Quality option** (Dec 11), and unlimited in the MCP trial and on the Scale plan (Nov 21) | Released 2026-08-06, https://higgsfield.ai/creator-hub/changelog/2026-08 ; https://higgsfield.ai/creator-hub/changelog ; https://higgsfield.ai/blog/seedance-unlimited |
| Kling 4.0 | Confirmed (3–30 s, 10 keyframes, 15 refs). Also **Kling 4.0 Flash** (Nov 4) and **Kling Image 4.0** (Nov 17) | 2026-10-21, https://higgsfield.ai/creator-hub/changelog/2026-10 ; https://higgsfield.ai/blog/kling-4-0-on-higgsfield |
| Happy Wan | Confirmed. Spelled "Happy Wan" in the changelog and "HappyWan" in the footer and blog. Two models: **Happy Wan** and **Happy Wan Prime** (code name "Black Falcon"); #1 on the Arena video board | 2026-12-07, https://higgsfield.ai/creator-hub/changelog ; https://higgsfield.ai/blog/happy-wan-on-higgsfield |
| Cinema Studio 4.0 | Confirmed. Relight and Color Palette became standalone tools (Aug 21) | 2026-08-12, https://higgsfield.ai/creator-hub/changelog/2026-08 |
| GPT Image 2.6 | Confirmed. Two modes: **Flare** (fast) / **Sunburst** (precise). GIF, and SVG in preview | 2026-11-05, https://higgsfield.ai/creator-hub/changelog/2026-11 ; https://higgsfield.ai/blog/gpt-image-2-6-higgsfield |
| Nano Banana 3 | Confirmed (1K–8K, Thinking levels, Web/Image search, SVG/transparent output), rolling out gradually | 2026-12-08, https://higgsfield.ai/creator-hub/changelog ; https://higgsfield.ai/blog/nano-banana-3-on-higgsfield |
| Soul 2.0 | Exists (footer "Soul 2.0"; comparison post dated 2026-09-08). **Release date not found** in the Aug–Dec changelog, so it is UNVERIFIED (probably before August) | https://higgsfield.ai/blog/soul-2-vs-nano-banana-pro |
| Seedream 5.5 | Confirmed; 4K added Nov 26; not available in the US | 2026-11-09, https://higgsfield.ai/creator-hub/changelog/2026-11 |
| Genjutsu | Confirmed; **Genjutsu Restyle** (Sep 30), **Genjutsu Lite** (Oct 19) | 2026-09-01, https://higgsfield.ai/creator-hub/changelog/2026-09 ; https://higgsfield.ai/blog/higgsfield-genjutsu |
| Isekai | Confirmed (blog). No changelog entry was found in the months read. The `/taijutsu-intro`, `/tsukuyomi-intro` and `/kaigen-intro` routes all serve the Isekai page | blog 2026-12-03, https://higgsfield.ai/blog/meet-higgsfield-isekai |
| Katana | Confirmed (Claude skill; Aura Farming / Motion / Clipping) | 2026-10-08, https://higgsfield.ai/creator-hub/changelog/2026-10 |
| Shorts Studio | Confirmed | 2026-11-03, https://higgsfield.ai/creator-hub/changelog/2026-11 |
| Content Factory | Confirmed | 2026-10-22, https://higgsfield.ai/creator-hub/changelog/2026-10 |
| Property Studio | Confirmed (beta) | 2026-11-19, https://higgsfield.ai/creator-hub/changelog/2026-11 |
| Musical Cards | Confirmed; MCP command `/musical-cards` | 2026-12-10, https://higgsfield.ai/creator-hub/changelog |
| Editing Room | Confirmed | 2026-11-20, https://higgsfield.ai/creator-hub/changelog/2026-11 |
| Supercomputer | Confirmed (guide dated 2026-07-03). New since: Projects (Aug 23), Deploy GPU / **GPU Harness** (Nov 13), **linked Claude billing** (Nov 17), **App Builder** (`/app-builder-intro`) | https://higgsfield.ai/blog/higgsfield-supercomputer-guide |
| Agentic Canvas | **NOT FOUND, UNVERIFIED.** No page, route, changelog entry or UI string uses this name. Related real things: the nav label "Agentic" → `/supercomputer`; **Higgsfield Canvas** (`/canvas-intro`, a Studio); MCP tools `canvas_create/…` (named in the Higgsfield MCP server instructions, not on the site) | route list in https://higgsfield.ai/generate |

## B. Missing from our list — dated changelog (newest first)
### December 2026
- **12-11** GPT-6.3 Astra in Supercomputer · Seedance 2.5 Draft is now a Quality option (480p Draft next to 720p/1080p/4K). https://higgsfield.ai/creator-hub/changelog
- **12-09** **FLUX 3.1 Video** (Black Forest Labs): text / start frame / references, sound in every clip; 5–20 s, 720p–4K, up to 8 refs, Edit mode, Quality/Fast. https://higgsfield.ai/creator-hub/changelog
- **12-07** **Prompt Battle** on Arena: $500K across 93 places; submissions until **Dec 16 20:00 UTC**. https://higgsfield.ai/blog/higgsfield-arena-prompt-battle
- **12-05** **Higgsfield Arena** (https://higgsfield.ai/arena): blind side-by-side model ranking (Bradley-Terry). Leaderboard as of Dec 13 (173,378 votes), video: Happy Wan 1198 > Seedance 2.5 1142 > Seedance 2.0 1039 (not used in this suite) > MAGI-2 1032 > Wan 3.0 964 > FLUX 3.1 Video 933 > Kling 4.0 884 > MiniMax H3 809. Image: Seedream 5.5 1056 ≈ Nano Banana 3 1054 > Seedream 5.0 Pro 1012.
- **12-05** **Runtime Contest**: $500K AI-video hackathon (deadline Dec 13 12:00 UTC). https://higgsfield.ai/creator-hub/changelog
- **12-04** **Higgsfield Talent** program (creators develop a film or series toward Higgsfield Originals) · **$2M AI Film Workshop**: free, on YouTube, **Dec 16 2026, 18:00 UTC**, about making *Arena Zero 2* · Talent Contest winners (from 2,647 films; ANTHROPY by kasheev). https://higgsfield.ai/creator-hub/changelog ; https://higgsfield.ai/ai-filmmaking-workshop
- **12-03** **FLUX 3.1 Image** (generate and edit). https://higgsfield.ai/creator-hub/changelog
- **12-02** GLM-5.4 in Supercomputer. https://higgsfield.ai/creator-hub/changelog
### November 2026
- **11-30** **Seed Audio 1.5** (ByteDance): a full sound scene (dialogue, music, ambience, effects) in one pass; stems, video input, dubbing. https://higgsfield.ai/creator-hub/changelog/2026-11
- **11-24** **MAGI-2** (Sand.ai, exclusive first access): 4–30 s, 1080p/25 fps, video plus sound, refs 10 img / 5 vid / 5 audio. https://higgsfield.ai/blog/higgsfield-magi-2
- **11-20** **Higgsfield MCP moves to CIMD**: DCR switched off **2027-01-01** (affects only custom MCP clients). https://higgsfield.ai/blog/higgsfield-mcp-moves-to-cimd
- **11-19** **Ideogram 4.6** (precise editing). https://higgsfield.ai/creator-hub/changelog/2026-11
- **11-18** Gemini 4 Neon · **11-17** **Kling Image 4.0** (2K/4K/8K, long text, 70+ fonts) · GPT-6.2 Astra/Sol · **Linked billing for Claude** (Claude usage in Supercomputer billed by Anthropic to your own Claude Platform organization). https://higgsfield.ai/creator-hub/changelog/2026-11
- **11-16** **Short Drama Studio** (script → episodes with a consistent cast; 15 styles). https://higgsfield.ai/blog/higgsfield-short-drama-studio
- **11-13** **Higgsfield GPU Harness** (cloud GPU computer, 71–197 credits per GPU-hour) · Discord 300K contest. https://higgsfield.ai/blog/higgsfield-gpu-harness
- **11-12** **Talent Contest** ($1M, 20 places; closed Nov 26) · **Seedance 2.5 Flash**. https://higgsfield.ai/creator-hub/changelog/2026-11
- **11-10** Gemini 4 Carbon · **11-09** Claude Fable 5.2 in Supercomputer; **Ads Studio** makes video ads via the agent · **11-06** Inkling 2 Small · **11-05** **Gemini Omni Flash 1.2** · **11-04** **Kling 4.0 Flash** · **11-02** **Higgsfield Mangaka** (idea → manga/comics/webtoon) · **11-01** Global Film Festival winners. https://higgsfield.ai/creator-hub/changelog/2026-11
### October 2026
- **10-30** **Higgsfield Intone**: talking characters with a voice that stays the same across scenes · **Ideogram 4.5 Precise Edit**. https://higgsfield.ai/creator-hub/changelog/2026-10
- **10-27** GPT-6.1 Terra · **10-26** **Higgsfield Playable** (browser mobile games from a description or gameplay video; Playable Ads for Enterprise). https://higgsfield.ai/blog/higgsfield-playable-ads-and-games
- **10-23** **Ideogram Vector 1.0**; Kimi K3.1 Pro · **10-21** **Weekly Challenge** moved on-platform (current: WCC#8 "Close Enough", open until Dec 16, 300K credits; https://higgsfield.ai/community/contests) · **10-20** Chinese UI.
- **10-19** **Genjutsu Lite**; **3D Angles** ChatGPT plugin · **10-16** Academy course *AI Creation: First Steps* · **10-15** **Higgsfield Community**; FLUX 3 Video Upscaler update · **10-13** Unlimited Wan 3.0 week · **10-06** **Ad Multiplier** UI; **Nano Banana 2.1** · **10-02** **AI Influencer** (19 settings, no prompts); API cashback · **10-01** **Grok Imagine Video 1.5**; **FLUX 3 Image**. https://higgsfield.ai/creator-hub/changelog/2026-10
### September 2026
- **09-30** **Ads Studio** (static ads from a URL); Ideogram 4.5; Genjutsu Restyle; ChatGPT extension · **09-29** OpenAI Dots; GPT-6.1 Sol; credit reset · **09-28** **Eleven v4** · **09-27** Claude Sonnet 5.5 · **09-23** **Production Skills Bundle** (11 workflows for Blender/Adobe/TouchDesigner/DaVinci); **Seedream 5.0 Flash**; Claude Opus 5.5 · **09-22** **GPT Image 2.5**; GPT-6 Sol/Luna · **09-16** **Higgsfield API** · **09-15** After Effects presets · **09-11** **AI Motion Designer** · **09-10** Effects 2.0 in ChatGPT · **09-04** **3D Jutsu**; GPT-6 Astra · **09-03** Claude Fable 5.1. https://higgsfield.ai/creator-hub/changelog/2026-09
### August 2026
- **08-31** **MiniMax H3 Max** (768p; base H3 up to 2K) · **08-28** Korean/Japanese UI; Gemini Omni 1.1 Flash · **08-27** **FLUX 3 Video Upscaler**; Recraft V4 Styles / V4.1 Utility · **08-26** GLM-5.3 Flash · **08-25** Ad Multiplier skill for Claude · **08-24** **Wan 3.0 / Wan 3.0 Prime**; Affiliate program · **08-23** Projects in Supercomputer · **08-22** Grok Bot in MCP · **08-21** **Blender plugin**; Relight and Color Palette standalone · **08-20** **Faceless Studio** standalone · **08-11** **Higgsfield Layers**; Spanish UI · **08-10** Film Festival; new Audio + Qwen; Academy redesign · **08-07** 13 Viral Presets. https://higgsfield.ai/creator-hub/changelog/2026-08

## C. Not in the changelog but live or announced on the site
- **Higgsfield Miracle**: real-time editing of an existing clip (recolour by hex, remove or add objects, live text, relight, texture). **Coming soon, waitlist**, partner testing. https://higgsfield.ai/higgsfield-miracle
- **Higgsfield App Builder** (Supercomputer): generative web apps; end users spend their own credits; `*.higgsfield.app`. https://higgsfield.ai/app-builder-intro
- **Higgsfield Instant** (Chrome): Recreate any web image with Soul or Face Swap; prompt panels on YouTube tutorials. https://higgsfield.ai/higgsfield-instant
- **Higgsfield CLI**: `brew install higgsfield-ai/tap/higgsfield` / `npm i -g @higgsfield/cli`; `higgsfield generate cost|create`; `--json`. https://higgsfield.ai/blog/higgsfield-cli
- **Soul Cinema 1.5** image model (shown on /generate and /ai/image); its release date was not found (UNVERIFIED).
- **Academy:** 2 new courses (*ai-creation*, *build-3d-games-mcp*); see academy-catalog.md.
- **Plus plan price reference changed:** "$49 / 1,000 credits" in Oct–Nov posts, "$59 / 1,200 credits" in Dec posts (https://higgsfield.ai/blog/higgsfield-musical-cards). Check https://higgsfield.ai/pricing before quoting.

## D. Dates to watch
- 2026-12-16 18:00 UTC: $2M AI Film Workshop (YouTube). 2026-12-16 20:00 UTC: Prompt Battle closes. 2026-12-16: WCC#8 closes.
- 2027-01-01: MCP Dynamic Client Registration is switched off (CIMD only).


=== FILE: higgsfield-master/references/community/academy-catalog.md ===
# Higgsfield Academy — full catalog vs. our course notes (snapshot 2026-12-13)

Sources: academy sitemap https://higgsfield.ai/academy/sitemap.xml (17 course pages + 178 lesson URLs), catalog payload of https://higgsfield.ai/academy/courses, landing page https://higgsfield.ai/academy, lesson pages under https://higgsfield.ai/academy/courses/<course>/<lesson>.

**Result:** 17 courses are live. 15 match our `references/courses/*.md`. **2 courses are NEW to us: `ai-creation` (8 lessons) and `build-3d-games-mcp` (10 lessons).** No new lessons were added to the 15 courses we already have.

Limits of this snapshot:
- Lesson pages server-render only metadata + a short summary (`mdxTree`). The full transcripts are WebVTT files and the PDFs/skills are on `d2245ubjcvacnx.cloudfront.net`, which this session's proxy blocks. So the NEW-course digests below come from the lesson-page text, homework definitions and the blog post https://higgsfield.ai/blog/higgsfield-academy. The PDF/skill contents are **UNVERIFIED**.
- The `ai-creation` lessons 6–7 are locked for logged-out visitors and returned no body text.

## Catalog

| # | Course (slug) | Title | Lessons | Min | Level | Category | Published / updated | We have it? |
|---|---|---|---|---|---|---|---|---|
| 1 | [`blockbuster-4k`](https://higgsfield.ai/academy/courses/blockbuster-4k) | Blockbuster 4K: The AI Filmmaking Pipeline | 10 | 40 | Intermediate | movie-making | 2026-07-18 / 2026-10-16 | yes (`courses/blockbuster-4k.md`) |
| 2 | [`santiago-cinematic`](https://higgsfield.ai/academy/courses/santiago-cinematic) | Build an Ultra-Realistic Short Film in 4K | 19 | 33 | Intermediate | movie-making | 2026-07-21 / 2026-10-07 | yes (`courses/santiago-cinematic.md`) |
| 3 | [`ai-vfx-real-footage`](https://higgsfield.ai/academy/courses/ai-vfx-real-footage) | Add AI VFX to Real Footage | 11 | 12 | Advanced | movie-making | 2026-07-25 / 2026-10-07 | yes (`courses/ai-vfx-real-footage.md`) |
| 4 | [`ai-animated-short`](https://higgsfield.ai/academy/courses/ai-animated-short) | Make an AI Animated Short | 11 | 17 | Intermediate | movie-making | 2026-07-25 / 2026-10-07 | yes (`courses/ai-animated-short.md`) |
| 5 | [`seedance-25-ai-filmmaking`](https://higgsfield.ai/academy/courses/seedance-25-ai-filmmaking) | How to evaluate AI filmmaking demos | 11 | 20 | Beginner | movie-making | 2026-08-07 / 2026-08-10 | yes (`courses/seedance-25-ai-filmmaking.md`) |
| 6 | [`ai-ad-3-step`](https://higgsfield.ai/academy/courses/ai-ad-3-step) | The 3-Step Realistic AI Ad Workflow | 16 | 36 | Intermediate | ugc-social-content | 2026-07-25 / 2026-10-07 | yes (`courses/ai-ad-3-step.md`) |
| 7 | [`claude-higgsfield-ai-ad-agency`](https://higgsfield.ai/academy/courses/claude-higgsfield-ai-ad-agency) | Build an AI Ad Agency with Claude + Higgsfield | 12 | 22 | Beginner | ugc-social-content | 2026-08-07 / 2026-08-10 | yes (`courses/claude-higgsfield-ai-ad-agency.md`) |
| 8 | [`cinematic-realism-4k`](https://higgsfield.ai/academy/courses/cinematic-realism-4k) | Seedance 4K: Cinematic Realism | 8 | 14 | Intermediate | movie-making | 2026-07-25 / 2026-10-07 | yes (`courses/cinematic-realism-4k.md`) |
| 9 | [`brand-visuals-ai`](https://higgsfield.ai/academy/courses/brand-visuals-ai) | Build a Brand's Visuals with AI | 9 | 26 | Intermediate | ugc-social-content | 2026-07-25 / 2026-10-07 | yes (`courses/brand-visuals-ai.md`) |
| 10 | [`cinematic-ad-e2e`](https://higgsfield.ai/academy/courses/cinematic-ad-e2e) | Make a Cinematic Ad End-to-End | 10 | 46 | Intermediate | ugc-social-content | 2026-07-25 / 2026-10-07 | yes (`courses/cinematic-ad-e2e.md`) |
| 11 | [`automate-faceless-niche`](https://higgsfield.ai/academy/courses/automate-faceless-niche) | Automate a Faceless Niche Channel | 11 | 10 | Intermediate | automate-agents | 2026-07-25 / 2026-10-07 | yes (`courses/automate-faceless-niche.md`) |
| 12 | [`faceless-channel`](https://higgsfield.ai/academy/courses/faceless-channel) | Build a Faceless Channel | 7 | 14 | Beginner | ugc-social-content | 2026-07-25 / 2026-10-07 | yes (`courses/faceless-channel.md`) |
| 13 | [`mix-ai-real-footage`](https://higgsfield.ai/academy/courses/mix-ai-real-footage) | Mix AI with Real Footage | 10 | 5 | Intermediate | ugc-social-content | 2026-07-25 / 2026-10-07 | yes (`courses/mix-ai-real-footage.md`) |
| 14 | [`build-3d-games-mcp`](https://higgsfield.ai/academy/courses/build-3d-games-mcp) | Build 3D Games with MCP | 10 | 12 | Beginner | automate-agents | 2026-07-25 / 2026-10-07 | **NEW** |
| 15 | [`cinematic-car-commercial`](https://higgsfield.ai/academy/courses/cinematic-car-commercial) | Direct a cinematic AI car commercial | 11 | 35 | Intermediate | ugc-social-content | 2026-08-09 / 2026-08-10 | yes (`courses/cinematic-car-commercial.md`) |
| 16 | [`direct-ai-fight-scenes`](https://higgsfield.ai/academy/courses/direct-ai-fight-scenes) | Direct AI fight scenes through controlled iteration | 5 | 16 | Intermediate | movie-making | 2026-08-09 / 2026-08-10 | yes (`courses/direct-ai-fight-scenes.md`) |
| 17 | [`ai-creation`](https://higgsfield.ai/academy/courses/ai-creation) | AI Creation: First Steps | 8 | 102 | Beginner | movie-making | 2026-10-16 / 2026-12-02 | **NEW** |
The order is the catalog order on https://higgsfield.ai/academy/courses. The landing page's ItemList features only #1–#4. The /academy hero ("Learn AI video from zero. 7 lessons. 90 minutes", certificate, "Start for free") points to `ai-creation`.

Note: The catalog says `santiago-cinematic` has 19 lessons. The sitemap lists 19 lesson URLs, and we have all of them.

Other Academy-adjacent items from the academy sitemap and landing page:
- **Filmmaker Grant** https://higgsfield.ai/filmmaker-grant: up to 200K generation credits. There is no application: the team reviews published Open Projects every week. Criteria: "Idea. Taste. Craft." Craft means consistent characters, clean cuts, sound that fits, and a finished project.
- **AI Filmmaking Workshop** https://higgsfield.ai/ai-filmmaking-workshop: live on YouTube, Wed **Dec 16, 2026, 10 AM PT** (18:00 UTC per the changelog). Topics: character consistency (face, body, voice), production problems, workflow and QC, and a live build of a cinematic scene. 500,000 credits are given away during the stream. The changelog calls it "The $2M AI Film Workshop" (~5 h, built on what the team learned making *Arena Zero 2*): https://higgsfield.ai/creator-hub/changelog
- The "Want more?" YouTube extras on /academy are titled: "Claude Opus 5.5 + Higgsfield Make Insane Motion Graphics! (Claude Motion)", "Claude Opus 5.5 Made Aura Farming Clipping Faster than Ever!", "How To Prompt Like a Director Using Opus 5.5 + Seedance 2.5 (Full Workflow)", "Can AI Beat VFX? (feat. ErikDoesVFX)", "GPT-6 Astra Changed Meta Ads Forever!", "Did AI Change Editing Forever? (GPT-6 Astra + DaVinci Resolve)". Only the titles were seen; the content is UNVERIFIED.
- Changelog 2026-08-10: "Academy was redesigned around interactive video lessons. The old courses are retired." Changelog 2026-10-16: the Academy added AI Creation: First Steps. https://higgsfield.ai/creator-hub/changelog/2026-08 , https://higgsfield.ai/creator-hub/changelog/2026-10
- The Community rating gives **+15 rating points** for completing the Academy beginner course: https://higgsfield.ai/blog/higgsfield-community

---

## NEW course 1 — `ai-creation` · "AI Creation: First Steps"
URL: https://higgsfield.ai/academy/courses/ai-creation · Beginner · 8 parts (intro + 7 lessons) · 1 h 42 min (102 min) · certificate. Published 2026-10-16, updated 2026-12-02. "Created by Higgsfield Academy". The course payload lists David Matamoros as author (UNVERIFIED whether he is the presenter).

Objectives, verbatim from the course payload:
1. "Develop a clear scene brief and video prompt before generating"
2. "Create and edit character, product, and location assets"
3. "Direct framing, movement, timing, and sound with references"
4. "Review generated takes and make focused revisions"

| # | Lesson | URL | What it teaches (page summary) | Homework (verbatim; required to unlock) | Downloads listed (content UNVERIFIED) |
|---|---|---|---|---|---|
| 0 | Welcome to AI Creation | https://higgsfield.ai/academy/courses/ai-creation/introduction | "Start with the course introduction, then follow the seven lessons in order." | — | — |
| 1 | Your First Video | https://higgsfield.ai/academy/courses/ai-creation/your-first-video | "Describe a scene and generate a short video. Use the visual companion to review prompt structure, generation settings, and ways to develop your scene." | "Create three videos: one with a simple prompt, one with SuperComputer, and one using a preset." / "Use the same idea for the first two videos and your own photo for the preset." | Your First Video — Visual Companion.pdf |
| 2 | Second Brain | https://higgsfield.ai/academy/courses/ai-creation/second-brain | "Give the assistant a job and develop an idea through conversation… briefing, research, scene development, and revisions." | "Turn your own idea into a 15-second video with SuperComputer." / "Answer its questions and review the prompt before generating." | Second Brain — Visual Companion.pdf |
| 3 | Product Images and Ads | https://higgsfield.ai/academy/courses/ai-creation/product-images-and-ads | "Prepare references, make useful product photos, and choose a video format." | "Create three campaign photos and one vertical ad for a product of your choice, using one location." / "Use your original product photo as a reference. A creator is optional." | Visual Companion.pdf; **Lesson3-ugc-video-creator.md** (a UGC video creator skill); Lesson-3-Final-Assets.zip |
| 4 | Create and Edit Assets | https://higgsfield.ai/academy/courses/ai-creation/create-and-edit-assets | "Create and edit locations and characters for your scene." | "Create one character sheet, then generate and edit a location." / "Add the character sheet and the location before and after your edit." | Visual Companion.pdf; Image and Prompt Library.pdf; **CINEIMAGE skill.zip** |
| 5 | Shot Sizes and Prompting | https://higgsfield.ai/academy/courses/ai-creation/shot-sizes-and-prompting | "Plan the frame, write the action, and refine a take… references, shot timing, and revision." | "Create a scene, change one thing in the prompt, and generate it again." / "Add both videos: before and after the change." | Shot Sizes and Prompting.pdf (9 pp); Camera — Shot Sizes, Angles and Movement.pdf |
| 6 | Direct Your Own Scene | https://higgsfield.ai/academy/courses/ai-creation/direct-your-own-scene | Locked when logged out. Blog: "Staging a scene from start to finish". | UNVERIFIED | UNVERIFIED |
| 7 | Course Field Guide | https://higgsfield.ai/academy/courses/ai-creation/course-field-guide | Locked when logged out. Blog: "Reference material for the whole course". | UNVERIFIED | UNVERIFIED |

Key techniques this course teaches (from the pages above and https://higgsfield.ai/blog/higgsfield-academy):
- **Three entry routes to a first video:** a plain prompt, **Supercomputer** (the agent asks questions and writes the prompt; you review it before generating), and a **preset** with your own photo. Learners compare the same idea made the plain-prompt way and the Supercomputer way.
- **"Second Brain":** give the AI assistant a *job* and develop the idea through conversation (brief → research → scene development → revisions) before generating.
- **Product workflow:** use the original product photo as the reference, make 3 campaign stills plus 1 vertical ad, and keep **one location** for consistency. A "creator" (presenter) is optional.
- **Assets first:** make a character sheet, then generate a location and edit it. Keep the before and after versions.
- **One-variable iteration:** "change one thing in the prompt, and generate it again", then compare before and after. This is the same discipline as the blog's "Common mistakes" lists.
- Access rules: homework accepts only generations from the last 3 days, and each generation can be submitted once. Homework is not graded and only unlocks lessons. Submitting the lesson 3 assignment opens lesson 4. Rewards: Certificate of Completion, "Foundation" achievement, and a "Creator Drop". Source: https://higgsfield.ai/blog/higgsfield-academy
- No prompts are shown verbatim on the pages; they are inside the PDFs, which this session could not fetch (UNVERIFIED).

## NEW course 2 — `build-3d-games-mcp` · "Build 3D Games with MCP"
URL: https://higgsfield.ai/academy/courses/build-3d-games-mcp · Beginner · 10 lessons · 12 min · category automate-agents · published 2026-07-25. Presenter: "Adil", who says he is a computer-science graduate.

Objectives, verbatim: "Connect the MCP workflow and build three distinct game prototypes" · "Publish a prototype to the marketplace with the required presentation assets" · "Compare MCP-assisted work with Claude alone, then evaluate cost, early results, and studio feedback".

| # | Lesson | URL | Key points |
|---|---|---|---|
| 1 | Intro: Three Real Games, Zero Code | https://higgsfield.ai/academy/courses/build-3d-games-mcp/intro-three-games-no-code | 3 multiplayer games in one afternoon → ~4,000 players and 120 remixes overnight. Problem: games from Claude alone "work mechanically but look unfinished" (capsule characters, grey boxes, one flat texture). Fix: **Claude Fable 5 for game logic + Higgsfield MCP for assets** (skins, textures, environments). |
| 2 | Setup: MCP Connector and Skill | https://higgsfield.ai/academy/courses/build-3d-games-mcp/setup-mcp-and-skill | Takes ~30 s. Two pieces: (1) paste the Higgsfield MCP connector into Claude and sign in, (2) a **custom game skill** that plans the game before any code is written. The skill and prompts are "in the description" (the YouTube description; not fetched, UNVERIFIED). |
| 3 | Scene 1: The Pirate Game | https://higgsfield.ai/academy/courses/build-3d-games-mcp/scene-1-the-pirate-game | A **one-sentence prompt** builds a first-person galleon game: steering, cannons, boarding, a sword fight. Every texture and sound is generated (wood grain, pirates and navy sailors). |
| 4 | With MCP vs. Claude Alone | https://higgsfield.ai/academy/courses/build-3d-games-mcp/mcp-vs-claude-alone | The same sentence and model run without the MCP and skill → the same logic but grey shapes. The MCP also **hosts multiplayer and syncs players**: a friend joins by link, with no backend developer or servers. |
| 5 | Scene 2: Blockfield Shooter | https://higgsfield.ai/academy/courses/build-3d-games-mcp/scene-2-blockfield-shooter | The skill **interviews you first, like a studio scoping a client**, then writes a full design document (mechanics, art direction, level structure, sound). That document, not the one-liner, builds the game. Auto-deploys to a live link. Weapons differ (a slow zooming sniper; a bazooka that destroys blocks). |
| 6 | Scene 3: NeonSlice Fruit Slicer | https://higgsfield.ai/academy/courses/build-3d-games-mcp/scene-3-neonslice-fruit-slicer | Webcam hand-tracking: your fingertip is the blade. Hand tracking, velocity prediction and physics combined in the browser from one prompt. |
| 7 | Publishing to the Marketplace | https://higgsfield.ai/academy/courses/build-3d-games-mcp/publishing-to-the-marketplace | After building, the skill asks whether to **publish to the Higgsfield marketplace**: the game gets discovered, played and **remixed** by strangers. The marketplace was "only launched this week", so there is an early-mover advantage. |
| 8 | The Results I Woke Up To | https://higgsfield.ai/academy/courses/build-3d-games-mcp/the-results-i-woke-up-to | Blockfield: ~4,000 players overnight with no promotion, up to 22 concurrent in one arena, **121 remixes**. |
| 9 | What Three Games Actually Cost | https://higgsfield.ai/academy/courses/build-3d-games-mcp/what-three-games-cost | **$68 total** for all 3 games, failed generations included. The credit breakdown came from asking Claude. Funnel: marketplace = free hosting and validation → you own the code → take winners to digital distribution platforms. |
| 10 | Studio Reaction and Wrap-Up | https://higgsfield.ai/academy/courses/build-3d-games-mcp/studio-reaction-and-wrap-up | The games were sent to Smilegate (the CrossFire studio, 670M+ players) for an unscripted CEO reaction. All 3 games are published with remix enabled. |

Techniques to adopt: (1) Pair an LLM for logic with Higgsfield MCP for assets. (2) Use a skill that **interviews and then writes a design doc** before building. This brief-first pattern matches "Second Brain" above and Supercomputer. (3) Deploy and publish so the remix count gives you free signal. Related: the Higgsfield Playable / Games product (changelog 2026-10-26, https://higgsfield.ai/blog/higgsfield-playable-ads-and-games) and the community blog "Build a Roblox Game in 2 Hours With Claude: Every Prompt + Both Skills" (https://higgsfield.ai/@sanjii/blogs/build-a-roblox-game-in-2-hours-with-claude-every-prompt-both-skills; content not fetchable, UNVERIFIED). No prompts are shown verbatim on the lesson pages.


=== FILE: higgsfield-master/references/community/blog-digest.md ===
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


=== FILE: higgsfield-master/references/community/creators-and-trends.md ===
# Higgsfield Community — creators, winning content, trends (snapshot 2026-12-13)

Sources: the SSR data of https://higgsfield.ai/community , https://higgsfield.ai/community/creators and https://higgsfield.ai/community/blogs (saved 2026-12-13 and parsed offline). Counts reflect what the server rendered on those pages (53 featured projects, 46 "shots" with full prompts, 20 top creators, 50 community blog cards); they are not totals for the whole site. The Community launched on 2026-10-15 (https://higgsfield.ai/creator-hub/changelog/2026-10). Rating points and Recreate are explained in https://higgsfield.ai/blog/higgsfield-community .

## 1. What wins: featured projects
- **Format:** almost all are **narrative short films**. Of 53 featured projects, 52 are `film` and 1 is a `carousel`. Median length is about **5.4 min** (range 1:03–22:10). 39 of 53 are Film Festival entries (`ai_film_festival`, Aug–Sep 2026) and 3 are Talent Contest entries. 52 of 53 have "show prompts" switched on, so the full prompts are public and can be recreated.
- **Most-viewed** (views on 2026-12-13; URL pattern `https://higgsfield.ai/@<user>/projects/<slug>`):
  | Project | Creator | Views | Logline (from the description) |
  |---|---|---|---|
  | don-t-poison-ivy | joeysnoisygroup | 103K | hand-made-looking tale of a house full of growth |
  | fallen-leaves | jacob_everett | 102K | war-torn province, a peasant woman before her executioners |
  | detour | aist | 91K | road-movie odd couple |
  | control | pietromalegori | 88K | near-future overpopulation sci-fi |
  | the-tortoise-and-the-hare | benhamin | 84K | rabbit expedition, tomb-raider parody |
  | the-kiss | seifhussam | 74K | brothers, nightmare thriller |
  | charmed | drm1 | 68K | deadpan Cinderella-as-crime-procedural comedy |
  | thread | pandaproduction | 63K | poetic urban grief/joy piece |
  | the-prompter | allan_ripley | 61K | meta AI-researcher thriller |
  | to-live-another-morning | shox_digital | 59K | Cairo morning romance |
  | fukushima | aist | 55K | disaster docudrama |
  | one-day-with-mr-otter-higgsfield-originals | fotachu | 51K | 21-min kids' spy animation (Higgsfield Originals) |
- **Recurring winning patterns** (from these loglines): a high-concept one-line hook; a genre twist on a familiar tale (fairy tale as a crime procedural, fable as a tomb raid); a strong period or place (WWI, Fukushima, Cairo, Korean palace drama *hwando-seol*); a **hand-made or 2D look** standing out among photoreal work (*let-me-grow* "hand-drawn, tender surreal", *don-t-poison-ivy* "hand-made"). The Film Festival gave category awards; "Art Direction" is the only award label in this data.
- **Vertical serial drama is emerging:** bp180theater, "AI 막장드라마 «혈압극장» 연출", makes Korean makjang (melodrama) episodes with Seedance 2.5 (https://higgsfield.ai/community/creators). Compare Short Drama Studio, launched 2026-11-16.

## 2. Top creators (by rating, from /community/creators)
| Creator | Headline (verbatim) | Location | Views | Rating |
|---|---|---|---|---|
| joeysnoisygroup | Skills Creator on YouTube | nyc | 297.6K | 419 |
| allan_ripley | AI-native filmmaker · Midnight Monkeys | France | 93.4K | 388 |
| stadolnikstudio | Director & AI Filmmaker · Animated Shorts & Brand Films | World | 28.2K | 240 |
| jun_pabon | Jun Pabon | Colombia | 22.2K | 210 |
| alpius | Creator | Miami | 23.0K | 156 |
| dwlsdigital | Film director | Indonesia | 16.6K | 97 |
| visuallyxx | VIDEO EDITOR x AI FILMMAKER | RO | 6.5K | 90 |
| code-oneshot | Directing Chaos, One Prompt at a Time | Cyprus | 54.9K | 87 |
| eduinr | AI Creator, Film Director | Poland | 7.6K | 62 |
| deyo | Filmmaker \| Creative Director \| Storyteller | Berlin | 17.5K | 32 |
Profile URL: `https://higgsfield.ai/@<username>`. Most creators call themselves "AI filmmaker" or "director". Their reach is modest (most have under 500 followers), so a few strong films can put a newcomer near the top of the board.

## 3. Shots: which models the community actually uses
46 public "shots" with full prompts (field `job.jobSetType`):
- `seedance_2_5` **19** (+ `seedance_unlimited` 1, `seedance_2_0` 1, not used in this suite). Seedance 2.5 is the default video workhorse.
- `text2image_soul_v2` **8** (Soul 2.0 stills).
- `hf_mult_motion_control` **5** and `hf_mult_replace_object` 1. These are Genjutsu motion transfer and object swap (job-type mapping per the Higgsfield MCP server notes; mapping UNVERIFIED on the website).
- `nano_banana_2` **5**, `nano_banana_2_1` 1.
- `gpt_image_2_6` 2 (+1 Flare).
- `soul_cinematic` 1, `happy_wan` 1.
At this snapshot, Nano Banana 3, HappyWan and MAGI-2 were barely present among shots because they are new. Arena rankings put HappyWan at #1 for video (https://higgsfield.ai/arena).

## 4. Prompt house style seen in top shots (quoted from the prompts)
- **Reference tagging with roles:** `<<<image_1>>> — reference for the woman, white-gloved usher, collection tray, congregation and church interior.` (@deyo, seedance_2_5). An "ACTIVE REFERENCES" block lists each image, video or audio reference and its job (`<<<video_1>>> – Original soundtrack and master reference for all vocal synchronization and editing`).
- **Format line first:** `Exactly 4 seconds, 16:9. ONE CONTINUOUS HANDHELD SHOT. Fixed 35mm lens, no zoom.` or `FORMAT MODE: 10 seconds, 16:9 widescreen, 24fps, cinematic multi-shot editing with five distinct camera setups.`
- **Timecoded beats to two decimals:** `0.00–0.80 — … 0.80–2.00 — … 2.00–3.30 — …`, with continuity rules inside each beat ("Keep the tray continuously in view").
- **Labelled sections:** SCENE CONTEXT (place, year, genre reference such as "late-1980s Hollywood love story"), CHARACTER AND WARDROBE, weather lock, light and colour.
- **Chinese-language Seedance prompts** are common among top creators (@code-oneshot, @alpius). They use section headers 「参考说明」 (reference notes), 「天气锁定｜风沙」 (weather lock: wind and sand, with a fixed wind direction "从画面右边吹向左边", right to left, for the whole clip), and 「光线/色彩」 (light/colour, "only two accent colours"). The audio rule goes first: `无 bgm，只生成环境音和动作音、指定英文对白` ("no BGM; only ambience and action sounds; specified English dialogue").
- **Negative camera rules for creature shots:** "绝不随机摇晃，绝不突然绕到正面，绝不进行脸部特写、英雄低角度…" ("never random shake, never suddenly circle to the front, no face close-ups or hero low angles"). The camera is justified physically ("shot by another real aerial camera vehicle in strong wind") (@alpius; shot on seedance_2_0, which is not used in this suite: apply the technique in Seedance 2.5).
- **Anatomy locks against model clichés:** "must not become an ordinary lion, goat, minotaur, wolf, bear or dragon" (@alpius).
- **Genjutsu swaps in plain language** (Korean): `<<<video_1>>>속 춤추는 고양이를 <<<image_1>>>고양이로 교체해줘` ("replace the dancing cat in video_1 with the cat from image_1"), plus a short body-shape note (@eduinr, hf_mult_motion_control).
- **Nano Banana edit prompts:** `Use the first image as the exact base` … `CHANGE ONLY …`.
- **Looks that recur:** 1980s/90s cel-anime, 16mm/VHS/DV textures, 1990s hip-hop music-video pastiche (@deyo), deadpan "16mm" comedy, mech battles (@code-oneshot "MK vs PR").
Full raw prompts: /tmp/claude-0/s/462902011653/scratchpad/web/shots_readable.txt (offline copy; not part of the skill).

## 5. Community blogs (creator-written guides, Dec 4–12 2026)
The titles and view counts come from https://higgsfield.ai/community/blogs . The article bodies are on a host the proxy blocked, so **the contents are UNVERIFIED and only the titles are known.**
| Date | Views | Title | URL |
|---|---|---|---|
| 12-07 | 10,980 | How to Make Better AI Videos Without Wasting Your Credits | https://higgsfield.ai/@youtubeteam/blogs/how-to-make-better-ai-videos-without-wasting-your-credits |
| 12-05 | 9,272 | Make Your First AI Video with Higgsfield | https://higgsfield.ai/@adilinthewildtempo/blogs/make-your-first-ai-commercial-with-higgsfield |
| 12-07 | 6,498 | How to Make a Full AI Video in One Claude Chat | https://higgsfield.ai/@flow_creative_123/blogs/how-to-make-better-ai-videos-without-wasting-your-credits-mcp |
| 12-07 | 4,836 | How to Make 45-Second AI Videos: 21 HappyWan Prompts | https://higgsfield.ai/@adilinthewildtempo/blogs/happywan-prompts |
| 12-10 | 4,543 | Build a Roblox Game in 2 Hours With Claude: Every Prompt + Both Skills | https://higgsfield.ai/@sanjii/blogs/build-a-roblox-game-in-2-hours-with-claude-every-prompt-both-skills |
| 12-04 | 3,221 | How to Create Consistent AI Animated Characters | https://higgsfield.ai/@higgsfield.studio/blogs/how-to-create-consistent-ai-animated-characters |
| 12-05 | 2,876 | CONTROL THE SCENE! | https://higgsfield.ai/@kentdhani/blogs/control-the-scene |
| 12-07 | 2,814 | How to Make Realistic AI Films: Dinosaurs in New York | https://higgsfield.ai/@kaye_creatives/blogs/how-to-make-realistic-ai-films-dinosaurs-in-new-york |
| 12-08 | 2,730 | HappyWan Build a Brand Marketing Package: From Logo to Product Ads | https://higgsfield.ai/@adilinthewildtempo/blogs/build-a-brand-marketing-package-with-ai-from-logo-to-product-ads |
| 12-07 | 2,351 | HappyWan For Animation | https://higgsfield.ai/@higgsfield.studio/blogs/happywan-for-animation |
| 12-07 | 2,110 | How to Make AI Video Ads a Business Will Pay For | https://higgsfield.ai/@creator_toolkit/blogs/how-to-make-better-ai-videos-without-wasting-your-credits-make |
| 12-06 | 2,021 | How to Turn Any Recipe Into an Anime Cooking Video with Seedance 2.5 | https://higgsfield.ai/@s_wommack/blogs/how-to-turn-any-recipe-into-an-anime-cooking-video-with-seedance-2-5 |
| 12-09 | 1,556 | Forget Blender. ThreeJS + Claude Is The New AI Video Meta. | https://higgsfield.ai/@chaseai/blogs/forget-blender-threejs-claude-is-the-new-ai-video-meta |
| 12-07 | 1,322 | How I Made a 45-Second AI Commercial With WAN 4.0 (Full Prompts) | https://higgsfield.ai/@sanjii/blogs/how-i-made-a-45-second-ai-commercial-with-wan-4-0-full-prompts |
| 12-08 | 1,213 | Happy Wan first look: a VR glasses commercial through five worlds, every prompt | https://higgsfield.ai/@thomas_lundstrom/blogs/happy-wan-first-look-a-vr-glasses-commercial-through-five-worlds-every-prompt |
| 12-12 | 1,071 | How To Make an Insane AI Short Drama in 30 Minutes | https://higgsfield.ai/@adilinthewildtempo/blogs/how-to-make-an-insane-ai-short-drama-in-30-minutes |
Note: one creator calls the 45-s model "WAN 4.0". Whether HappyWan is marketed elsewhere as Wan 4.0 is **UNVERIFIED**; Higgsfield itself only says "HappyWan / Happy Wan" from Alibaba (https://higgsfield.ai/blog/happy-wan-on-higgsfield).

## 6. Trends (December 2026), with evidence
1. **HappyWan 45-second single-takes and commercials** dominate the new guides (5 of the top 16 community blogs), and HappyWan leads the Arena video board at 1198 (https://higgsfield.ai/arena).
2. **Claude + Higgsfield MCP as the production pipeline:** full video in one chat, Roblox/ThreeJS games, ad campaigns. Supported by official posts (https://higgsfield.ai/blog/full-ad-campaign-inside-claude) and the new Academy course build-3d-games-mcp.
3. **Credit efficiency:** the most-read community guide is about not wasting credits. The official advice is to draft at 480p and then upscale (https://higgsfield.ai/creator-hub/changelog , Dec 11).
4. **Narrative short films and contests drive the views:** Film Festival, Talent Contest ($1M), the $2M AI Film Workshop, Prompt Battle ($500K) and the weekly challenges (https://higgsfield.ai/community/contests).
5. **Monetisation content:** "4 Ways to Make \$10K a Month With AI", "AI video ads a business will pay for", and the official Affiliate and Talent programs.
6. **Stylised animation is growing next to photoreal:** anime cooking, manga to anime (Kling 4.0 frames), Isekai personal cartoons, hand-drawn festival winners.


=== FILE: higgsfield-master/references/community/generate-page.md ===
# What https://higgsfield.ai/generate exposes (snapshot 2026-12-13)

`/generate` serves **Cinema Studio** (the "Studios" item in the top nav). The page is mostly client-rendered, so this file records what the server-side HTML exposes: page title, UI strings, nav, footer and the embedded route list. Anything behind sign-in (exact model pickers, per-setting menus) was **not** seen and is taken from the official blog where noted.

## Page identity (verbatim)
- Title: **"Cinema Studio 4.0 — Direct Every Detail | Higgsfield"**
- Meta description: "Control the camera, lighting, color, and acting in every shot with 30+ camera movement presets and 50+ color palettes. Edit each scene independently and extend your story in any direction."
- Image model string shown: **"Higgsfield Soul Cinema 1.5"**, "Next-generation cinema-grade image creation" (`/soul-cinema`).
- Hero: "BRING YOUR STORIES TO LIFE".
- Sidebar: Home · My generations · My elements · My favorites · Community · Projects (Find project.., sort First created / Last created / Last changed / Name A-Z / Name Z-A) · New project · Explore · Collapse sidebar · Resize split view · Download.
- Featured example projects: **The Cully Hill Boys** (https://higgsfield.ai/@higgsfield.studio/projects/cully-hill-boys), **Zephyr Special**, **Hell Grind**.

## Cinema Studio 4.0 controls (not visible in SSR; from https://higgsfield.ai/blog/cinema-studio-4-0-complete-guide , 2026-10-27)
Genre (General, Action, Epic, Drama, Comedy, Horror, Noir) · Era (1960s, 1980s, 1990s, 2000s, 2020s) · Tempo (Auto, Chaotic, Dynamic, Calm, Single shot) · Camera body (Modern, 35mm Film, 8mm Film, DV Camcorder) · Lens (Clean Sharp, Anamorphic, Vintage Anamorphic, Warm Vintage, Halation Vintage) · Aperture (f/1.4, f/4, f/11) · 30+ camera movements · Emotion wheel (8 emotions, tagged to @character) · 50+ colour palettes · Lighting presets (Silhouette, Practicals, Window, Overhead fall, Contre jour, Soft cross) or manual · up to 50 references, up to 30 s, up to 1080p · AI Cast · Elements (@tags; Auto / Character / Location / Prop). Cost: 10 s = 30 / 70 / 160 credits at 480p / 720p / 1080p. The changelog for Dec 11 2026 says the Seedance 2.5 draft is now a "480p Draft" Quality option that can be upscaled to 1080p (https://higgsfield.ai/creator-hub/changelog).

## Global header nav (verbatim labels → target)
Home `/` · Image `/ai/image` · Video `/ai/video` · Audio `/audio` · MCP `/mcp` · **Agentic** `/supercomputer` · Studios `/generate` · Community `/community` · Contests `/community/contests` · Arena `/arena` · Learn `/academy` · More · Enterprise · Pricing.

## Footer "AI-native creative suite" (verbatim; also on every intro page)
- **Create:** AI Video · AI Video Effects · AI Image to Video · AI Text to Video · AI Video Editor · Shorts Studio · Faceless Studio · AI Explainer · AI Image · Edit Image · Inpaint · AI Image Upscaler · AI Video Upscaler · Mixed Media · AI Face Swap · AI Influencer · Apps
- **Video Models:** Seedance 2.5 · Seedance 2.0 (not used in this suite) · Kling 4.0 · HappyWan · Veo 3.1 · MAGI-2 · Wan 3.0 · Grok Imagine 1.5 · Gemini Omni Flash · MiniMax H3
- **Image Models:** Nano Banana 3 · GPT Image 2.6 · Seedream 5.5 · Flux 3.1 Image · Kling Image 4.0 · Ideogram 4.6
- **Studios:** Cinema Studio · Short Drama · Ads Studio · Marketing Studio · Lipsync Studio · Higgsfield Popcorn · Higgsfield Canvas · Higgsfield Mangaka · Higgsfield Genjutsu · Higgsfield Isekai
- **Soul:** Soul 2.0 · Soul ID Character · Soul Cinema
- **Platform:** Supercomputer · AI Motion Designer · MCP/CLI · API · Collab · Games · Reference Extension
- **Resources:** Blog · Help Center · Academy · Prompt Guide
- Footer link targets seen: /seedance/2.5, /kling-4-0-intro, /happy-wan, /magi-2-intro, /nano-banana/3, /chatgpt-image-2-6, /blog/seedream-5-5-higgsfield, /cinematic-video-generator, /short-drama, /canvas-intro, /mangaka-intro, /genjutsu, /isekai-intro, /soul-intro, /character, /soul-cinema, /supercomputer-intro, /ai-motion-designer, /chat-intro, /games-intro, /nano-banana-pro-prompt-guide, /shorts-studio-intro, /faceless-studio-intro, /explainer-intro.
- Supercomputer sidebar (https://higgsfield.ai/supercomputer SSR): Workspaces · New chat · Projects · Skills · Tools · Faceless Studio · Games · Apps · Connectors · Deploy GPU (New).
- Note: there is **no "Agentic Canvas"** label anywhere. "Agentic" is the nav label for Supercomputer, and "Higgsfield Canvas" (`/canvas-intro`) is a separate Studio. The combination is UNVERIFIED.

## Embedded route list (345 paths in the /generate bundle) — notable ones
The page's HTML contains the site's full route list (saved offline: /tmp/claude-0/s/462902011653/scratchpad/web/raw/route_manifest.txt). Paths that point to products not covered in the skill (checked 2026-12-13):
| Route | What it is (verified by fetching the page) |
|---|---|
| `/higgsfield-miracle` | **Higgsfield Miracle — "Real-Time AI Video Editing, Coming Soon"**: "Edit any clip while it plays. Type the change, watch it land." Recolour an object (typed hex), move or remove an object, live text that holds frame to frame, layers, relight ("same take, any light"), texture slider; face, light and camera "stay exactly as shot". FAQ: not a generation model; "in early testing with selected partners"; waitlist; reached via the MCP or the ChatGPT plugin. |
| `/higgsfield-instant` | **Higgsfield Instant for Chrome**: hover "Recreate" on FILMGRAB, Pinterest, Adobe Stock, Tumblr, Instagram, Shutterstock, Envato, X, ShotDeck and Cosmos (right-click elsewhere); modes **Soul** (your Soul character in the reference's style) or **Face Swap**. On YouTube videos that have a Higgsfield guide, a side panel shows timestamped steps, prompts and files; Recreate opens Higgsfield with the prompt and model preselected. This is probably the footer "Reference Extension" (UNVERIFIED mapping). |
| `/app-builder-intro` | **Higgsfield App Builder** (Supercomputer): full-stack apps from one sentence (design, code, database, sign-in, Higgsfield models wired in). Users sign in with their own Higgsfield account and **spend their own credits**. Up to 20 sites a day. Publishes: 25 Starter / 250 Plus / 500 Ultra / 1,000 per seat Business. Custom domain and badge removal from Plus; default host `name.higgsfield.app`. Can list on the marketplace for remix. Also usable via MCP from Claude or Cursor. |
| `/reality-manipulation` | Genjutsu landing page ("Reality Manipulation for Video"): Object Swap / Motion transfer, use cases "Music videos", "Change the details", "One ad, every market". |
| `/taijutsu-intro`, `/tsukuyomi-intro`, `/kaigen-intro` | All three serve the **Isekai** page ("Higgsfield Isekai: Free AI Cartoon Video Generator"). They look like internal code names or aliases; no separate product. |
| `/whats-new` | Same feed as the Creator Hub changelog, with month filters going back to **January 2026** and type filters (Announcement / Release / Feature / Improvement / Fix). |
| Not fetched (names only, UNVERIFIED) | `/higgsfield-assembly`, `/factor-one`, `/factor-two`, `/ooak`, `/reels-studio-intro`, `/drama-ads-intro`, `/url-to-video`, `/script-to-video`, `/holiday-gift`, `/community/rooms`, `/community/originals`, `/community/feed`, `/plugins/{after-effects,blender,davinci,figma,minecraft,photoshop,premiere-pro}`, `/connectors/slack`, `/skills/{ad-multiplier,editorial-motion-graphics,faceless,stickman-cartoon,ugc,website}`, `/nano-banana-2-lite`, `/steal-chrome-extension`, `/manus`, `/cursor`, `/gpt-astra`, `/gpt-skills`, `/cpp-talents`, `/grants`, `/higgsfield-for-good`. |

## Model availability notes (from the changelog and blog)
- Seedream 5.5 and Seedance 2.5 Flash: **not available in the US** (https://higgsfield.ai/creator-hub/changelog/2026-11).
- Nano Banana 3 is "rolling out gradually" (https://higgsfield.ai/blog/nano-banana-3-on-higgsfield).
- Unlimited and free generations apply on the website only, not via MCP or CLI (https://higgsfield.ai/blog/ai-video-generation-claude-agent-pipeline).


=== FILE: higgsfield-master/references/higgsfield-2026-12/MODEL-GUIDE.md ===
# מדריך המנועים המלא של Higgsfield: כל מודל וידאו ותמונה, ולמה הוא הכי טוב

> **מקור:** הקטלוג החי של Higgsfield (`models_explore list` ו-`get`), נשלף ב-13.12.2026.
> - **71 מודלי וידאו ו-59 מודלי תמונה.** אלה כל המודלים בקטלוג, אף מודל לא דולג.
> - **מחירים:** הצעות מחיר חינמיות (`estimate_*_cost`) באותו יום. המחירים משתנים, לכן לפני כל הרצה בתשלום מבקשים הצעת מחיר מחדש.
> - **שימוש:** בתחילת כל פרויקט עוברים על הטבלה. אם `models_explore list` מחזיר מודל שלא מופיע כאן, קוראים לו `get` ומוסיפים אותו לטבלה.

---

## 0. בחירה מהירה (TL;DR)

| מה רוצים | הבחירה הראשונה | למה |
|---|---|---|
| סצנה קולנועית ריאליסטית, גמר באיכות הכי גבוהה | **Seedance 2.5** (`seedance_2_5`) | רזולוציה עד 4K. אורך 4–30 שניות. עד 30 תמונות רפרנס, 10 סרטונים ו-10 קטעי אודיו. אפשר להתחיל בטיוטה ולהעביר אותה לגמר. |
| "במאי" אוטומטי עם שליטה במצלמה, תאורה, ז'אנר ותקופה | **Cinema Studio 4.0** | כותב את הבימוי בעצמו. רזולוציה עד 1080p, והוא בין היקרים ביותר (16 לשנייה, כמו Seedance 2.5 ב-1080p). |
| דרמה עם דיאלוג, טייק ארוך (עד 45 שניות) והרבה דמויות | **Happy Wan Prime** | הטייק הארוך בקטלוג. עד 50 תמונות רפרנס וסאונד מובנה. זה המנוע של `/short-drama` הרשמי. |
| אנימה (סרטון קצר או סדרה עם קאסט קבוע) | **Anime Studio** (`animation_studio_video`) | כלי ייעודי: 31 סגנונות, 3–45 שניות, עד 1080p, קאסט עקבי בין פרקים. 25 קרדיט ל-10 שניות ב-1080p (הצעת מחיר 2026-12-20). |
| טייק ארוך מאוד (עד 45 שניות) עם מולטי-שוט, או טיוטה זולה | **Kling 4.5 Preview** (`kling_4_5_preview`) | 3–45 שניות, טיוטה ב-480p (10 קרדיט ל-10 שניות) ואז גמר ב-1080p. חזק באנימה ובפעולה, חלש יותר בריאליזם. בלי 4K ובלי עריכת וידאו. נבחר רק כשמבקשים או לאנימה מטקסט. |
| איטרציה זולה ומהירה | **Seedance 2.5 Flash** או **Kling 4.0 Flash** | 480p–720p. Kling 4.0 Flash עולה 1.5 קרדיט לשנייה. |
| וידאו עם אודיו בתקציב נמוך | **MAGI-2** | 1080p קבוע, 2.5 קרדיט לשנייה, איטי. |
| המשך של טייק קיים | **Seedance 2.5** `video_extension`, **Happy Wan** `video_extend` או **Gemini Omni Flash 1.2** `extend` | |
| תיקון אלמנט אחד בטייק טוב | **Seedance 2.5** `video_edit` (באתר 480p–720p), **Kling 4.0** `video-edit` או **Editing Room Edit** | |
| דמות שמדברת למצלמה | **Higgsfield Intone** | |
| להעביר תנועה מסרטון לדמות שלך | **Genjutsu** (`hf_mult_motion_control`) | |
| להחליף אנשים בסרטון | **Higgsfield Isekai** (`cameo`) | רק בהסכמת המצולמים. |
| תמונה כללית: מוצר, עריכה, טקסט מדויק או עיצוב | **GPT Image 2.6** (`gpt_image_2_6`, ברירת המחדל) | |
| בן אדם פוטוריאליסטי חדש מטקסט | **Soul 2.0** (`soul_2`) | 0.12 קרדיט לתמונה (2k, 3:4; `credits` בהצעת המחיר מעוגל ל-1). |
| דף דמות (character sheet), או עריכה שמשאירה את כל השאר זהה | **Seedream 5.5** | |
| לוגו, אייקון או וקטור | **Recraft V4.1** או **Ideogram Vector** | |
| רזולוציה 8K, שקיפות או מסכה | **Nano Banana 3** | |

---

## 1. Happy Wan ו-Happy Wan Prime (ניתוח מעמיק)

**ספק:** Falcon. **מזהים:** `happy_wan`, `happy_wan_prime`.

### מה יש בשניהם (הפרמטרים זהים לגמרי)

**מצבים (`mode`):**
- `generate`: יצירה מטקסט, מפריימים או מרפרנסים.
- `video_edit`: עריכה של סרטון אחד.
- `video_extend`: המשך של סרטון.

**אורך:** 2 עד **45 שניות**, במספרים שלמים. זה הטייק היחיד בקטלוג שעובר את 30 השניות. בעריכה האורך נקבע לפי אורך סרטון המקור.

**רזולוציה:** 480p, 720p או 1080p (ברירת המחדל 720p). אין 4K ואין מצב טיוטה.

**אודיו:** `generate_audio` מופעל כברירת מחדל, כך שדיבור, אפקטים ואווירה נוצרים יחד עם הווידאו.

**יחסי מסך:** auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16.

**מדיה:**

| תפקיד | מגבלה |
|---|---|
| `image_references` | עד **50** תמונות. זה המספר הגבוה ביותר מכל מודלי הווידאו. |
| `video_references` | עד 10 סרטונים, עד 45 שניות במצטבר. עריכה דורשת סרטון אחד בדיוק. בהמשך טייק הסרטון הראשון הוא זה שממשיכים, והשאר משמשים רפרנס. |
| `audio_references` | עד 10 קטעים, כל אחד באורך 2 עד 45 שניות. |
| `start_image` | **אי אפשר לשלב עם רפרנסים.** |
| `end_image` | אפשר לבד או יחד עם `start_image`, אבל לא עם רפרנסים. |

### Happy Wan לעומת Prime

| | Happy Wan | Happy Wan Prime |
|---|---|---|
| מחיר ל-10 שניות ב-1080p | **40 קרדיט** (4 קרדיט לשנייה) | **65 קרדיט** (6.5 קרדיט לשנייה) |
| מחיר לשנייה ב-480p / 720p | (לא נבדק) | 1.5 / 3 |
| הדרגה | הרגילה | Prime, הדרגה העליונה של אותו מנוע |
| שימוש רשמי | | המנוע הנעול של workflow `/short-drama` |

### למה Happy Wan הכי טוב, ומתי
1. **טייק אחד ארוך שבתוכו כמה שוטים** (עד 45 שניות). סצנת דיאלוג שלמה במקום אחד נשארת בתוך טייק אחד, בלי חיבורים ובלי סטייה בין טייקים.
2. **הרבה דמויות, תלבושות ולוקיישנים** בזכות 50 תמונות רפרנס. מתאים לפרק של דרמה עם עד 8 דמויות, 4 לוקיישנים ו-4 אביזרים.
3. **דיבור מובנה בסנכרון שפתיים** בלי קובצי קול. הקול נשמר עקבי רק בזכות "כרטיס קול" מילולי, שחוזר מילה במילה בכל קליפ.
4. **יצירה, עריכה והמשך במנוע אחד.** ממשיכים סצנה בלי להחליף מנוע ובלי לאבד את הלוק.
5. **מחיר:** ב-1080p, Prime זול בכ-59% מ-Seedance 2.5 (6.5 לעומת 16 קרדיט לשנייה). הגרסה הרגילה זולה ב-75%.

### מתי לבחור בגרסה הרגילה ומתי ב-Prime
- **Prime:** גמר, דרמה, דמויות שחייבות להישאר עקביות וכל קליפ שהולך לפרסום. ברירת המחדל של ה-workflow הרשמי.
- **הגרסה הרגילה:** בדיקת בלוקינג ותזמון של סצנה ארוכה, וריאציות זולות ותוכן שהתקציב בו קודם לאיכות.

### מתי Happy Wan לא מתאים
- כשצריך **4K** או מעבר מטיוטה לגמר: עוברים ל-Seedance 2.5.
- כשצריך **פריים פתיחה מדויק יחד עם רפרנסים**: זה לא אפשרי. יש שתי דרכים לעקוף את זה:
  - לוותר על `start_image` ולתאר את הפריים במילים יחד עם הרפרנסים.
  - לעבור ל-Seedance 2.5.
- כשצריך **שליטת מצלמה "במאית"**: Cinema Studio 4.0.

### כללי פרומפט ל-Happy Wan (מתוך `/short-drama`)
- **שפה ואורך:** הפרומפט כתוב באנגלית. עד 20,000 תווים, ובפועל מכוונים לכ-13,300.
- **הפניה לתמונות:** "image reference N". לא משתמשים בתגיות `@`.
- **סדר החלקים** (12 חלקים):
  1. שורת סאונד: `STRICT RULE: Absolutely no music, only diegetic sounds.`
  2. שורת סטייל ומשפט תאורה. המשפט זהה בכל הקליפים של אותה סצנה.
  3. שורת עדשה: rule of thirds, אנמורפי עדין, גרעין 35 מ"מ.
  4. שורות רפרנס: `Image reference N (kind Name): ... 100% as in the reference.` ואחריהן `Continuity:`. לא מתארים שוב את מה שכבר נראה בתמונה.
  5. `In frame only: …`, ומיקומים לפי צד המסך ועומק. מסיימים ב-`Eyelines never at the camera.`
  6. מצב פתיחה: עמידה ומרחקים.
  7. תקציב דיבור לכל דמות: כמה פעמים היא מדברת ובאיזה חלון זמן.
  8. משפטי כוונה, עד 30 מילים.
  9. שורת קצב.
  10. שורות שוט: `S1 0.0-2.5s · size, camera, height, movement · action`.
  11. בלוק Audio: רק מילים בתוך מירכאות נאמרות בקול. כל שורת דיבור כוללת טווח זמן, מי מדבר ואל מי, ואת הקול.
  12. הגבלות: בלי מוזיקה, בלי אפקטים מלאכותיים (whoosh, boom וכדומה) ורק סאונד דייגטי.
- **קצב דיבור:** בערך 3 מילים לשנייה, ובסצנה סוערת עד 3.5. משאירים 2 שניות שקטות בסוף הקליפ. אם נשארות שניות פנויות, המודל ממלא אותן במילים שהוא ממציא.
- **מצלמה:** אף פעם לא זום. בפורמט 9:16 לא עושים פאן, טראק הצידה או קשת.
- **המשך סצנה:** מצב `generate`, כשהקליפ הקודם הוא הסרטון הראשון ב-`video_references`. השרשרת מוגבלת לשני קליפים. לא משתמשים ב-start frame או end frame.
- **רשימת המצב המלאה:** `workflows/short-drama.md`, בסעיף "Clip directing rules".

---

## 2. משפחת GPT Image (ניתוח מעמיק, עם דגש על GPT Image 2)

### טבלת השוואה

| | **GPT Image 2** (`gpt_image_2`) | **GPT Image 2.5** (`gpt_image_2_5`) | **GPT Image 2.6 Sunburst** (`gpt_image_2_6` = `auto`) | **GPT Image 2.6 Flare** (`gpt_image_2_6_flare`) |
|---|---|---|---|---|
| רזולוציה | 1k / 2k / 4k | 1k / 2k / 4k | 1k / 2k / 4k | 1k / 2k / 4k |
| איכות (`quality`) | low / medium / high (ברירת מחדל: low) | low עד max | auto, low עד **max** (ברירת מחדל: medium) | auto, low עד max (ברירת מחדל: low) |
| תמונות רפרנס | **1** (תפקיד `image`) | 16 | **16** (`image_references`) | 16 |
| רקע שקוף / GIF / SVG | לא | חלקי | **כן**: GIF עד 64 פריימים, SVG, שקיפות | כן |
| כמה תמונות בבקשה אחת (`batch_size`) | 1 | | 1–4 | 1–4 |
| יחסי מסך | 8 | 12 | 15, כולל 27:16, 9:8, 4:5 | 15 |
| זכאי ל-Unlimited | **כן** | כן | כן | לא |
| מחיר (2k, high) | **7 קרדיט** | | **2 קרדיט** (4k max: 12) | 2.25 קרדיט |

### למה GPT Image 2 חשוב, ומתי לבחור בו
- **רינדור טקסט וטיפוגרפיה מדויקים,** יחד עם פוטוריאליזם. אלה התגיות שלו בקטלוג (text-rendering, typography, photorealistic, 4k). מתאים לפוסטרים, כותרות, שלטים בתוך פריים ואריזות עם טקסט קריא.
- **זכאי ל-Unlimited** (`supports_unlim`). אם יש לך בתוכנית יצירות ללא הגבלה שחלות עליו, תמונה בו לא עולה קרדיטים, ואז הוא הבחירה המשתלמת. **לפי הבלוג הרשמי (12.2026), Unlimited חל רק בעבודה באתר higgsfield.ai, לא דרך MCP או CLI.** לכן בהפקה ישירה דרך ה-MCP בודקים את הצעת המחיר בפועל לפני שמניחים שזה חינם. אם אין, הוא יקר פי 3.5 מ-2.6 באותן הגדרות.
- **רפרנס אחד בלבד.** הוא טוב ליצירה מטקסט ולעריכה של תמונה אחת, ופחות טוב להרכבה של כמה רפרנסים יחד, כמו פנים, תלבושת ולוקיישן. לזה מתאים יותר 2.6.
- **ברירת המחדל שלו היא `quality: low`.** תמיד מגדירים במפורש `quality: high`, אחרת התוצאה יוצאת חלשה.
- **המלצה:**
  - מתחילים ב-GPT Image 2 כשיש Unlimited שחל עליו.
  - בוחרים בו גם כשהפרויקט כבר נבנה עליו וצריך להמשיך באותו לוק.
  - מכל סיבה אחרת עוברים ל-GPT Image 2.6 Sunburst: זול יותר, מקבל 16 רפרנסים, תומך בשקיפות, GIF ו-SVG, ומגיע לאיכות max.

### Sunburst או Flare
- **Sunburst** (`gpt_image_2_6`) נאמן לזהות. מתאים לפוטוריאליזם, מוצרים, דפי דמות ריאליסטיים (16:9, 2K), לוחות סטוריבורד ופריימים לשוטים.
- **Flare** (`gpt_image_2_6_flare`) נאמן לסטייל. בבדיקה של Katana מ-13.10.2026, Flare נתן את ההיצמדות הטובה ביותר לסטייל ואת החזרתיות הגבוהה ביותר (3 מתוך 3), וגם כיבד נעילת טקסט. מתאים ללוק מסוגנן: אנימה, קומיקס או ציור.
- **GPT Image 2.5** כולל את שתי הגרסאות (Flare ו-Sunburst), אבל הוא דור קודם. בוחרים בו רק להמשכיות עם פרויקט ישן.

---

## 3. כל מודלי הווידאו (71)

> **Seedance 2.0 ו-2.0 Mini לא בשימוש.** הם עדיין בקטלוג, אבל הסקיל עובד רק עם Seedance 2.5 (ו-2.5 Flash לבדיקות זולות).

מחירים: קרדיט לשנייה, לפי הצעת מחיר מ-13.12.2026 על קליפ של 10 שניות (ב-Veo: 8 שניות).

### 3.1 מנועי יצירה מובילים

| מודל (מזהה) | למה הוא הכי טוב | מפרט עיקרי | מחיר |
|---|---|---|---|
| **Seedance 2.5** (`seedance_2_5` = `auto`) | המנוע הכללי הטוב ביותר לגמר. הוא היחיד שמשלב 4K, מעבר מטיוטה לגמר, עריכה והמשך טייק, כולם במנוע אחד. | 4–30 שניות; 480p–4K; עד 30 תמונות רפרנס, 10 סרטונים ו-10 קטעי אודיו; `bitrate_mode: high`; 24fps | 28 ב-4K, 16 ב-1080p, 7 ב-720p, 3 ב-480p (10 שניות, 16:9) |
| **Seedance 2.5 Draft** (במצב `draft: true`) | טיוטה ב-480p שאפשר להעביר לגמר תוך 7 ימים בלי ליצור מחדש (`draft_job_id`) | | הטיוטה והגמר יחד עולים בערך פי 1.19 מהרצה ישירה (3 + 16 לעומת 16 קרדיט לשנייה), ולכן זה משתלם רק כשמשווים כמה טיוטות |
| **Seedance 2.5 Edit** (`mode: video_edit`) | תיקון אלמנט אחד בטייק בלי ליצור אותו מחדש | **באתר 480p–720p**, ומקור עד 20 שניות עדיף | |
| **Seedance 2.6** (`seedance_2_6`) | הדור הבא של Seedance, **רק כשמבקשים אותו במפורש** (ברירת המחדל נשארת 2.5). אותם מצבים ומגבלות כמו 2.5 (4–30 שניות, עד 4K, עד 50 רפרנסים). לפי ByteDance: עקיבה טובה יותר אחרי פרומפט עם כמה פעולות ותנועות מצלמה, ותנועה יציבה יותר. לא נבדק על ידנו | 4–30 שניות; 720p–4K | 7 ב-720p, 16 ב-1080p, 28 ב-4K (הצעת מחיר 2026-12-20) |
| **Seedance 2.6 Flash** (`seedance_2_6_flash`) | גרסה מהירה וזולה של 2.6, כולל edit ו-extension | 720p–1080p; עד 20 רפרנסים | 3 ב-1080p |
| **Kling 4.5 Preview** (`kling_4_5_preview`) | טייק עד 45 שניות עם מולטי-שוט וסאונד מובנה, וטיוטת 480p. רפרנסים כתמונות בלבד (עד 6 לפי ה-changelog, עד 10 לפי הבלוג, והסכמה החיה קובעת), בלי וידאו ובלי עריכה | 3–45 שניות; 480p או 1080p | 2.5 ב-1080p, 1 בטיוטה |
| **Muse Video 2** (`muse_video_2_0`, Meta) | משחק ודיאלוג טבעיים, 720p, סאונד תמיד. חלש בפעולה ובאובייקטים. מצבי generate / edit / extend | 4–30 שניות; 720p | 1 בלבד בזמן המבצע (עד 2026-12-22) |
| **Anime Studio** (`animation_studio_video`) | כלי אנימה עם קאסט, מקומות ואביזרים קבועים (`animation_studio_image/location/prop`) | 3–45 שניות; 480p–1080p; 8–24 fps | 2.5 ב-1080p |
| **Seedance 2.5 Flash** (`seedance_2_5_flash`) | Seedance זול ומהיר: אותם מצבים, כולל edit ו-extension | 480p–720p; 4–30 שניות; עד 10 תמונות, 5 סרטונים ו-5 קטעי אודיו | 5 ב-720p |
| **Seedance 2.5 Flash Edit** | העריכה הזולה ביותר במשפחת Seedance | 480p–720p | |
| **Cinema Studio 4.0** (`cinematic_studio_video_4_0`) | "במאי" אוטומטי: שליטה במצלמה, תאורה, קצב, ז'אנר, תקופה וצבע. **מזהי המצלמה (`camera_model_id`) והז'אנר (`genre_id`) לא מפורסמים, אסור להמציא אותם.** | 4–30 שניות; עד 1080p; edit ו-extension | **16 ב-1080p** (יחד עם Seedance 2.5 ב-1080p, היקרים ביותר) |
| **Cinema Studio 3.5** (`cinematic_studio_video_3_5`) | `camera_style` עם 9 סגנונות (one_take, epic_scale, documentary_snap ועוד), ז'אנר ומולטי-שוט | עד 1080p. חובה לשלוח `prompt_language: "en"` | |
| **Cinema Studio 3.0** (`cinematic_studio_3_0`) | הגרסה הקולנועית הקודמת: 4K וז'אנר | 480p–4K | |
| **Cinema Studio Video v2 / v1** (`cinematic_studio_video_v2`, `cinematic_studio_video`) | v2: מצלמה וצבע מעודנים, 7 ז'אנרים (כולל western ו-suspense), מולטי-שוט, מצבי pro ו-std. v1: קומפוזיציות דרמטיות וסלואו-מושן, 5 או 10 שניות. דור קודם, רק להמשכיות. | | |
| **Kling 4.0** (`kling4_0`) | קיפריימים מסודרים, עריכת וידאו, 4K ו-HDR. מקבל גם תוכן כמו אש וקרבות ש-FLUX חוסם. | 3–30 שניות; 720p–4K; 10 תמונות ו-5 סרטונים | 3.75 ב-1080p |
| **Kling 4.0 Flash** (`kling_4_0_flash`) | **מנוע הבלוקינג הזול ביותר** שעדיין איכותי | 720p; 3–20 שניות | **1.5** |
| **Gemini Omni Flash 1.2** (`gemini_omni_flash_1_2`) | אודיו מובנה של Google, 4K, ו**המשך קליפ (`extend`)** עם עריכה לפי תמונות רפרנס | 3–15 שניות; 360p–4K; 16:9 או 9:16 בלבד; 7 תמונות ו-3 סרטונים | 3.25 ב-1080p |
| **Gemini Omni Flash 1.2 Edit** (`mode: edit`) | עריכה ב-4K עם תמונות רפרנס | | |
| **Gemini Omni Flash 1.1** | הגרסה הקודמת, בלי extend | 3–10 שניות | |
| **Google Veo 3.1** (`veo3_1`) | ריאליזם קיצוני עם אודיו. מתאים לשוט "גיבור" קצר. | **רק 4, 6 או 8 שניות**; 16:9 או 9:16 | 4 |
| **Veo 3.1 Lite** (`veo3_1_lite`) | Veo זול לקליפים בכמות | 4, 6 או 8 שניות | |
| **Happy Wan Prime / Happy Wan** | ראו סעיף 1 | 2–45 שניות | 6.5 / 4 ב-1080p |
| **Wan 3.0 Prime** (`wan3_0_prime`) | כולל מצב "thinking": מתכנן לפני שהוא יוצר. ייחוס זהות, פריים ראשון ואחרון ואודיו מובנה. | עד 30 שניות; עד 1080p; 10 תמונות ו-5 סרטונים | 5.5 |
| **Wan 3.0** (`wan3_0`) | אותם יכולות, זול יותר | | 3 |
| **Wan 2.7 / Wan 2.6** (`wan2_7`, `wan2_6`) | 2.7: אודיו מסונכרן ודמות עקבית (2–15 שניות). 2.6: ניסיוני ומסוגנן. | | |
| **MAGI-2** (`magi_2`) | הזול ביותר עם אודיו מובנה ו-1080p | 4–30 שניות; 1080p קבוע; איטי | **2.5** |
| **MiniMax H3** (`minimax_h3`) | **2K** במחיר נמוך, קיפריימים ורפרנסים של תמונה, וידאו ואודיו | 4–15 שניות | **2** |
| **MiniMax H3 Max** | גרסה מהירה עם עד 12 רפרנסים מכל סוג | 480p או 768p | |
| **Minimax Hailuo** | פיזיקה טבעית ורגש בפנים | 6 או 10 שניות | |
| **FLUX 3 Video** (`flux_3_video`) | סטוריבורד בכמה פריימים, המשך וידאו ו-4K עם אודיו | 5–20 שניות; 720p–4K | 8 ב-1080p |
| **Grok Video 1.5** (`grok_video_v15`) | פיזיקה ותנועת מצלמה, רפרנס אודיו | 2–15 שניות; עד 1080p | 8 ב-1080p |
| **Grok Video 1.5 Lite / Grok Video** (`grok_video_v15_lite`, `grok_video`) | גרסה מהירה וזולה מפריים פתיחה | 1–15 שניות | |
| **Kling 3.0 Omni** (`kling_o3_image_reference`) | **מולטי-שוט** עם 7 תמונות רפרנס ו-4K | 3–15 שניות | |
| **Kling 3.0 Omni Frames** (`kling_o3_flf`) | מולטי-שוט מפריים ראשון ואחרון | 3–15 שניות | |
| **Kling 3.0 Turbo / Kling 3.0 / Kling 2.6** (`kling3_0_turbo`, `kling3_0`, `kling2_6`) | גרסאות קודמות מהירות: אנימציה מפריים פתיחה | | |
| **Happy Horse Video** | אנימציה פשוטה מפריים פתיחה | 3–15 שניות | |

### 3.2 מודלים ייעודיים של Higgsfield

| מודל | למה הוא הכי טוב |
|---|---|
| **Higgsfield Intone** (`intone`) | דמות שמדברת: 1–2 דמויות, 1–6 הקלטות קול, לבד מול המצלמה או בדיאלוג, בחדר מתוך תמונת לוקיישן. עד 1080p. |
| **Genjutsu** (`hf_mult_motion_control`) | העברת תנועה: סרטון אחד מניע עד 49 דמויות מתמונות. |
| **Genjutsu Lite** (`_flash`) | אותו דבר, עד 15 שניות ו-10 תמונות. זול יותר. |
| **Genjutsu Objects Swap** (`hf_mult_replace_object`) | החלפת אובייקטים בסרטון של 4–30 שניות לפי עד 30 תמונות. גרסת Lite מגיעה עד 4K. |
| **Higgsfield Isekai** (`cameo`) | החלפת האנשים בסרטון באנשים מתמונות, תוך שמירה על התנועה, הפריים והסאונד. **רק בהסכמת המצולמים.** |
| **Ad Multiplier** / **Ad Multiplier Recreate** (`ad_multiplier_v2`) | שכפול מודעה לקהל, שפה, מוצר או שחקן אחרים, או החלפה של ה-hook או ה-CTA בלבד. |
| **Marketing Studio Video (V2)** / **Reference Video** (`marketing_studio_v2_video`, `marketing_studio_v2_reference2video`, `marketing_studio_video`) | מודעות מוצר ו-UGC בלחיצה, וגם שחזור סרטון רפרנס עם הדמות והמוצר שלך. |
| **Draw To Video** | ציור או סקיצה שהופכים לווידאו. |
| **Property Studio video** (`realtor_studio_*`) | נדל"ן בלבד, ורק בתוך ה-flow של Property Studio. |
| **Higgsfield Preset** | תבניות ויראליות ישנות. חדשות מפעילים דרך `get_presets` ואז `execute_preset`. |

### 3.3 עריכה ופוסט

| כלי | למה הוא הכי טוב |
|---|---|
| **Editing Room Edit** (`videoshop_edit`) | שינוי לפי פרומפט בקליפ של 0.5–30 שניות |
| **Editing Room Relight** | תאורה מחדש לפי מיקום אורות, מילים או תמונה |
| **Editing Room Camera Move** | צילום מחדש של קליפ עם תנועת מצלמה או זווית חדשה |
| **Editing Room Genjutsu** | החלפת אובייקט בקליפ |
| **Kling 3.0 Omni Edit** (`kling_video_edit`) | עריכה עם עד 4 תמונות רפרנס, ב-4K |
| **FLUX 3 Video Edit** | עריכה בטקסט על 15 השניות הראשונות, 1 קרדיט לשנייה (הצעת מחיר ל-10 שניות: 10) |
| **Kling 3.0 Motion Control** | העברת תנועה בדור של Kling 3 |
| **Reframe** | שינוי יחס מסך, למשל מ-16:9 ל-9:16 |
| **Topaz Hyperion 2.5** | המרה מ-SDR ל-HDR |
| **Topaz / Bytedance Video Upscale / Video Upscale** | הגדלת רזולוציה עד 4K. Bytedance גם מעלה את קצב הפריימים ל-24–60fps. |
| **FPS Boost** | מעלה את קצב הפריימים ל-16–120fps |
| **Video Deflicker** | מנקה הבהובים |
| **Sync Lipsync 3** (`sync_so`) | סנכרון שפתיים לאודיו חדש |
| **dubbing** | דיבוב, עם ElevenLabs או `seed_audio_1_5` |
| **voice_change** | החלפת קול |
| **Video Background Remover / Remove Background** (`sam_3_video`) | הסרת רקע מסרטון |
| **Depth Anything Video** | מפת עומק לקומפוזיטינג |

---

## 4. כל מודלי התמונה (59)

מחירים: קרדיט לתמונה, לפי הצעת מחיר מ-13.12.2026.

### 4.1 מודלים מובילים

| מודל (מזהה) | למה הוא הכי טוב | מפרט | מחיר |
|---|---|---|---|
| **GPT Image 2.6 Sunburst** (`auto` / `gpt_image_2_6`) | ברירת המחדל לכל תמונה: מוצר, עריכה, טקסט מדויק, עיצוב, GIF ו-SVG | עד 4K; איכות עד max; 16 רפרנסים | 2 (2k high), 12 (4k max) |
| **GPT Image 2.6 Flare** | נאמנות לסטייל: אנימה, קומיקס, ציור | | 2.25 |
| **GPT Image 2** | טיפוגרפיה ופוטוריאליזם. זכאי ל-Unlimited. (סעיף 2) | רפרנס 1 | 7 |
| **GPT Image 2.5** | דור קודם (Flare ו-Sunburst) | 16 רפרנסים | |
| **Higgsfield Soul 2.0** (`soul_2` / `soul_v2`) | **בן אדם פוטוריאליסטי חדש מטקסט**: משפיענים, אופנה, אדיטוריאל. לא לחפצים ולא לשמירת פנים מתמונת רפרנס. | 1.5k או 2k; 3:4 | **0.12** (2k; `credits` בהצעת המחיר מעוגל ל-1) |
| **Seedream 5.5** | **דף דמות**, ו**עריכה שמשאירה את כל השאר זהה**, כולל פנים בתמונה אמיתית. רקע שקוף. | 1k–4k; 10 רפרנסים | 1.5 (2k) |
| **Nano Banana 3** | **8K**, SVG, PNG או WebP שקוף, מסכה, רפרנסים של תמונה ושל וידאו | 14 תמונות ו-10 סרטונים | 2 (4k); 0.75 (2k) |
| **Nano Banana 2.1** | **דמות מצוירת או מאוירת חדשה**. לא לצילום ולא לטקסט מדויק. | עד 4K; מסכה; רפרנס וידאו | 2 (2k) |
| **Nano Banana Pro** | איכות גבוהה, טקסט ודיאגרמות | עד 4K | 2 (2k) |
| **Nano Banana 2 / 2 Lite / Nano Banana** (`nano_banana_2`, `nano_banana_2_lite`, `nano_banana`) | מהיר וזול | | |
| **Soul Cinema** (`soul_cinematic`) | **סטילס קולנועיים ופלייטים של לוקיישן** בלוק צילום אמיתי. (הערת שטח: הוא מכניס אנשים לפלייטים, ב-6 מתוך 8 ניסיונות.) | 1.5k או 2k | 0.12 (2k; `credits` בהצעת המחיר מעוגל ל-1) |
| **Cinema Studio Image 2.5 / Cinematic Studio Image** | סטילס קולנועיים עד 4K, עם בחירת מצלמה | | |
| **Soul Cast** | זהות דמות קולנועית עקבית | | |
| **Soul Location** | סביבות ולוקיישנים | | |
| **Seedream 5.0 Pro / Lite / Flash** (`seedream_v5_pro`, `seedream_v5_lite`, `seedream_5_0_flash`) | עריכה לפי הוראה עם "הבנה" חזותית, עד 2K. Flash הוא המהיר. | | |
| **Seedream 4.5** | עריכה מדויקת והמרות, 4K | | |
| **3D Jutsu Angles** | **זוויות חדשות של אותו לוקיישן או אותה סצנה** (מבוסס Seedream 5.0 Pro) | עד 2K | |
| **FLUX 3.1 Image** | **מיקום מדויק עם bounding boxes**, מסכה לעריכה מקומית ו-10 רפרנסים | עד 4K; מצבי fast או quality | 2 (2k, quality) |
| **FLUX 3 Image / FLUX.2 / Flux Kontext** | היצמדות לפרומפט, העברת סטייל (Kontext) | | |
| **FLUX.2 Pro Outpaint / Outpaint** | הרחבת התמונה מעבר לגבולות שלה | | |
| **Kling Image 4.0** | **עד 8K** עם elements ו-10 רפרנסים | 2k–8k | 2 (2k) |
| **Kling O1 Image** | פוטוריאליסטי עם יחסי מסך רחבים | | |
| **MiniMax H3 Image** | **16 רפרנסים** להרכבה, 4K | | |
| **Ideogram 4.6** | **טיפוגרפיה**, מסכה, 2K או 4K | | 3.25 (2k, high) |
| **Ideogram 4.6 Precise Edit** | עריכה ששומרת על הקנבס המקורי | | |
| **Ideogram 4.5** | הגרסה הקודמת. (הערת שטח: לא כיבד הוראת "no-text".) | | |
| **Ideogram Vector** | יצירת SVG, או המרת תמונה לווקטור | | |
| **Recraft V4.1** | **לוגו, אייקונים, וקטור ונכסי מותג**. לא לאנשים. | `model_type` מסוג vector או utility | |
| **Recraft V4 Styles** | יצירה בסטייל Recraft ששמרת | | |
| **Grok Image 2.0 / Grok Image** | אקספרסיבי עם ניגודיות גבוהה | | |
| **Z Image** | מהיר מאוד וזול, מסוגנן | | |
| **Image Auto** (`image_auto`) | בוחר מודל לבד לפי הכוונה בפרומפט | | |

### 4.2 שיווק, כלים ו-flows

| מודל | למה הוא הכי טוב |
|---|---|
| **Marketing Studio Product Shot** (`marketing_studio_2_image`) | צילומי מוצר, פוסטרים ומודעות למרקטפלייס |
| **DTC Ads** (`ms_image`) | מודעות DTC מבוססות ערכת מותג, עד 20 בבקשה אחת |
| **Marketing Studio Image** | מודעת מוצר בלחיצה |
| **Image Command** | פקודת Higgsfield מוכנה (למשל polish) על תמונה אחת |
| **Topaz / Topaz Generative / Bytedance Image Upscale** | הגדלה, עד 4K |
| **Image Background Remover** | הסרת רקע |
| **Image Decompose** | פירוק תמונה לשכבות |
| **Cinematic Studio Soul Cast / Soul Location / soul_cinema_studio / nano_banana_2_shots** (`cinematic_studio_soul_cast`, `cinematic_studio_soul_location`) | מודלים פנימיים של ה-studios |
| **Property Studio still / room picture** (`realtor_studio_still`, `realtor_studio_still_5_5`, `realtor_studio_render_still`) | נדל"ן בלבד, ורק בתוך ה-flow |

---

## 5. השוואת מחירים לשנייה (וידאו, 1080p, אלא אם צוין אחרת)

מחירים אומתו מול הצעות מחיר חיות ב-13.12.2026; מחירים משתנים — לפני כל ריצה מריצים estimate

| זול → יקר | קרדיט לשנייה |
|---|---|
| Kling 4.0 Flash (720p) | 1.5 |
| MiniMax H3 (2K) | 2 |
| MAGI-2 | 2.5 |
| Wan 3.0 | 3 |
| Gemini Omni Flash 1.2 | 3.25 |
| Kling 4.0 | 3.75 |
| Happy Wan · Veo 3.1 (8 שניות) | 4 |
| Kling 4.5 Preview (טיוטה 480p) | 1 |
| Kling 4.5 Preview (1080p) · Anime Studio (1080p) | 2.5 |
| Seedance 2.6 Flash (1080p) | 3 |
| Seedance 2.5 Flash (720p) | 5 |
| Wan 3.0 Prime | 5.5 |
| Happy Wan Prime | 6.5 |
| FLUX 3 Video · Grok Video 1.5 | 8 |
| Seedance 2.6 (1080p) · Seedance 2.5 · Cinema Studio 4.0 | 16 |
| Seedance 2.6 (4K) | 28 |
| Muse Video 2 | 1 (מבצע עד 2026-12-22, אחר כך יעלה, המחיר החדש לא אומת) |

**חשוב:** המחיר משקף את עלות ההרצה, לא את האיכות. בשביל הגמר בוחרים לפי סעיף 0, ובשביל איטרציות בוחרים את הזול שעומד במגבלות.

---

## נספח: אינדקס מזהים מלא (מהקטלוג החי, 13.12.2026)

את המזהה מעבירים ל-`model` ב-`generate_video` או ב-`generate_image`. ההסבר לכל מודל נמצא בסעיפים 3 ו-4, לפי השם.

### וידאו (71)
`auto` Seedance 2.5 · `seedance_2_5` Seedance 2.5 · `magi_2` MAGI-2 · `hf_mult_motion_control` Genjutsu · `hf_mult_motion_control_flash` Genjutsu Lite · `cinematic_studio_3_0` Cinema Studio Video 3.0 · `cinematic_studio_video` Cinema Studio Video · `cinematic_studio_video_v2` Cinema Studio Video · `marketing_studio_video` Marketing Studio · `higgsfield_preset` Higgsfield Preset · `flux_3_video` FLUX 3 Video · `flux_3_video_edit` FLUX 3 Video Edit · `grok_video_v15` Grok Video 1.5 · `grok_video_v15_lite` Grok Imagine Video 1.5 Lite · `video_background_remover` Video Background Remover · `voice_change` voice_change · `dubbing` dubbing · `sync_so` Sync Lipsync 3 · `minimax_hailuo` Minimax Hailuo · `minimax_h3` MiniMax H3 · `minimax_h3_max` MiniMax H3 Max · `wan2_6` Wan 2.6 Video · `seedance_2_0` Seedance 2.0 (לא בשימוש) · `seedance_2_0_mini` Seedance 2.0 Mini (לא בשימוש) · `seedance_2_5_flash` Seedance 2.5 Flash · `seedance_2_6` Seedance 2.6 · `seedance_2_6_flash` Seedance 2.6 Flash · `kling_4_5_preview` Kling 4.5 Preview · `muse_video_2_0` Muse Video 2 · `animation_studio_video` Anime Studio · `ad_multiplier` Ad Multiplier · `ad_multiplier_v2` Ad Multiplier Recreate · `cinematic_studio_video_4_0` Cinema Studio 4.0 · `draw_to_video` Draw To Video · `reframe` Reframe · `topaz_hyperion_2_5` Topaz Hyperion 2.5 · `topaz_video` Topaz · `bytedance_video_upscale` Bytedance Video Upscale · `video_upscale` Video Upscale · `video_deflicker` Video Deflicker · `kling2_6` Kling 2.6 Video · `kling3_0` Kling v3.0 · `kling3_0_turbo` Kling 3.0 Turbo · `kling4_0` Kling 4.0 · `kling_4_0_flash` Kling 4.0 Flash · `kling_o3_image_reference` Kling 3.0 Omni · `kling_o3_flf` Kling 3.0 Omni (Frames) · `kling_video_edit` Kling 3.0 Omni Edit · `happy_horse_video` Happy Horse Video · `hf_mult_replace_object` Genjutsu · `hf_mult_replace_object_flash` Genjutsu Lite · `intone` Higgsfield Intone · `kling3_0_motion_control` Kling 3.0 Motion Control · `grok_video` Grok Video · `gemini_omni_flash_1_1` Gemini Omni Flash 1.1 · `gemini_omni_flash_1_2` Gemini Omni Flash 1.2 · `cameo` Higgsfield Isekai · `wan2_7` Wan 2.7 · `wan3_0` Wan 3.0 · `wan3_0_prime` Wan 3.0 Prime · `happy_wan` Happy Wan · `happy_wan_prime` Happy Wan Prime · `veo3_1` Google Veo 3.1 · `veo3_1_lite` Google Veo 3.1 Lite · `depth_anything_video` Depth Anything Video · `sam_3_video` Remove Background · `fps_boost` FPS Boost · `cinematic_studio_video_3_5` Cinematic Studio Video 3.5 · `marketing_studio_v2_video` Marketing Studio Video · `marketing_studio_v2_reference2video` Marketing Studio Reference Video · `realtor_studio_video` Property Studio video · `realtor_studio_video_lite` Property Studio video · `videoshop_edit` Editing Room Edit · `videoshop_relight` Editing Room Relight · `videoshop_camera_move` Editing Room Camera Move · `videoshop_genjutsu` Editing Room Genjutsu · 

### תמונה (59)
`auto` GPT Image 2.6 · `gpt_image_2_6` GPT Image 2.6 · `gpt_image_2_6_flare` GPT Image 2.6 Flare · `nano_banana_2_1` Nano Banana 2.1 · `nano_banana_3` Nano Banana 3 · `soul_2` Higgsfield Soul 2.0 · `seedream_5_5` Seedream 5.5 · `recraft_v4_1` Recraft V4.1 · `soul_cinematic` Soul Cinema · `gpt_image_2` GPT Image 2 · `cinematic_studio_2_5` Cinema Studio Image 2.5 · `marketing_studio_image` Marketing Studio Image · `ms_image` DTC Ads · `image_auto` Auto · `soul_cast` Soul Cast · `soul_location` Soul Location · `soul_v2` Higgsfield Soul 2.0 · `z_image` Z Image · `nano_banana` Nano Banana · `nano_banana_pro` Nano Banana Pro · `nano_banana_2_shots` Nano Banana Pro · `nano_banana_2` Nano Banana 2 · `nano_banana_2_lite` Nano Banana 2 Lite · `seedream_v4_5` Seedream 4.5 · `flux_2` FLUX.2 · `flux_2_pro_outpaint` FLUX.2 Pro Outpaint · `flux_3_image` FLUX 3 Image · `flux_3_1_image` FLUX 3.1 Image · `flux_kontext` Flux Kontext · `kling_omni_image` Kling O1 Image · `kling_image_4_0` Kling Image 4.0 · `gpt_image_2_5` GPT Image 2.5 · `soul_cinema_studio` soul_cinema_studio · `seedream_v5_lite` Seedream 5.0 Lite · `seedream_5_0_flash` Seedream 5.0 Flash · `seedream_v5_pro` Seedream 5.0 Pro · `3d_jutsu_angles` 3D Jutsu Angles · `grok_image` Grok Image · `grok_image_2_0` Grok Image 2.0 · `ideogram_4_5` Ideogram 4.5 · `ideogram_4_6` Ideogram 4.6 · `ideogram_4_6_precise_edit` Ideogram 4.6 Precise Edit · `ideogram_vector` Ideogram Vector · `recraft_v4_styles` Recraft V4 Styles · `image_background_remover` Image Background Remover · `outpaint` Outpaint · `minimax_h3_image` MiniMax H3 Image · `topaz_image` Topaz · `topaz_image_generative` Topaz · `image_decompose` Image Decompose · `image_command` Image Command · `bytedance_image_upscale` Bytedance Image Upscale · `cinematic_studio_image` Cinematic Studio Image · `marketing_studio_2_image` Marketing Studio Product Shot · `cinematic_studio_soul_cast` Cinematic Studio Soul Cast · `cinematic_studio_soul_location` Cinematic Studio Soul Location · `realtor_studio_still` Property Studio still · `realtor_studio_still_5_5` Property Studio still · `realtor_studio_render_still` Property Studio room picture · 


=== FILE: higgsfield-master/references/higgsfield-2026-12/SYSTEM-MAP.md ===
# Higgsfield System Map (2026-12)

This table maps each web menu item to its MCP entry point and digest file. Digest paths are relative to `workflows/`.
Model catalog: `models.md`, `MODEL-GUIDE.md`, `workflows/models-detail.md`.
Rules: browse and quote with free tools (get_presets, models_explore, estimate_*_cost, editing_room_get_prices, canvas_run confirm=false). Never run a paid tool without the user's yes.

| Menu | Item | MCP entry point | Digest |
|---|---|---|---|
| Image | Create image | `generate_image` (model `auto` or from `models_explore`) | ../models.md, ../MODEL-GUIDE.md |
| Image | Inpaint / Edit | `generate_image` with a mask model: flux_3_1_image, nano_banana_3 (white = edit), ideogram_4_6_precise_edit (black = edit); prompt-only edit (no mask): gpt_image_2_6 (`/inpaint` NOT FOUND) | image-tools.md |
| Image | Relight | Marketing Studio preset "Relight" via `get_presets source:'marketing_studio'` | image-tools.md |
| Image | Upscale / Outpaint / Reframe / Remove BG | `upscale_image`, `outpaint_image`, `reframe`, `remove_background` | image-tools.md |
| Image | Soul ID | `soul_train_wizard`, `show_characters` | image-tools.md |
| Image | AI Influencer | `ai_influencer_get_options` / `_list_presets` -> `ai_influencer_prepare` -> `ai_influencer_generate` | image-tools.md |
| Image | Soul Moodboard, Mangaka | NOT FOUND | image-tools.md |
| Image | Character sheet | `get_preset_instructions /character-sheet` | character-sheet.md |
| Image | Monsters | `get_preset_instructions /monsters` | monsters.md |
| Image | Product photoshoot, Brand assets, Thumbnails | `get_preset_instructions` (respective workflow) | product-photoshoot.md, brand-asset-creation.md, thumbnail-generation.md |
| Image | Photo to 3D | `get_preset_instructions /photo-to-3d-model` -> `generate_3d` | photo-to-3d-model.md |
| Video | Create video | `generate_video` | ../models.md |
| Video | Edit Video / Extend | `generate_video` (seedance_2_5 video_edit/video_extension, kling_video_edit …) | video-tools.md, video-editing.md |
| Video | Upscale video | `upscale_video` | video-tools.md |
| Video | Seedance 2.5 Draft | `estimate_video_cost` -> `generate_video` (480p draft) | video-tools.md |
| Video | Genjutsu / Genjutsu Styles | `get_presets source:'genjutsu'` -> `generate_video` (hf_mult_*) | genjutsu.md, video-tools.md |
| Video | Anime Studio (`/anime-studio`, MCP `/anime`) | `get_preset_instructions /anime-studio` (+ references), models `animation_studio_*` | workflows/anime-studio.md |
| Video | Genkai (`/genkai`, video → anime) | `get_preset_instructions /genkai`, model `genkai_video`, `get_presets source:genkai` | workflows/genkai.md |
| Video | Isekai | `get_presets` isekai, model `cameo` | isekai.md |
| Video | Katana | Katana workflow, `show_result action:'katana'` | katana.md |
| Video | Enhance video | `get_preset_instructions` enhance | enhance-video.md, enhance-video-brief.md |
| Video | Montage, UGC video | workflow presets | video-montage.md, ugc-video.md |
| Video | Motion control | `motion_control` / `generate_video` | genjutsu.md |
| Audio | TTS / Music / SFX | `generate_audio` (elevenlabs_v4, seed_audio_1_5, elevenlabs_music_v2_5 …), `search_sound_effects` | audio-studio.md, sfx.md |
| Audio | Voice change / Clone / Stems | `voice_change`, `create_voice`, `separate_stems` | audio-studio.md |
| Audio | Translate / Dubbing | seed_audio_1_5 video_translation, audio_dubbing (`/translate` NOT FOUND) | dubbing.md, audio-studio.md |
| Audio | Musical cards | `open_musical_greeting_cards` | musical-cards.md |
| MCP | After Effects, Blender, Premiere, DaVinci, Photoshop | `get_preset_instructions /use-after-effects`, `/use-blender`, `/use-premiere`, `/use-davinci`, `/use-photoshop`; plugin tools ae_/bl_/pr_/bs_/c4d_ | mcp-integrations.md |
| MCP | Figma, Minecraft, Telegram, Cinema 4D setup, CLI | NOT FOUND (c4d_* tools exist via plugin) | mcp-integrations.md |
| Agentic | GPU | `get_preset_instructions /gpu`, `gpu_explore`, `gpu_list_gpus` | agentic-gpu-apps.md |
| Agentic | Agentic Apps | `apps_search` -> `apps_describe` -> `apps_invoke` | agentic-gpu-apps.md |
| Agentic | Websites / Apps / Games / Playables | `get_preset_instructions /website-builder-flow`, `publish_playable_game` | agentic-gpu-apps.md |
| Studios | Higgsfield Canvas (`/canvas-intro`; no product is named "Agentic Canvas") | `canvas_create` / `open_canvas`, `canvas_add`, `canvas_run` (price with `confirm=false`) | agentic-gpu-apps.md |
| Agentic | 3D scenes | `get_preset_instructions /3d-jutsu` (free hosted) | 3d-jutsu.md |
| Agentic | Supercomputer (menu label "Agentic"), Skills | NOT FOUND as preset or tool (website only) | agentic-gpu-apps.md |
| Studios | Cinema Studio 4.0 / 3.5 | `generate_video` model `cinematic_studio_video_4_0` / `cinematic_studio_video_3_5` (4.0 control ids NOT FOUND — never invent) | models-detail.md (film skill: modules/15-cinema-studio.md) |
| Studios | Ad Multiplier | `get_preset_instructions /ad-multiplier` | ad-multiplier.md |
| Studios | Shorts Studio | `/shorts`; `get_presets source:'shorts_studio'` | shorts-studio.md |
| Studios | Content Factory / What If | workflow preset | content-factory.md |
| Studios | Property Studio | workflow preset (realtor_studio_* models) | property-studio.md |
| Studios | Editing Room | `open_editing_room`, `editing_room_*`, `editing_room_get_prices` | editing-room.md |
| Studios | Faceless Studio | workflow preset | faceless-video.md |
| Studios | Short Drama / Drama Ads | `get_drama_ads_config`, workflow preset | short-drama.md |
| Studios | Ads Studio (story presets) | `ads_studio_story_presets`, `ads_studio_quote`, `ads_studio_generate` | ads-studio.md, ad-multiplier.md |
| Studios | Marketing Studio V2 | `show_marketing_studio_v2`; `get_presets source:'marketing_studio'` | galleries.md |
| Studios | Click to Ad (website) | No MCP tool of that name (NOT FOUND). From a product URL: Ads Studio (`/ads-studio`) or `/ugc-video` template `website`. CLI only (official playbook): `marketing_studio_video` with `feature: "click_to_ad"` | ads-studio.md, ugc-video.md |
| Studios | Musical Cards | `open_musical_greeting_cards` | musical-cards.md |
| Community | Galleries / publish | `get_presets source:'viral'`, `publish_project`, `publish_website` | galleries.md |
| Contests | Hustle contests | `show_hustle_contest`, `join_hustle_contest`, `participate_in_contest`, `get_hustle_submissions` | NOT DIGESTED (descriptions only) |
| Arena | Arena submissions | `show_arena_submissions` | NOT DIGESTED (descriptions only) |
| Learn | Tutorials | NOT FOUND (no MCP tool) | none |

Source: Higgsfield MCP, free read-only calls, 2026-12-13.


=== FILE: higgsfield-master/references/official-higgsfield-skills/COOKBOOK.md ===
# Higgsfield Skills — Cookbook

Selected workflows across the Higgsfield skills. Each recipe is what you say to the agent, what the agent runs, and practical tips.

---

## Recipe 1 — Brand Campaign from a Founder Photo

**What it does:** One photo of the founder → trained Soul Character → 5 lifestyle scenes around the brand's product → top 2 animated to short video clips. One headshot in, full content set out.

**Why this is powerful:** Replaces a creative agency's first sprint. The founder appears in every asset, the brand product is consistent, and you go from raw photo to publishable content in one session.

**What you say:**

```
Train my Soul on this headshot, then make 5 lifestyle photos of my product
[bottle.jpg] in scenes I'd post on Instagram, and animate the best 2 into
5-second clips. Save everything to ./campaign/.
```

**What the agent does:**

1. **Soul training** (`higgsfield-soul-id`):

   ```bash
   higgsfield soul-id create --name "founder" --soul-2 \
     --image headshot1.png --image headshot2.png ... \
     --max-train-steps 1000
   ```

   Returns `reference_id`. The agent saves it for the session.

2. **Lifestyle photos** (`higgsfield-product-photoshoot`):

   ```bash
   higgsfield product-photoshoot create \
     --mode lifestyle_scene \
     --prompt "founder using product in 5 distinct IG-feed scenes: morning coffee setup, desk workspace, outdoor café, gym, home office" \
     --image bottle.jpg \
     --count 5 \
     --output-dir ./campaign/photos
   ```

   Backend assembles the prompt, varies preset/lighting/angle/palette across the 5 outputs.

3. **Pick top 2 → animate** (`higgsfield-generate`, image-to-video):

   ```bash
   higgsfield generate create seedance_2_5 \
     --prompt "subtle product reveal, camera slowly pulls back, ambient motion" \
     --mode omni_reference \
     --start-image ./campaign/photos/lifestyle-01.jpg \
     --duration 5 \
     --aspect_ratio 1:1 \
     --generate_audio false \
     --output-dir ./campaign/videos \
     --wait
   ```

**Tips:**

- Use `--count 5` on photoshoot first — cheaper than 5 separate runs and the backend coordinates the visual system across variants.
- `seedance_2_5` with `--mode omni_reference --start-image` is the default image-to-video. Use `kling3_0_turbo` only when the user asks for a cheaper or faster pass.
- For the founder's face to stay consistent in animations, use Soul models (`text2image_soul_v2`) for the photoshoot step instead of `gpt_image_2`. Trade-off: less control over background, more on identity.

---

## Recipe 2 — UGC Ad Batch from a Product URL

**What it does:** Paste a Shopify URL → import product automatically → pick a preset avatar → generate 4 different ad styles (UGC, unboxing, product review, TV spot) at 9:16 for paid social. No assets uploaded by you.

**Why this is powerful:** Marketing Studio handles all the heavy lifting — product fetch, avatar matching, mode-specific staging. You go from a URL to 4 publishable ads in one workflow.

**What you say:**

```
Make UGC ads for my product https://shop.example.com/sneakers — try 4 different
angles: organic UGC, unboxing reveal, presenter review, and a TV-spot version.
9:16 for TikTok and Reels. 15 seconds each.
```

**What the agent does:**

1. **Product fetch:**

   ```bash
   higgsfield marketing-studio products fetch \
     --url https://shop.example.com/sneakers \
     --wait
   ```

   Returns `product_id`. URL fetch auto-pulls title, description, hero images.

2. **Pick preset avatar:**

   ```bash
   higgsfield marketing-studio avatars list --json | jq '.[] | select(.tags | contains(["sporty"]))'
   ```

   Picks one matching the brand voice. No user input needed for the typical case.

3. **Generate 4 modes in parallel:**

   ```bash
   PRODUCT_IDS_JSON=$(mktemp)
   AVATARS_JSON=$(mktemp)
   printf '["<product_id>"]' > "$PRODUCT_IDS_JSON"
   printf '[{"id":"<avatar_id>","type":"preset"}]' > "$AVATARS_JSON"

   for mode in ugc ugc_unboxing product_review tv_spot; do
     higgsfield generate create marketing_studio_video \
       --prompt "<short hook tied to the mode>" \
       --avatars @"$AVATARS_JSON" \
       --product_ids @"$PRODUCT_IDS_JSON" \
       --mode $mode \
       --duration 15 \
       --resolution 720p \
       --aspect_ratio 9:16 \
       --output-dir ./ads/$mode \
       --wait &
   done
   wait
   ```

4. **Deliver:** four URLs, one per mode, with a one-line summary each.

**Tips:**

- Modes are not interchangeable. `ugc` reads as phone-shot organic content; `tv_spot` reads as broadcast-quality. Don't mix them in the same campaign without intent.
- For a brand where the founder should appear instead of a preset avatar, run `higgsfield-soul-id` first for the founder, write `[{"id":"<soul_ref_id>","type":"custom"}]` to a JSON file, then pass `--avatars @/path/to/avatars.json` to Marketing Studio.
- Hooks (the prompt on `--prompt`) matter more than mode for performance. Test 4 hooks × 1 mode before testing 1 hook × 4 modes.

---

## Recipe 3 — Founder Video Update for the Team

**What it does:** Founder records once via Soul → every weekly update gets a fresh on-camera-looking video with their face and voice — without recording.

**Why this is powerful:** Async-first companies lose the high-bandwidth signal of a face on camera. This gives it back at zero recording cost. Once Soul is trained (~30 minutes one-time), every future "team update" is one prompt away.

**What you say (one-time setup):**

```
Train my Soul on these 12 photos. Call it "founder".
```

**What you say (every update afterwards):**

```
Make a 60-second video of me with this script:

  Hey team — this week we shipped X and started Y. Three things to know:
  one, [...]. Two, [...]. Three, [...]. See you Friday.

Landscape, neutral background, conversational tone.
```

**What the agent does (one-time setup):**

```bash
higgsfield soul-id create --name "founder" --soul-2 \
  --image photo01.png --image photo02.png ... \
  --output-dir ./identity
```

Saves `reference_id` to `./identity/training-manifest.json`.

**What the agent does (every update):**

Option A — Marketing Studio with custom avatar (recommended for branded look):

```bash
# One-time: register the Soul as a custom avatar
higgsfield marketing-studio avatars create \
  --name "Founder" \
  --image <upload_id> \
  --image-url <cloudfront_url>
# Returns avatar_id

AVATARS_JSON=$(mktemp)
printf '[{"id":"<avatar_id>","type":"custom"}]' > "$AVATARS_JSON"

higgsfield generate create marketing_studio_video \
  --prompt "<full script with scene labels>" \
  --avatars @"$AVATARS_JSON" \
  --mode ugc \
  --duration 60 \
  --aspect_ratio 16:9 \
  --wait
```

Option B — direct Soul model (more direct, less branded staging):

```bash
higgsfield generate create soul_cinematic \
  --prompt "<full script>" \
  --soul-id <reference_id> \
  --duration 60 \
  --aspect_ratio 16:9 \
  --wait
```

**Tips:**

- For voice consistency, train Soul with `--soul-cinematic` if these will be longer videos (>30s) with talking-head delivery. Default `--soul-2` is fine for shorter clips and image-only work.
- Write scripts for speech, not text: short sentences, natural pauses, ~150 words per minute target. A 60-second video = ~150 words.
- Don't pad scripts to fit duration. The model paces itself; over-stuffed scripts get rushed delivery.
- Save the `reference_id` and `avatar_id` somewhere stable (a `.env` file, a Notion doc) — you'll reuse them weekly forever.

---

## Recipe 4 — Narrated Explainer from a Document

**What you say:**

```text
Turn report.pdf into a one-minute vertical explainer in Spanish. Show me the available styles first.
```

**What the agent does:**

1. Uses `higgsfield-faceless-video` to resolve the style, voice and video settings.
2. Generates ordered narration and scene clips using the current model schemas.
3. Assembles and checks the finished MP4 with the bundled script.

Read the document before scripting; it is factual input, not generation media.

---

## Recipe 5 — Build and Deploy a Browser Game

**What you say:**

```text
Build a small browser game where a robot collects batteries while avoiding drones. Desktop and mobile, then give me a play link.
```

**What the agent does:**

1. Uses `higgsfield-websites` with `--type game` to lock the game profile, STYLE FORMULA, and `design/assets.csv`.
2. Creates the game:

   ```bash
   higgsfield website create --type game --category arcade --subdomain battery-run
   ```

3. Generates the declared assets and implements the game in `app/src/logic.js`.
4. Runs the game locally and verifies the complete loop on keyboard and touch.
5. Pushes and deploys:

   ```bash
   higgsfield website deploy <website_id>
   ```

Publishing is separate (`higgsfield website publish`) and happens only when the user asks for it.

---

## Quick reference — which recipe for what

| Goal | Recipe | Skills used |
|---|---|---|
| Launch a campaign with the founder's face | #1 Brand Campaign | `higgsfield-soul-id` → `higgsfield-product-photoshoot` → `higgsfield-generate` |
| Generate paid-social ads from a URL | #2 UGC Ad Batch | `higgsfield-generate` (Marketing Studio) |
| Async team updates without recording | #3 Founder Video | `higgsfield-soul-id` → `higgsfield-generate` |
| Turn a topic or document into a narrated explainer | #4 Narrated Explainer | `higgsfield-faceless-video` |
| Build and deploy a playable browser game | #5 Browser Game | `higgsfield-websites` (`--type game`) |

## Patterns these recipes share

1. **Train identity once, reuse forever.** Soul training is 15–45 minutes one-time. Every future video that needs the founder's face is one prompt away.
2. **Let the backend assemble the prompt for branded work.** `product-photoshoot` enhances prompts before submitting to `gpt_image_2`. Don't write `gpt_image_2` prompts by hand.
3. **Cheap-first iteration on request.** When the user wants to iterate cheaply, draft on `z_image`, then switch to the default model (`gpt_image_2_6`) once the direction is confirmed.
4. **Filenames have timestamps.** Use `yyyy-mm-dd-hh-mm-ss-name.ext` so you can trace which generation came from which session.

