# Makerspace

Personal skills, installed as one plugin in Claude Code and Claude chat.

- Each skill is `skills/<name>/SKILL.md`, with optional `scripts/`, `references/` and `assets/`.
- Start a skill with `uv run scripts/new_skill.py <name>`.
- Before committing, run `uv run scripts/check.py`, `uvx ruff check .` and `uvx ruff format .`.
- Keep SKILL.md around 50 lines. Move longer material to `references/`.
- Refer to bundled scripts as `${CLAUDE_SKILL_DIR}/scripts/<file>`.
- Skill scripts must run in Claude chat too: use Python's standard library, and do not assume local files, network access or credentials.
- Never add a top-level `bin/` folder, because Claude chat then refuses the plugin.
- Do not rename the plugin or marketplace in `.claude-plugin/`, because that breaks existing installs.
