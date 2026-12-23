# /// script
# requires-python = ">=3.10"
# ///
"""Build ZIP files to upload to Claude chat by hand.

Usage:
  uv run scripts/package.py             all skills, as one plugin
  uv run scripts/package.py my-skill    one skill by itself
"""

import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"__pycache__", ".DS_Store"}


def build(archive: Path, base: Path, sources: list[Path]) -> None:
    """Zip the source folders, with paths inside the archive relative to base."""
    archive.parent.mkdir(exist_ok=True)
    with ZipFile(archive, "w", ZIP_DEFLATED) as bundle:
        for source in sources:
            for path in sorted(source.rglob("*")):
                if path.is_file() and not SKIP & set(path.parts):
                    bundle.write(path, path.relative_to(base))
    print(f"Built {archive.relative_to(ROOT)}")


def main() -> None:
    names = sys.argv[1:]
    if not names:
        build(
            ROOT / "dist" / "plugin.zip",
            ROOT,
            [ROOT / ".claude-plugin", ROOT / "skills"],
        )
    for name in names:
        folder = ROOT / "skills" / name
        if not (folder / "SKILL.md").is_file():
            sys.exit(f"skills/{name}/SKILL.md does not exist.")
        build(ROOT / "dist" / f"{name}.zip", folder.parent, [folder])


if __name__ == "__main__":
    main()
