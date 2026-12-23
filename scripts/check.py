# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Check every skill against the rules that Claude Code and Claude chat share.

Usage: uv run scripts/check.py
"""

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TARGET_LINES = 50

# Fields in the Agent Skills specification. Claude Code accepts more, but uploading
# a skill that has any other field to claude.ai fails.
PORTABLE_FIELDS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}


def check_skill(folder: Path) -> tuple[list[str], list[str]]:
    """Return the errors and warnings for one skill folder."""
    files = [p.name for p in folder.iterdir()]
    if "SKILL.md" not in files:
        return ["no SKILL.md (the name must be exactly SKILL.md, not SKILLS.md)"], []

    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"---\r?\n(.*?)\r?\n---\r?\n(.*)", text, re.DOTALL)
    if not match:
        return ["SKILL.md must start with frontmatter between --- lines"], []
    try:
        fields = yaml.safe_load(match[1])
    except yaml.YAMLError as error:
        return [f"frontmatter is not valid YAML: {error}"], []
    if not isinstance(fields, dict):
        return ["frontmatter must be a list of 'key: value' lines"], []

    errors, warnings = [], []
    name = fields.get("name")
    if name != folder.name:
        errors.append(f"name is '{name}' but the folder is '{folder.name}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", folder.name):
        errors.append("name must be kebab-case")
    if len(folder.name) > 64:
        errors.append("name is longer than 64 characters")
    if re.search(r"claude|anthropic", folder.name):
        errors.append("name must not contain 'claude' or 'anthropic'")

    description = fields.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append("description is missing")
    else:
        if len(description) > 1024:
            errors.append(f"description is {len(description)} characters, over 1024")
        if re.search(r"[<>]", description):
            errors.append("description must not contain < or >")
        if not re.search(r"use (only )?when", description.lower()):
            warnings.append("description has no 'Use when ...' trigger")
    if "TODO" in text:
        errors.append("SKILL.md still has a TODO")

    mentioned = re.findall(r"\b(?:scripts|references|assets)/[\w./-]*\w", match[2])
    for path in sorted(set(mentioned)):
        if not (folder / path).exists():
            errors.append(f"SKILL.md mentions {path}, which does not exist")

    extra = sorted(str(key) for key in set(fields) - PORTABLE_FIELDS)
    if extra:
        warnings.append(f"claude.ai skill uploads refuse: {', '.join(extra)}")
    lines = len(text.splitlines())
    if lines > TARGET_LINES:
        warnings.append(f"SKILL.md is {lines} lines, over the {TARGET_LINES} target")
    return errors, warnings


def main() -> None:
    folders = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    failed = False
    if (ROOT / "bin").exists():
        print("ERROR bin/: Claude chat refuses a plugin with a top-level bin folder")
        failed = True
    for folder in folders:
        errors, warnings = check_skill(folder)
        failed = failed or bool(errors)
        for message in errors:
            print(f"ERROR {folder.name}: {message}")
        for message in warnings:
            print(f"warning {folder.name}: {message}")
    if failed:
        sys.exit(1)
    print(f"{len(folders)} skill(s) OK")


if __name__ == "__main__":
    main()
