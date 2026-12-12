# Builds 09_Claude_Skills in the vault: one note per installed skill, sorted by area, plus a Skills MOC.
# usage: python -I skills_catalog.py <vault_dir>
import os, re, sys, glob

VAULT = sys.argv[1]
HOME = os.path.expanduser("~")
ROOT = os.path.join(VAULT, "09_Claude_Skills")

SOURCES = [  # (glob, source label)
    (os.path.join(HOME, ".claude", "skills", "*", "SKILL.md"), "My skill"),
    (os.path.join(HOME, ".claude", "skills", "synced", "*", "*", "SKILL.md"), "Claude.ai skill (synced)"),
    (os.path.join(HOME, ".claude", "plugins", "cache", "blender-agent-skills", "blender-agent-skills", "*", "skills", "*", "SKILL.md"), "Plugin: blender-agent-skills"),
    (os.path.join(HOME, ".claude", "plugins", "cache", "claude-video", "*", "*", "skills", "*", "SKILL.md"), "Plugin: watch"),
    (os.path.join(HOME, ".claude", "plugins", "cache", "heydamir", "unslop", "*", "skills", "*", "SKILL.md"), "Plugin: unslop"),
    (os.path.join(HOME, ".claude", "plugins", "cache", "ponytail", "ponytail", "*", "skills", "*", "SKILL.md"), "Plugin: ponytail"),
    (os.path.join(HOME, ".claude", "plugins", "cache", "awesome-gamedev-agent-skills", "other-engines", "*", "skills", "other-engines", "*", "SKILL.md"), "Plugin: other-engines (gamedev-skills)"),
]

AREAS = [  # folder, emoji, blurb, members
    ("World Building", "🌍", "terrain, biomes, scatter, sky, weather",
     ["roblox-biome-zones", "blender-environment-kits", "blender-geometry-nodes", "blender-time-of-day", "blender-weather-fx", "blender-lighting-lookdev"]),
    ("Modeling & Characters", "🧱", "props, creatures, sculpt, retopo, rigging, clothes, hair, faces",
     ["roblox-character-modeling", "blender-creature", "roblox-weapon-modeling", "roblox-r6-rig-blender", "blender-hardsurface-modeling", "blender-sculpting", "blender-retopology-uv", "blender-character-rigging", "blender-clothing",
      "blender-hair-grooming", "blender-facial-shapekeys", "scenario-3d"]),
    ("Animation", "🎞️", "keyframes, mocap, physics",
     ["janim", "roblox-vfx-animation", "blender-animation", "scenario-roblox-animation", "scenario-video-to-motion", "blender-simulation"]),
    ("Materials & Rendering", "🎨", "PBR, texturing, baking, toon look, renders",
     ["blender-pbr-materials", "blender-texturing", "blender-texture-baking", "blender-stylized-npr", "blender-rendering"]),
    ("Export & Pipeline", "📦", "export to Roblox/engines, budgets, QA, scene setup, automation",
     ["blender-export-pipelines", "blender-game-optimization", "blender-asset-qa", "blender-scene-setup", "blender-pipeline-automation",
      "blender-addon-development", "blender-core", "blender-workflow-recipes", "scenario-blender"]),
    ("Video Editing & YouTube", "🎬", "cutting footage, scripts, titles, SEO, Shorts, channel growth",
     ["watch", "yt-edit", "yt-shorts", "yt-chapters", "blender-video-editing", "yt-script", "yt-package", "yt-seo", "yt-plan", "yt-retention", "yt-viral", "yt-audit", "yt-comment"]),
    ("Roblox Game Code", "🎮", "Luau, saving, remotes, UI, characters, physics, Studio workflow, simulator economy (+ Bevy/Pygame/LOVE/Defold)",
     ["roblox-luau", "roblox-datastores", "roblox-networking", "roblox-ui", "roblox-characters", "roblox-physics", "roblox-studio-workflow", "roblox-simulator-economy", "bevy-ecs", "pygame-core", "love2d-core", "defold-core"]),
    ("Design & UI", "🖌️", "web/app screens that don't look AI-made",
     ["unslop"]),
    ("Documents & Research", "📄", "learn from videos/podcasts, Word, PDF, slides, spreadsheets, Google, research",
     ["learn", "docx", "pdf", "pptx", "xlsx", "docs", "google-workspace", "deep-research", "morning"]),
    ("Computer & Browser", "🖥️", "Claude driving the browser or the computer",
     ["chrome-browser", "built-in-browser", "computer-use"]),
    ("Coding & Claude Setup", "⚙️", "lean coding, reviews, making new skills, memory",
     ["ponytail", "ponytail-review", "ponytail-audit", "ponytail-debt", "ponytail-gain", "ponytail-help", "skill-creator", "import-memory"]),
]


def frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    fm = m.group(1) if m else ""
    out, key = {}, None
    for line in fm.splitlines():
        km = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if km and not line.startswith(" "):
            key, val = km.group(1), km.group(2).strip()
            out[key] = "" if val in (">", "|", ">-", "|-") else val.strip("'\"")
        elif key and line.strip():
            out[key] = (out[key] + " " + line.strip()).strip()
    return out


skills = {}
for pat, src in SOURCES:
    for p in sorted(glob.glob(pat)):
        fm = frontmatter(open(p, encoding="utf-8", errors="replace").read())
        name = fm.get("name") or os.path.basename(os.path.dirname(p))
        skills.setdefault(name, (fm.get("description", "").strip(), src, p))

placed = set()
moc = ["# 🧠 Skills MOC", "Every skill Claude has on this PC, sorted by area. One note per skill: what it does, how to ask for it, where its file is.", "",
       "**How to use a skill:** just ask for the job in plain words (\"cut the dead air from this transcript\") or type `/skill-name` in Claude Code. Claude loads the matching skill itself.", ""]
for folder, emo, blurb, members in AREAS:
    os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
    moc.append(f"## {emo} {folder}")
    moc.append(f"*{blurb}*")
    for n in members:
        if n not in skills:
            moc.append(f"- {n} (not installed)")
            continue
        desc, src, path = skills[n]
        placed.add(n)
        short = re.split(r"(?<=[.!?])\s", desc, 1)[0]
        moc.append(f"- [[{n}]]: {short}")
        pre = {"Plugin: blender-agent-skills": "blender-agent-skills:", "Plugin: ponytail": "ponytail:", "Plugin: watch": "watch:", "Plugin: unslop": "unslop:", "Claude.ai skill (synced)": "anthropic-skills:"}.get(src, "")
        slash = "/" + pre + n
        url = "file:///" + path.replace("\\", "/").replace(" ", "%20")
        note = [
            "---",
            f"area: {folder}",
            f"source: \"{src}\"",
            f"slash: \"{slash}\"",
            "tags: [claude-skill]",
            "---",
            f"# {n}",
            f"**Area:** [[Skills MOC#{emo} {folder}|{folder}]] · **Source:** {src}",
            "",
            "## What it does",
            desc or "(no description in the file)",
            "",
            "## How to use it",
            f"- Ask for the job in plain words, or type `{slash}` in Claude Code.",
            "",
            "## File",
            f"[Open SKILL.md]({url})",
            f"`{path}`",
            "",
            "## My notes",
            "- ",
            "",
            "Back to [[Skills MOC]]",
        ]
        open(os.path.join(ROOT, folder, f"{n}.md"), "w", encoding="utf-8").write("\n".join(note) + "\n")
    moc.append("")

left = sorted(set(skills) - placed)
moc += ["## ➕ Built into Claude Code (no file)",
        "`/code-review`, `/simplify`, `/security-review`, `/loop`, `/schedule`, `/run`, `/init`, `/fewer-permission-prompts`, `/update-config`, `/keybindings-help`, `/plugin-authoring`, `/dataviz`, `/claude-api`. They come with Claude Code and update with it.", "",
        "## 📌 Where skill files live",
        "- **My skills:** `C:\\Users\\mnaas\\.claude\\skills\\<name>\\SKILL.md` (safe to edit)",
        "- **Synced from Claude.ai:** `...\\.claude\\skills\\synced\\...` (managed by Claude.ai, don't edit)",
        "- **Plugins** (Blender pack, Ponytail): `...\\.claude\\plugins\\cache\\...` (an update overwrites edits)",
        "", "## ✨ Adding a new skill",
        "1. Ask Claude: \"make a skill for X\" (uses [[skill-creator]]). It goes in `.claude\\skills\\`.",
        "2. Ask Claude to add its note here, or use the `Skill` template in `99_Templates`.",
        "3. Put it under the right area above.", ""]
if left:
    moc += ["## ❓ Unsorted", *[f"- {n}" for n in left], ""]
moc.append("Back to [[Home]]")
open(os.path.join(ROOT, "Skills MOC.md"), "w", encoding="utf-8").write("\n".join(moc) + "\n")
print(len(placed), "skill notes;", "unsorted:", left)
assert not left, left
