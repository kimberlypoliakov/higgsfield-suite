# מודול 09 — פרסומות וקמפיינים

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 9. מודול AD — פרסומות וקמפיינים

**החלף את שורת ה-Lighting ב-Style Header ל:**
```
Lighting: soft even daylight lit from the camera side, bright and clean. No contre-jour,
no shadow-side framing, no sunset, no golden hour.
```

**כללי פרסומת:**
- מבנה: 4–11 סצנות מוצר-בחיים + ביט מנצח/גאג + **פק-שוט** (סצנה 12).
- "matches input 100%" לכל נכס בכל סצנה; המוצר נבנה מצילום אמיתי.
- שימוש במוצר נדחס לג'אמפ-קאט תלת-שלבי (set → action → payoff), לא ריאל-טיים.
- אינטראקציית יד-מוצר מבוימת אנטומית (פתיחת פחית: "wrist-flick, sharp hiss, condensation mist; Adam's apple moves twice").
- **פק-שוט = סצנה מבוימת:** המוצר נכנס בפיזיקה (צונח, ננעץ) → הלוגו מורכב אות-אחר-אות מאלמנטים שננעלים ("text resolves only on locking") → אפקט אחד אחרי ההרכבה → טאגליין אחרון. קומפוזיציה בשלישים.
- Marketing Studio כשמתאים: UGC/Unboxing/Hyper Motion באפס-פרומפט (מוצר+אווטאר); Pro Try-On/TV Spot עם בריף מ-Claude. שגריר/אווטאר קבוע לכל הקמפיין. היום: `marketing_studio_v2_video` (סוגים: `ugc`, `hypermotion`, `2d_motion`, `mixed_media`, `product_link` מ-URL של מוצר, `ad_reference`, `app_video`) ו-`marketing_studio_v2_reference2video` (משחזר מודעה קיימת עם הדמות והמוצר שלך).
- **וריאנטים של מודעה מוכנה** (שפה, שוק, קאסט, מוצר אחר): `/ad-multiplier` (`workflows/ad-multiplier.md`). **UGC**: `/ugc-video`. **Ads Studio** (מודעות סטטיות/מטא ממותג): `/ads-studio`.
- **פק-שוטים מוכנים** (Marketing Studio presets): `crane-reveal`, `half-turn`, `product-spin`, `light-sweep`, `macro-glide`, `liquid-wrap`, `impact`, `whip-pan`, `topdown-dive`, `label-trace`, `texture-track` — דרך `get_presets` (`source: marketing_studio`). מצוין לאינסרטים; הביט הסיפורי נשאר בפרומפט מלא.
- לוגו לעולם לא מצויר ע"י מודל וידאו — מוחלף בתמונה (GPT Image 2.6 / Recraft V4.1 מקובץ הלוגו האמיתי) והתמונות מעגנות את הווידאו. שלמות הלוגו = מדד האיכות.
- קמפיין מלא: 5 מודעות = **5 תפקידים יצירתיים שונים** (לפני/אחרי · מצחיק · תרחיש בדיוני מסומן · מוביל-בעיה · פרימיום). הוק ב-3 שניות + CTA ברור. בלי טסטמוניאלס מפוברקים.

---
