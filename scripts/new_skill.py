# /// script
# requires-python = ">=3.10"
# ///
"""Create skills/<name>/SKILL.md from template/SKILL.md.

Usage: uv run scripts/new_skill.py my-skill
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    name = sys.argv[1]
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        sys.exit(f"'{name}' is not kebab-case, for example 'my-skill'.")

    folder = ROOT / "skills" / name
    if folder.exists():
        sys.exit(f"{folder.relative_to(ROOT)} already exists.")

    template = (ROOT / "template" / "SKILL.md").read_text(encoding="utf-8")
    title = name.replace("-", " ").title()
    folder.mkdir(parents=True)
    skill_file = folder / "SKILL.md"
    skill_file.write_text(
        template.replace("{name}", name).replace("{title}", title), encoding="utf-8"
    )
    print(f"Created {skill_file.relative_to(ROOT)}. Replace each TODO.")


if __name__ == "__main__":
    main()
