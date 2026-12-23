"""Add ruff settings, a pre-commit hook and a CI check to a Python project.

Existing ruff settings, hooks and workflows are never changed.

Usage: python3 setup_ruff.py [project] [--dry-run] [--no-ci] [--no-pre-commit]
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

# Tables are written with a prefix: "tool.ruff." in pyproject.toml, none in ruff.toml.
SETTINGS = """\
line-length = 88

[{prefix}lint]
# pycodestyle, pyflakes, isort, pyupgrade, bugbear, simplify
select = ["E", "F", "I", "UP", "B", "SIM"]
# The formatter already handles line length.
ignore = ["E501"]
"""

PRE_COMMIT = """\
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v{version}
    hooks:
      - id: ruff-check
        args: [--fix]
      - id: ruff-format
"""

WORKFLOW = """\
name: Ruff

on:
  push:
    branches: [{branch}]
  pull_request:

permissions:
  contents: read

jobs:
  ruff:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: astral-sh/setup-uv@v10.4.2
      - run: uvx ruff@{version} check .
      - run: uvx ruff@{version} format --check .
"""


def run(*command: str, cwd: Path | None = None) -> str:
    """Return a command's output, or an empty string if it is missing or fails."""
    if not shutil.which(command[0]):
        return ""
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else ""


def ruff_version() -> str:
    """Return the newest ruff version, or the installed one when offline."""
    try:
        url = "https://pypi.org/pypi/ruff/json"
        with urllib.request.urlopen(url, timeout=10) as response:
            return json.load(response)["info"]["version"]
    except (OSError, ValueError, KeyError):
        installed = run("ruff", "--version").removeprefix("ruff ").split(" ")[0]
        if installed:
            return installed
    sys.exit("Could not reach PyPI and ruff is not installed. Pass --version X.Y.Z.")


def default_branch(project: Path) -> str:
    """Return the remote's default branch, or main when it is unknown."""
    ref = run("git", "symbolic-ref", "refs/remotes/origin/HEAD", cwd=project)
    return ref.removeprefix("refs/remotes/origin/") or "main"


def plan_settings(project: Path) -> tuple[Path, str] | str:
    """Return the file to write and its text, or the reason to skip."""
    for name in ("ruff.toml", ".ruff.toml"):
        if (project / name).exists():
            return f"{name} already has ruff settings"
    pyproject = project / "pyproject.toml"
    if not pyproject.exists():
        return project / "ruff.toml", SETTINGS.format(prefix="")
    text = pyproject.read_text(encoding="utf-8")
    if re.search(r"^\s*\[+\s*tool\.ruff\b", text, re.MULTILINE):
        return "pyproject.toml already has ruff settings"
    added = "[tool.ruff]\n" + SETTINGS.format(prefix="tool.ruff.")
    return pyproject, (text.rstrip() + "\n\n" if text.strip() else "") + added


def plan_pre_commit(project: Path, version: str) -> tuple[Path, str] | str:
    path = project / ".pre-commit-config.yaml"
    if path.exists():
        return f"{path.name} already exists"
    return path, PRE_COMMIT.format(version=version)


def plan_ci(project: Path, version: str) -> tuple[Path, str] | str:
    folder = project / ".github" / "workflows"
    for path in sorted([*folder.glob("*.yml"), *folder.glob("*.yaml")]):
        if "ruff" in path.read_text(encoding="utf-8"):
            return f"{path.name} already runs ruff"
    text = WORKFLOW.format(version=version, branch=default_branch(project))
    return folder / "ruff.yml", text


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("project", nargs="?", default=".", type=Path)
    parser.add_argument("--dry-run", action="store_true", help="show, do not write")
    parser.add_argument("--no-ci", action="store_true")
    parser.add_argument("--no-pre-commit", action="store_true")
    parser.add_argument("--version", help="ruff version to pin (default: newest)")
    args = parser.parse_args()

    project = args.project.resolve()
    if not project.is_dir():
        sys.exit(f"{project} is not a folder.")

    plans = [plan_settings(project)]
    if not (args.no_ci and args.no_pre_commit):
        version = args.version or ruff_version()
        if not args.no_pre_commit:
            plans.append(plan_pre_commit(project, version))
        if not args.no_ci:
            plans.append(plan_ci(project, version))

    for plan in plans:
        if isinstance(plan, str):
            print(f"SKIP {plan}")
            continue
        path, text = plan
        name = path.relative_to(project)
        verb = "update" if path.exists() else "create"
        if args.dry_run:
            print(f"Would {verb} {name}:\n\n{text}")
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        print(f"{verb.capitalize()}d {name}")


if __name__ == "__main__":
    main()
