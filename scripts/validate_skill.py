#!/usr/bin/env python3
"""Validate the minimal Agent Skills folder and frontmatter contract used here."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def validate(root: Path = ROOT) -> list[str]:
    errors = []
    skill_root = root / "skills"
    for folder in sorted(p for p in skill_root.iterdir() if p.is_dir()):
        manifest = folder / "SKILL.md"
        if not manifest.is_file():
            errors.append(f"{folder.name}: missing SKILL.md")
            continue
        body = manifest.read_text(encoding="utf-8")
        if not NAME.fullmatch(folder.name):
            errors.append(f"{folder.name}: folder name must use lowercase letters, digits, and single hyphens")
        parts = body.split("---", 2)
        if len(parts) != 3 or parts[0].strip():
            errors.append(f"{folder.name}: expected YAML frontmatter between opening and closing ---")
            continue
        metadata = {}
        for line in parts[1].splitlines():
            if not line.strip():
                continue
            if ":" not in line:
                errors.append(f"{folder.name}: malformed frontmatter line")
                continue
            key, value = line.split(":", 1)
            metadata[key.strip()] = value.strip().strip("\"'")
        if metadata.get("name") != folder.name:
            errors.append(f"{folder.name}: frontmatter name must match directory name")
        if not metadata.get("description") or len(metadata["description"]) > 1024:
            errors.append(f"{folder.name}: description must be non-empty and at most 1024 characters")
        if not parts[2].strip():
            errors.append(f"{folder.name}: instruction body is empty")
        if len(body.splitlines()) > 500:
            errors.append(f"{folder.name}: SKILL.md exceeds 500 lines")
    if not any(p.is_dir() for p in skill_root.iterdir()):
        errors.append("skills/: no skill directories found")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        print("Skill validation failed:")
        print("\n".join(f"- {p}" for p in problems))
        sys.exit(1)
    print("Skill metadata and structure checks passed.")
