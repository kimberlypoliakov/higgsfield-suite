#!/usr/bin/env python3
"""Build the Higgsfield Suite from one source of truth.

src/library/        single knowledge store (modules + references)
src/shared/         files copied into EVERY skill's references/
src/skills/<name>/  SKILL.md (+ optional extra files) per skill
src/agents/*.md     Claude Code subagents
MANIFEST below      which library paths each skill carries

Output: dist/higgsfield-suite/  (Claude Code plugin + marketplace)
Checks: every skill has frontmatter name == folder; every path a skill's
markdown mentions resolves inside that skill; no 'seedance_2_0' outside
allowed 'do not use' lines.
"""
import os, re, shutil, sys, json, glob

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
LIB = os.path.join(SRC, "library")
DIST = os.path.join(ROOT, "dist", "higgsfield-suite")
VERSION = open(os.path.join(SRC, "VERSION")).read().strip()

M = "modules/"
W = "references/higgsfield-2026-12/workflows/"
C = "references/courses/"
L = "references/lessons/"
O = "references/official-higgsfield-skills/"
S25 = "references/seedance-25/"
CAT = "references/higgsfield-2026-12/"
COMM = "references/community/"

RUN = [M + "06-generation-run-protocol.md", M + "07-diagnose-and-repair.md"]
CARDS = [M + "17-model-prompt-cards.md", CAT + "MODEL-GUIDE.md", CAT + "models.md", S25]

MANIFEST = {
    "higgsfield-master": [
        CAT + "MODEL-GUIDE.md", CAT + "SYSTEM-MAP.md", O + "COOKBOOK.md",
        COMM + "WHATS-NEW-2026-12.md", COMM + "creators-and-trends.md",
        COMM + "academy-catalog.md", COMM + "blog-digest.md", COMM + "generate-page.md",
    ],
    "higgsfield-prompt-engineer": CARDS + [
        COMM + "blog-digest.md", COMM + "creators-and-trends.md",
        M + "04-video-prompt-writing.md", M + "05-model-selection-and-parameters.md",
        "references/prompt-bank.md", W + "models-detail.md", S25,
        O + "higgsfield-generate/references/prompt-engineering.md",
        O + "higgsfield-generate/references/model-catalog.md",
        O + "higgsfield-generate/references/media-inputs.md",
        O + "higgsfield-generate/references/troubleshooting.md",
    ],
    "higgsfield-film": RUN + CARDS + [
        COMM + "blog-digest.md",
        M + "01-intake-and-script.md", M + "03-shotlist.md",
        M + "04-video-prompt-writing.md", M + "05-model-selection-and-parameters.md",
        M + "08-post-qa-delivery.md", M + "11-animation.md", M + "13-previz-3d.md",
        M + "15-cinema-studio.md", M + "16-field-notes.md",
        "references/prompt-bank.md", S25,
        W + "short-drama.md", W + "3d-jutsu.md", W + "models-detail.md",
        W + "enhance-video.md", W + "enhance-video-brief.md", W + "sfx.md",
        W + "dubbing.md", W + "video-montage.md",
        C + "santiago-cinematic.md", C + "blockbuster-4k.md",
        C + "cinematic-realism-4k.md", C + "direct-ai-fight-scenes.md",
        C + "seedance-25-ai-filmmaking.md", C + "ai-animated-short.md",
    ],
    "higgsfield-characters": RUN + [
        COMM + "blog-digest.md",
        M + "02-assets-characters-locations-products.md",
        W + "character-sheet.md", W + "monsters.md", W + "photo-to-3d-model.md",
        O + "higgsfield-soul-id/",
        ] + CARDS + [
    ],
    "higgsfield-image": RUN + CARDS + [
        W + "image-tools.md", W + "monsters.md", W + "photo-to-3d-model.md",
        W + "galleries.md",
        O + "higgsfield-generate/references/prompt-engineering.md",
        O + "higgsfield-generate/references/media-inputs.md",
    ],
    "higgsfield-marketing": RUN + CARDS + [
        M + "09-ads.md", M + "04-video-prompt-writing.md",
        W + "ugc-video.md", W + "ad-multiplier.md", W + "ads-studio.md",
        W + "product-photoshoot.md", W + "property-studio.md", W + "galleries.md",
        O + "COOKBOOK.md", O + "higgsfield-product-photoshoot/",
        O + "higgsfield-marketplace-cards/", O + "higgsfield-generate/",
        C + "cinematic-ad-e2e.md", C + "ai-ad-3-step.md", C + "brand-visuals-ai.md",
        C + "cinematic-car-commercial.md", C + "claude-higgsfield-ai-ad-agency.md",
    ],
    "higgsfield-brand-graphics": RUN + CARDS + [
        W + "brand-asset-creation.md", W + "thumbnail-generation.md",
        O + "higgsfield-brandkit/", O + "higgsfield-youtube-thumbnail/",
        C + "brand-visuals-ai.md",
    ],
    "higgsfield-shorts-social": RUN + CARDS + [
        M + "12-channel-faceless.md", W + "faceless-video.md", W + "shorts-studio.md",
        W + "content-factory.md", W + "musical-cards.md", W + "short-drama.md",
        O + "higgsfield-faceless-video/", O + "higgsfield-video-explainer/",
        C + "faceless-channel.md", C + "automate-faceless-niche.md",
    ],
    "higgsfield-vfx-edit": RUN + CARDS + [
        COMM + "blog-digest.md",
        M + "10-vfx-real-footage.md", M + "08-post-qa-delivery.md",
        W + "katana.md", W + "genjutsu.md", W + "isekai.md", W + "editing-room.md",
        W + "video-editing.md", W + "video-montage.md", W + "enhance-video.md",
        W + "enhance-video-brief.md", S25 + "editing.md", S25 + "long-video.md",
        S25 + "troubleshooting.md",
        C + "ai-vfx-real-footage.md", C + "mix-ai-real-footage.md",
    ],
    "higgsfield-audio": RUN + [
        M + "14-talk-dialogue.md", W + "sfx.md", W + "dubbing.md",
        W + "audio-studio.md", W + "musical-cards.md",
        ] + CARDS + [
    ],
    "higgsfield-agentic": RUN + [
        COMM + "academy-catalog.md",
        M + "13-previz-3d.md", W + "agentic-gpu-apps.md", W + "mcp-integrations.md",
        W + "3d-jutsu.md", W + "photo-to-3d-model.md", S25 + "white-model-storyboard.md",
    ],
    "higgsfield-updater": [
        CAT + "models.md", CAT + "MODEL-GUIDE.md", CAT + "SYSTEM-MAP.md",
        "references/CHANGELOG.md", "references/SOURCES.md", COMM,
    ],
}

SHARED = ["CORE-RULES.md", "CONTENT-TYPES.md", "SKILLS-MAP.md"]

# Paths allowed to be missing at build time (produced by research that may
# legitimately find nothing). Missing ones are reported, never silently dropped.
OPTIONAL_PREFIXES = (COMM, W + "image-tools.md", W + "isekai.md", W + "audio-studio.md",
                     W + "agentic-gpu-apps.md", W + "mcp-integrations.md",
                     W + "editing-room.md", W + "shorts-studio.md",
                     W + "content-factory.md", W + "musical-cards.md",
                     W + "property-studio.md", CAT + "SYSTEM-MAP.md")

HEADER_RE = re.compile(r"^> מודול של הסקיל higgsfield-master\..*$", re.M)
NEW_HEADER = ("> חלק מחבילת Higgsfield Suite. נתיבים (`references/...`, `modules/...`) "
              "יחסיים לתיקיית הסקיל שבו הקובץ נמצא. הפניה לסעיף או לקובץ שלא נמצא "
              "בסקיל הזה — ראי `references/SKILLS-MAP.md` (איזה סקיל מחזיק אותו).")

PATH_RE = re.compile(r"`((?:references|modules)/[^`\s*…]+?)`")


def copy_item(rel, dst_root, missing):
    src = os.path.join(LIB, rel)
    if not os.path.exists(src):
        missing.append(rel)
        return
    dst = os.path.join(dst_root, rel)
    if os.path.isdir(src):
        shutil.copytree(src, dst, dirs_exist_ok=True)
    else:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)


def fix_text(path):
    if not path.endswith(".md"):
        return
    t = open(path, encoding="utf-8").read()
    t2 = HEADER_RE.sub(NEW_HEADER, t)
    if t2 != t:
        open(path, "w", encoding="utf-8").write(t2)


def check_skill(name, root, problems):
    sk = open(os.path.join(root, "SKILL.md"), encoding="utf-8").read()
    m = re.match(r"---\nname: ([a-z0-9-]+)\n", sk)
    if not m or m.group(1) != name:
        problems.append(f"{name}: frontmatter name mismatch")
    if not re.search(r"\ndescription: ", sk.split("\n---", 1)[0]):
        problems.append(f"{name}: no description")
    for md in glob.glob(os.path.join(root, "**", "*.md"), recursive=True):
        rel_md = os.path.relpath(md, root)
        if "/lessons/" in rel_md or "official-higgsfield-skills/" in rel_md:
            continue  # verbatim upstream material: its own internal paths
        text = open(md, encoding="utf-8").read()
        for p in set(PATH_RE.findall(text)):
            p = p.rstrip(".,:;)")
            if "<" in p or p.endswith("/..."):
                continue
            target = os.path.join(root, p)
            if not (os.path.exists(target) or glob.glob(target)):
                problems.append(f"{name}: {rel_md} -> missing `{p}`")
        for line in text.splitlines():
            if re.search(r"seedance[ _]2[._]0", line, re.I) and not re.search(
                    r"(migration|not used|אין|לא |NOT USED|never|Never|לא בשימוש|נעול|צולם|CHANGELOG|obsolete|2\.0 →|במקום)", line):
                problems.append(f"{name}: {rel_md}: Seedance 2.0 mention: {line.strip()[:90]}")


def main():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    problems, report = [], {}
    for name, items in MANIFEST.items():
        root = os.path.join(DIST, "skills", name)
        os.makedirs(root)
        shutil.copytree(os.path.join(SRC, "skills", name), root, dirs_exist_ok=True)
        missing = []
        for rel in items:
            copy_item(rel, root, missing)
        for f in SHARED:
            shutil.copy2(os.path.join(SRC, "shared", f), os.path.join(root, "references", f)) \
                if os.path.isdir(os.path.join(root, "references")) else (
                os.makedirs(os.path.join(root, "references")),
                shutil.copy2(os.path.join(SRC, "shared", f), os.path.join(root, "references", f)))
        for dp, _, fs in os.walk(root):
            for f in fs:
                fix_text(os.path.join(dp, f))
        for rel in missing:
            (report.setdefault("optional_missing", []) if rel.startswith(OPTIONAL_PREFIXES)
             else problems).append(f"{name}: manifest path missing: {rel}")
        check_skill(name, root, problems)
    # agents
    os.makedirs(os.path.join(DIST, "agents"))
    for a in sorted(glob.glob(os.path.join(SRC, "agents", "*.md"))):
        shutil.copy2(a, os.path.join(DIST, "agents"))
    # plugin manifests
    os.makedirs(os.path.join(DIST, ".claude-plugin"))
    plugin = {
        "name": "higgsfield-suite",
        "version": VERSION,
        "description": "Higgsfield production system: an orchestrator skill that routes every "
                       "request to 11 specialist skills and agents (film, characters, image, "
                       "marketing/UGC, brand graphics, shorts/social, VFX/edit, audio, agentic, "
                       "prompt engineering, weekly updater). Never generates without approval.",
        "author": {"name": "Higgsfield Suite"},
        "keywords": ["higgsfield", "video", "image", "ugc", "ads", "film", "prompts"],
    }
    json.dump(plugin, open(os.path.join(DIST, ".claude-plugin", "plugin.json"), "w"), indent=2)
    # repo-root marketplace so `/plugin marketplace add <owner>/<repo>` installs dist/
    os.makedirs(os.path.join(ROOT, ".claude-plugin"), exist_ok=True)
    json.dump({"name": "higgsfield-suite", "owner": {"name": "Higgsfield Suite"},
               "plugins": [{"name": "higgsfield-suite", "source": "./dist/higgsfield-suite",
                            "description": plugin["description"], "version": VERSION}]},
              open(os.path.join(ROOT, ".claude-plugin", "marketplace.json"), "w"), indent=2)
    lj = os.path.join(ROOT, "learnings", "LEARNINGS.md")
    if not os.path.exists(lj):
        os.makedirs(os.path.dirname(lj), exist_ok=True)
        shutil.copy2(os.path.join(SRC, "docs", "LEARNINGS-template.md"), lj)
    for f in ("README.md",):
        p = os.path.join(SRC, f)
        if os.path.exists(p):
            shutil.copy2(p, DIST)
    print(json.dumps({"version": VERSION, "skills": list(MANIFEST),
                      "agents": len(glob.glob(os.path.join(DIST, 'agents', '*.md'))),
                      **report}, ensure_ascii=False, indent=1))
    if problems:
        print("\nPROBLEMS (%d):" % len(problems))
        print("\n".join(problems))
        sys.exit(1)
    print("BUILD OK")


if __name__ == "__main__":
    main()
