# מודול 13 — פריוויז תלת-ממדי (3D Jutsu)

> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).

## 14. מודול PREVIZ — 3D Jutsu (חדש)

כשהגיאוגרפיה קריטית (מרדף, קרב, פינאלה עם הרבה כניסות/יציאות, או זוויות רבות על אותו חלל):
1. טען `/3d-jutsu` (`workflows/3d-jutsu.md`). בנייה ועריכה ורינדור — **חינם**; רק ג'נרציית AI מהרינדור עולה קרדיטים.
2. בנה בלוק-אאוט בסקייל מטרים: מצלמת המסירה (`CAM_main`) + אור key + fill. שמות לפי תפקיד (`HERO_`, `ENV_`).
3. רנדר פריים EEVEE קטן מכל סט-אפ → הוא ה-`@scheme` (מחליף את הסכמה המצוירת של 7.4) או `start_image` לשוט.
4. `scene_builder_3d_generate_video` = Seedance 2.5 עם הרינדור כפריים פתיחה — "white-model → live action" (`seedance-25/white-model-storyboard.md`: להחליף כל מודל לבן ולאסור חומר לבן ומדריכי viewport).
5. זוויות חדשות של לוקיישן מצולם: `/3d-jutsu/references/location-new-angles`.
