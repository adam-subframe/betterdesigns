"""Check every plugin before pushing. Standard library only."""
import json, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
errors = []
owners = {}
for folder in sorted((root / "plugins").iterdir()):
    if not folder.is_dir():
        continue
    name = folder.name
    meta = json.loads((folder / ".claude-plugin/plugin.json").read_text())
    if meta["name"] != name:
        errors.append(f"{name}: plugin.json name is {meta['name']}")
    if len(meta["description"]) > 500:
        errors.append(f"{name}: description is over 500 characters")
    for needed in ("README.md", "LICENSE", ".mcp.json", meta["icon"]):
        if not (folder / needed).is_file():
            errors.append(f"{name}: {needed} is missing")
    json.loads((folder / ".mcp.json").read_text())
    readme = (folder / "README.md").read_text()
    skills = sorted(p.parent.name for p in folder.glob("skills/*/SKILL.md"))
    for skill in skills:
        text = (folder / "skills" / skill / "SKILL.md").read_text()
        match = re.match(r'---\nname: (.+)\ndescription: (".*")\n---\n', text)
        if not match:
            errors.append(f"{name}/{skill}: front matter is not in the expected form")
            continue
        if match[1] != skill:
            errors.append(f"{name}/{skill}: name does not match its folder")
        if len(json.loads(match[2])) > 1024:
            errors.append(f"{name}/{skill}: description is over 1024 characters")
        if skill in owners:
            errors.append(f"{skill}: used by both {owners[skill]} and {name}")
        owners[skill] = name
        if f"**{skill}**" not in readme:
            errors.append(f"{name}: README does not list {skill}")
        if "Subframe connector" in text and "make a simple mockup" not in text:
            errors.append(f"{name}/{skill}: has no way to go on without Subframe")
        for word in re.findall(r"`[a-z]+(?:_[a-z]+)+`", text):
            errors.append(f"{name}/{skill}: names the connector tool {word}; the connector explains its own steps")
        for other in re.findall(r"`([a-z]+(?:-[a-z]+)+)`", text):
            if other not in skills and other != "text-muted" and other != "gray-3":
                errors.append(f"{name}/{skill}: mentions {other}, which is not in this plugin")
listed = {p["name"] for p in json.loads((root / ".claude-plugin/marketplace.json").read_text())["plugins"]}
if listed != set(owners.values()):
    errors.append("marketplace.json does not match the plugins folder")
print("\n".join(errors) or f"OK: {len(listed)} plugins, {len(owners)} skills")
sys.exit(bool(errors))
