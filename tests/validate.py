"""Check portable skill metadata and local Markdown links. Requires PyYAML."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]


def validate(root):
    skills = root / "skills"
    folders = [p for p in skills.iterdir() if p.is_dir() and not p.name.startswith(".")]
    if not folders:
        yield "No skills found"
    for folder in folders:
        entry = folder / "SKILL.md"
        if not entry.is_file():
            yield f"Missing {entry}"
            continue
        parts = re.split(r"^---[ \t]*$", entry.read_text(encoding="utf-8"), maxsplit=2, flags=re.M)
        if len(parts) != 3 or parts[0] or not parts[2].strip():
            yield f"{entry} needs frontmatter and instructions"
            continue
        try:
            meta = yaml.safe_load(parts[1])
        except yaml.YAMLError as error:
            yield f"{entry} invalid YAML: {error}"
            continue
        if not isinstance(meta, dict):
            yield f"{entry} needs a YAML mapping"
            continue
        name = folder.name
        if (meta.get("name") != name or len(name) > 64
                or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
            yield f"{entry} invalid or mismatched name"
        desc = meta.get("description")
        if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
            yield f"{entry} invalid description"

    documents = [root / "README.md", root / "docs/install.md",
                 *skills.rglob("*.md"), *(root / "tests").rglob("*.md")]
    for doc in documents:
        if not doc.is_file():
            yield f"Missing {doc}"
            continue
        base = skills / doc.relative_to(skills).parts[0] if skills in doc.parents else root
        for link in re.findall(r"\]\(([^)\s]+)\)", doc.read_text(encoding="utf-8")):
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = (doc.parent / unquote(url.path)).resolve() if url.path else doc
            if (base not in target.parents or root / "docs/plans" in target.parents
                    or not target.is_file()):
                yield f"{doc} missing or nonportable link {link}"


if __name__ == "__main__":
    errors = list(validate(ROOT))
    if errors:
        sys.exit("\n".join(errors))
    print("Skill metadata and local Markdown file links passed.")
