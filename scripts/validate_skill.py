"""Check PCB Craft metadata, packaged references and repository artwork."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "pcb-craft"
LINKS = re.compile(r"\]\(([^\s)]+)\)|(?:href|src)=\"([^\"]+)\"")


def validate(root=ROOT, skill=SKILL):
    errors = []
    path = skill / "SKILL.md"
    source = path.read_text(encoding="utf-8")
    header = re.match(r"\A---\n(.+?)\n---\n", source, re.DOTALL)
    if not header:
        errors.append("SKILL.md must begin with YAML frontmatter")
    else:
        fields = dict(row.split(": ", 1) for row in header[1].splitlines())
        if fields.get("name") != skill.name or not re.fullmatch(r"[a-z0-9-]{1,64}", skill.name):
            errors.append("Skill name must match its directory")
        if not 1 <= len(fields.get("description", "").strip()) <= 1024:
            errors.append("A description of 1–1024 characters is required")
    if len(source.splitlines()) >= 500:
        errors.append("Keep SKILL.md under 500 lines")

    for doc in sorted(root.rglob("*.md")):
        for markdown, html in LINKS.findall(doc.read_text(encoding="utf-8")):
            target = urlsplit(markdown or html)
            if target.scheme or target.netloc or not target.path:
                continue
            resolved = (doc.parent / unquote(target.path)).resolve()
            if not resolved.is_relative_to(root) or not resolved.exists():
                errors.append(f"{doc.relative_to(root)}: missing target {target.path}")
            if doc.is_relative_to(skill) and not resolved.is_relative_to(skill):
                errors.append(f"{doc.relative_to(root)}: target outside skill folder: {target.path}")

    for art in sorted((root / "assets").glob("*.svg")):
        try:
            ElementTree.parse(art)
        except ElementTree.ParseError as error:
            errors.append(f"{art.relative_to(root)}: {error}")
    return errors


if __name__ == "__main__":
    problems = validate()
    for problem in problems:
        print(f"ERROR: {problem}")
    if not problems:
        print("PCB Craft metadata, local links and SVG syntax passed.")
    raise SystemExit(bool(problems))
