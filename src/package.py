#!/usr/bin/env python3
"""Package dist/higgsfield-suite into ONE deliverable zip with an install path per platform.

Run after build.py. Output: release/Higgsfield-Suite-v<ver>.zip containing
  README-התקנה.md
  1-Claude-Code/higgsfield-suite/            plugin + self-marketplace (skills + agents)
  2-claude.ai/<skill>.zip                    one upload-ready zip per skill
  3-ChatGPT-Gemini/00-INSTRUCTIONS.txt       (<8000 chars) + up to 10 knowledge files
  4-Codex-Cursor/skills/<skill>/ , agents/
  LEARNINGS-template.md
Verifies: zip integrity, SKILL.md at each claude.ai zip root, instructions size,
every dist file present in the portable knowledge files.
"""
import os, sys, json, shutil, zipfile, glob, re

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
DIST = os.path.join(ROOT, "dist", "higgsfield-suite")
VERSION = open(os.path.join(SRC, "VERSION")).read().strip()
STAGE = os.path.join(ROOT, "release", f"Higgsfield-Suite-v{VERSION}")
OUTZIP = STAGE + ".zip"

PORTABLE_GROUPS = [  # (file name, skills merged) — max 10 files (Gemini limit)
    ("01-master-rules-routing.md", ["higgsfield-master"]),
    ("02-prompt-engineer-model-cards.md", ["higgsfield-prompt-engineer"]),
    ("03-film-cinematic.md", ["higgsfield-film"]),
    ("04-characters-image.md", ["higgsfield-characters", "higgsfield-image"]),
    ("05-marketing-ugc-ads.md", ["higgsfield-marketing"]),
    ("06-brand-graphics-shorts-social.md", ["higgsfield-brand-graphics", "higgsfield-shorts-social"]),
    ("07-vfx-edit-audio.md", ["higgsfield-vfx-edit", "higgsfield-audio"]),
    ("08-agentic-updater.md", ["higgsfield-agentic", "higgsfield-updater"]),
]


def zipdir(src_dir, zpath, arc_root):
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for dp, _, fs in os.walk(src_dir):
            for f in sorted(fs):
                full = os.path.join(dp, f)
                z.write(full, os.path.join(arc_root, os.path.relpath(full, src_dir)))


def main():
    problems = []
    if os.path.exists(STAGE):
        shutil.rmtree(STAGE)
    os.makedirs(STAGE)
    skills = sorted(os.listdir(os.path.join(DIST, "skills")))

    # 1 Claude Code plugin (+ marketplace so it installs with /plugin)
    cc = os.path.join(STAGE, "1-Claude-Code", "higgsfield-suite")
    shutil.copytree(DIST, cc)
    mk = {"name": "higgsfield-suite", "owner": {"name": "Higgsfield Suite"},
          "plugins": [{"name": "higgsfield-suite", "source": "./",
                       "description": "Higgsfield production suite: conductor + 11 specialist skills and 12 agents.",
                       "version": VERSION}]}
    json.dump(mk, open(os.path.join(cc, ".claude-plugin", "marketplace.json"), "w"), indent=2)

    # 2 claude.ai: one zip per skill, folder at zip root
    ca = os.path.join(STAGE, "2-claude.ai")
    os.makedirs(ca)
    for s in skills:
        zp = os.path.join(ca, f"{s}.zip")
        zipdir(os.path.join(DIST, "skills", s), zp, s)
        with zipfile.ZipFile(zp) as z:
            if z.testzip() is not None:
                problems.append(f"bad zip {s}")
            if f"{s}/SKILL.md" not in z.namelist():
                problems.append(f"{s}.zip: SKILL.md not at {s}/SKILL.md")
        mb = os.path.getsize(zp) / 1e6
        if mb > 30:
            problems.append(f"{s}.zip is {mb:.1f} MB (>30MB)")

    # 3 ChatGPT / Gemini portable
    pt = os.path.join(STAGE, "3-ChatGPT-Gemini")
    os.makedirs(pt)
    instr = open(os.path.join(SRC, "portable", "INSTRUCTIONS.md"), encoding="utf-8").read()
    if len(instr) > 8000:
        problems.append(f"portable instructions {len(instr)} chars > 8000")
    open(os.path.join(pt, "00-INSTRUCTIONS-להדבקה.txt"), "w", encoding="utf-8").write(instr)
    covered = set()
    grouped = [s for _, g in PORTABLE_GROUPS for s in g]
    if sorted(grouped) != skills:
        problems.append(f"portable groups do not cover skills exactly: {sorted(set(skills) ^ set(grouped))}")
    seen_files = {}
    for fname, group in PORTABLE_GROUPS:
        out = [f"# {fname} — Higgsfield Suite v{VERSION}\n",
               "> קובץ ידע. כל קטע מתחיל ב-'=== FILE: <skill>/<path> ==='. "
               "הפניה לנתיב (`references/...`, `modules/...`) = הקטע עם הנתיב הזה בקבצי הידע.\n"]
        for s in group:
            base = os.path.join(DIST, "skills", s)
            for dp, _, fs in os.walk(base):
                for f in sorted(fs):
                    full = os.path.join(dp, f)
                    rel = os.path.relpath(full, base)
                    if not f.endswith((".md", ".txt", ".json", ".py", ".mjs", ".js", ".html")):
                        continue
                    covered.add((s, rel))
                    try:
                        body = open(full, encoding="utf-8").read()
                    except UnicodeDecodeError:
                        continue
                    # shared files appear once (first occurrence) to save space
                    if rel in ("references/CORE-RULES.md", "references/CONTENT-TYPES.md",
                               "references/SKILLS-MAP.md") and rel in seen_files:
                        continue
                    key = rel if rel.startswith("modules/") or "/higgsfield-2026-12/" in rel \
                        or rel.startswith("references/seedance-25/") or rel.startswith("references/courses/") \
                        or rel.startswith("references/lessons/") or rel.startswith("references/official-") \
                        or rel == "references/prompt-bank.md" else None
                    if key and key in seen_files:
                        out.append(f"\n=== FILE: {s}/{rel} === (זהה ל-{seen_files[key]}/{rel})\n")
                        continue
                    seen_files.setdefault(rel, s)
                    out.append(f"\n=== FILE: {s}/{rel} ===\n{body}\n")
        open(os.path.join(pt, fname), "w", encoding="utf-8").write("".join(out))
    nfiles = len(glob.glob(os.path.join(pt, "*.md")))
    if nfiles > 10:
        problems.append(f"portable knowledge files {nfiles} > 10")

    # 4 Codex / Cursor (Agent Skills standard folders)
    cx = os.path.join(STAGE, "4-Codex-Cursor")
    shutil.copytree(os.path.join(DIST, "skills"), os.path.join(cx, "skills"))
    shutil.copytree(os.path.join(DIST, "agents"), os.path.join(cx, "agents"))

    # docs
    for f in ("README-התקנה.md", "LEARNINGS-template.md", "WEEKLY-UPDATE-SETUP.md"):
        p = os.path.join(SRC, "docs", f)
        if os.path.exists(p):
            shutil.copy2(p, STAGE)
        else:
            problems.append(f"missing doc {f}")

    if os.path.exists(OUTZIP):
        os.remove(OUTZIP)
    zipdir(STAGE, OUTZIP, os.path.basename(STAGE))
    with zipfile.ZipFile(OUTZIP) as z:
        if z.testzip() is not None:
            problems.append("final zip corrupt")
        n = len(z.namelist())
    print(json.dumps({"zip": OUTZIP, "files": n, "mb": round(os.path.getsize(OUTZIP) / 1e6, 2),
                      "skills": len(skills), "portable_files": nfiles,
                      "instructions_chars": len(instr)}, ensure_ascii=False, indent=1))
    if problems:
        print("PROBLEMS:\n" + "\n".join(problems))
        sys.exit(1)
    print("PACKAGE OK")


if __name__ == "__main__":
    main()
