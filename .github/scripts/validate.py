"""Repository checks: manifests parse, versions agree, skills follow the Agent Skills format."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
PORTABLE_KEYS = {"name", "description", "license", "compatibility", "metadata"}
MANIFESTS = [".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
             ".cursor-plugin/plugin.json", ".codex-plugin/plugin.json"]

errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        return {}, text
    fields = {}
    for line in match.group(1).splitlines():
        if line.strip():
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields, match.group(2)


version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
data = {}
for rel in MANIFESTS:
    try:
        data[rel] = json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        fail(f"{rel}: invalid JSON ({exc})")

versions = {
    ".claude-plugin/plugin.json": data.get(".claude-plugin/plugin.json", {}).get("version"),
    ".claude-plugin/marketplace.json": (data.get(".claude-plugin/marketplace.json", {}).get("plugins") or [{}])[0].get("version"),
    ".cursor-plugin/plugin.json": data.get(".cursor-plugin/plugin.json", {}).get("version"),
    ".codex-plugin/plugin.json": data.get(".codex-plugin/plugin.json", {}).get("version"),
}
for rel, value in versions.items():
    if value != version:
        fail(f"{rel}: version {value!r} does not match VERSION {version!r}")

skill_dirs = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
cursor_skills = sorted(data.get(".cursor-plugin/plugin.json", {}).get("skills", []))
if cursor_skills != sorted(f"./skills/{p.name}" for p in skill_dirs):
    fail(".cursor-plugin/plugin.json: skills list does not match the skills/ folders")

for folder in skill_dirs:
    skill = folder / "SKILL.md"
    if not skill.exists():
        fail(f"{folder.name}: missing SKILL.md")
        continue
    fields, body = frontmatter(skill.read_text(encoding="utf-8"))
    if set(fields) - PORTABLE_KEYS:
        fail(f"{folder.name}: non-portable frontmatter keys {sorted(set(fields) - PORTABLE_KEYS)}")
    name = fields.get("name", "")
    if name != folder.name or not NAME_RE.match(name) or len(name) > 64:
        fail(f"{folder.name}: name {name!r} must equal the folder name in kebab-case")
    if not 1 <= len(fields.get("description", "")) <= 1024:
        fail(f"{folder.name}: description must be 1-1024 characters")
    if len(body.splitlines()) >= 500:
        fail(f"{folder.name}: SKILL.md body must stay under 500 lines")
    for ref in re.findall(r"`?(references/[A-Za-z0-9_./-]+\.md)`?", body):
        if not (folder / ref).exists():
            fail(f"{folder.name}: referenced file {ref} does not exist")

for path in ROOT.rglob("*"):
    if ".git" in path.parts or not path.is_file() or path.suffix not in {".md", ".json"}:
        continue
    if re.search("[\u0400-\u04FF]", path.read_text(encoding="utf-8", errors="ignore")):
        fail(f"{path.relative_to(ROOT)}: contains Cyrillic text; this repository is English-only")

if errors:
    print("\n".join(f"error: {e}" for e in errors))
    sys.exit(1)
print(f"OK: version {version}, {len(skill_dirs)} skills")
