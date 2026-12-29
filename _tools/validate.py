#!/usr/bin/env python3
"""Validate game-mechanics-vocab-skills structure, entries, links, and hygiene."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_DIR = os.path.join(ROOT, "game-mechanics-vocab")
REF_DIR = os.path.join(SKILL_DIR, "references")

MODULES = [
    "time-and-action-structure.md",
    "space-and-position.md",
    "action-resolution.md",
    "chance-and-risk.md",
    "resource-management.md",
    "progression-and-capability.md",
    "information-and-hidden-state.md",
    "interaction-and-exchange.md",
    "puzzle-and-pattern.md",
    "narrative-and-choice.md",
]

REQUIRED_FIELDS = [
    "- **Say this to an AI:**",
    "- **Apply:**",
    "- **Check:**",
    "- **Distinguish:**",
    "- **Related examples:**",
]

fails = []


def fail(msg):
    fails.append(msg)
    print(f"FAIL: {msg}")


def slugify(heading):
    # GitHub-style heading anchor slug
    s = heading.strip().lower()
    s = s.replace("`", "")
    s = re.sub(r"[^a-z0-9 -]", "", s)
    s = s.replace(" ", "-")
    s = re.sub(r"-+", "-", s)
    return s.strip("-")


def read_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


# 1. Check required files exist
for rel in ["README.md", "game-mechanics-vocab/SKILL.md", "game-mechanics-vocab/references/sources.md"]:
    p = os.path.join(ROOT, rel)
    if not os.path.isfile(p):
        fail(f"Missing required file: {rel}")

# 2. Check SKILL.md frontmatter
skill_path = os.path.join(SKILL_DIR, "SKILL.md")
skill_text = read_text(skill_path)
if not skill_text.startswith("---\n"):
    fail("SKILL.md missing YAML frontmatter start")
fm_match = re.match(r"^---\n(.*?)\n---\n", skill_text, re.DOTALL)
if not fm_match:
    fail("SKILL.md missing YAML frontmatter closing ---")
else:
    fm = fm_match.group(1)
    if "name: game-mechanics-vocab" not in fm:
        fail("SKILL.md frontmatter missing 'name: game-mechanics-vocab'")
    if "description:" not in fm:
        fail("SKILL.md frontmatter missing 'description:'")

# 3. Check README required sections
readme_text = read_text(os.path.join(ROOT, "README.md"))
for sec in ["## Use", "## Install", "## Attribution", "## Licensing"]:
    if sec not in readme_text:
        fail(f"README.md missing section: {sec}")

# 4. Collect headings/anchors across all markdown files and validate module entries
anchors_by_file = {}
total_terms = 0
per_module_counts = {}

all_md_files = []
for dirpath, _, filenames in os.walk(ROOT):
    if ".git" in dirpath.split(os.sep):
        continue
    for fn in sorted(filenames):
        if fn.endswith(".md"):
            all_md_files.append(os.path.join(dirpath, fn))

for md_path in all_md_files:
    text = read_text(md_path)
    # Check forbidden legacy username
    if ("master" + "jaso") in text.lower():
        fail(f"Forbidden legacy GitHub username found in {os.path.relpath(md_path, ROOT)}")
    anchors = set()
    for line in text.splitlines():
        m = re.match(r"^#{1,6}\s+(.+)$", line)
        if m:
            anchors.add(slugify(m.group(1)))
    anchors_by_file[os.path.abspath(md_path)] = anchors

for mod in MODULES:
    p = os.path.join(REF_DIR, mod)
    if not os.path.isfile(p):
        fail(f"Missing module file: {mod}")
        continue
    text = read_text(p)
    parts = re.split(r"(?m)^###\s+", text)
    entries = parts[1:]
    per_module_counts[mod] = len(entries)
    total_terms += len(entries)
    if len(entries) < 5:
        fail(f"{mod} has too few entries ({len(entries)})")
    seen_titles = set()
    for raw in entries:
        lines = raw.splitlines()
        title = lines[0].strip()
        if title.lower() in seen_titles:
            fail(f"Duplicate term '{title}' in {mod}")
        seen_titles.add(title.lower())
        fields = [line for line in lines if line.startswith("- **")]
        if not lines[1:2] == [""] or not lines[2:3] or not lines[2].strip() or lines[2].startswith("- "):
            fail(f"{mod} -> '{title}' needs a separate definition")
        if len(fields) != len(REQUIRED_FIELDS) or any(
            not line.startswith(label + " ") or not line[len(label):].strip()
            for label, line in zip(REQUIRED_FIELDS, fields)
        ):
            fail(f"{mod} -> '{title}' expected each field once, in order, with content")
        for line in fields:
            if not line.startswith("- **Related examples:**"):
                continue
            cards = line.partition("** ")[2].removesuffix(".").split(", ")
            for card in cards:
                match = re.fullmatch(
                    r"\[Mixer #(\d{3})\]\(https://davidnorman\.dev/game-mixer/cards/\1\.png\)", card
                )
                if not match or not 1 <= int(match[1]) <= 500:
                    fail(f"{mod} -> '{title}' invalid Mixer card: {card}")


# 5. Validate all relative markdown links and anchors
link_re = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
for md_path in all_md_files:
    text = read_text(md_path)
    rel_src = os.path.relpath(md_path, ROOT)
    for _, target in link_re.findall(text):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if "#" in target:
            file_part, anchor_part = target.split("#", 1)
        else:
            file_part, anchor_part = target, None
        target_path = os.path.abspath(
            os.path.join(os.path.dirname(md_path), file_part) if file_part else md_path
        )
        if not os.path.exists(target_path):
            fail(f"Broken relative link in {rel_src}: {target}")
            continue
        if anchor_part and target_path in anchors_by_file:
            if anchor_part not in anchors_by_file[target_path]:
                fail(f"Broken anchor in {rel_src}: {target} (available sample: {sorted(anchors_by_file[target_path])[:5]})")

# 6. Verify README and sources.md term count matches actual total_terms
if f"{total_terms} terms" not in readme_text:
    fail(f"README.md does not state '{total_terms} terms'")
sources_text = read_text(os.path.join(REF_DIR, "sources.md"))
if f"{total_terms} terms" not in sources_text:
    fail(f"sources.md does not state '{total_terms} terms'")

for mod, count in per_module_counts.items():
    if f"]({mod}) ({count} terms)" not in sources_text:
        fail(f"sources.md should list {count} terms for {mod}")
    if f"](references/{mod})" not in skill_text:
        fail(f"SKILL.md missing route to {mod}")

print(f"Modules checked: {len(MODULES)}")
for m, c in per_module_counts.items():
    print(f"  {m}: {c} terms")
print(f"Total terms: {total_terms}")
print(f"Markdown files checked: {len(all_md_files)}")
print("RESULT:", f"FAIL ({len(fails)})" if fails else "OK")
sys.exit(1 if fails else 0)
