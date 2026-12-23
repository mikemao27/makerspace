# Makerspace

Personal skills for Claude Code and Claude chat. The repo is one plugin plus the
marketplace file that makes it installable.

## Skills

| Skill | What it does | Who starts it |
| :- | :- | :- |
| `scrutinize` | Questions a plan until nothing important is assumed | Claude or you |
| `handoff` | Writes a document that lets a new conversation continue this one | Claude or you |
| `lint` | Turns the corrections from a session into lasting fixes | You |
| `setup-ruff` | Adds ruff, a pre-commit hook and a CI check to a Python project | You |
| `summarize` | Condenses a long document, with pointers back to the source | You |
| `check-install` | Confirms that the plugin works | You |

## Install

### Everywhere, from claude.ai (recommended)

1. In claude.ai, open **Customize > Plugins > Add > Add marketplace**.
2. Enter `mikemao27/makerspace`. For a private repo, connect GitHub when asked.
3. Add **Makerspace**, then turn on **Sync automatically** for the marketplace.

Chat can use the skills right away. Claude Code downloads them the next time it
starts, if you are signed in with the same account (version 2.1.273 or later).
Bundled scripts need **Code execution and file creation** turned on in
**Settings > Capabilities**.

### Claude Code only

```bash
claude plugin marketplace add mikemao27/makerspace
claude plugin install makerspace@mikemao
```

Auto-update is off by default. Turn it on under `/plugin` > **Marketplaces**.
Pick one of these two installs per account, not both.

### Without GitHub

Run `uv run scripts/package.py` and upload `dist/plugin.zip` in
**Customize > Plugins > Add > Upload plugin**.

### Check that it worked

Ask Claude to "check my makerspace install". It should run a script and print its
Python version.

## Add a skill

```bash
uv run scripts/new_skill.py my-skill   # copies template/SKILL.md
claude --plugin-dir .                  # try it in Claude Code
uv run scripts/check.py                # names, descriptions, file paths, length
uvx ruff check . && uvx ruff format .  # Python style
```

Push to `main` to release. There is no version number to raise, because installs
follow the latest commit.

## Layout

| Path | What it is |
| :- | :- |
| `skills/<name>/SKILL.md` | One folder per skill, with optional `scripts/`, `references/` and `assets/` |
| `.claude-plugin/` | `plugin.json` names the plugin, `marketplace.json` makes the repo installable |
| `template/SKILL.md` | Starting point for new skills. Edit it to suit your style |
| `scripts/` | Tools for working on this repo. They are not part of any skill |
| `.claude/CLAUDE.md` | Instructions for Claude when it works on this repo |
| `pyproject.toml` | ruff settings |

claude.ai refuses an uploaded skill whose frontmatter has any field other than
`name`, `description`, `license`, `compatibility`, `metadata` and
`allowed-tools`. `check.py` warns about Claude Code-only fields.
