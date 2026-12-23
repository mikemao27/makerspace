---
name: setup-ruff
description: Adds ruff linting and formatting to a Python project, with a pre-commit hook and a GitHub Actions check. Use only when the user asks to set up or add ruff, or to add linting or formatting to a Python repo.
---

# Setup Ruff

Set the same ruff version and rules for the editor, the commit and CI.

## 1. Look first

Read `pyproject.toml`, `.pre-commit-config.yaml` and `.github/workflows/`. If the
project uses black, isort or flake8, tell the user that ruff can replace them, and
ask before you remove anything.

## 2. Run the script

From the project root:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/setup_ruff.py" --dry-run
```

If that path does not resolve, use `scripts/setup_ruff.py` from the folder that
holds this file. Run it again without `--dry-run` to write the files. Add
`--no-ci` or `--no-pre-commit` for a part the user does not want.

The script never changes existing ruff settings, hooks or workflows. When it
prints `SKIP`, compare what is there with what it would have added, and merge by
hand only what is missing.

## 3. Apply the rules

1. Run `uvx ruff check --fix .` and then `uvx ruff format .`.
2. Fix what is left if it is a handful. If there are many, show the counts from
   `uvx ruff check --statistics .` and ask which rules to turn off for now.
3. Do not use `--unsafe-fixes` or add `# noqa` without asking.
4. Run the project's tests, because import order can change behavior.

## 4. Finish

If git is set up, run `uvx pre-commit install`. Suggest two commits, one for the
settings and one for the reformatting, so that the second is easy to skip in
review. Tell the user what was added and what still fails.

In Claude chat, work on the uploaded project and return the changed files. The
user has to run `uvx pre-commit install` themselves.
