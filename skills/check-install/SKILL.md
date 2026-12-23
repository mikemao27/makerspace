---
name: check-install
description: Confirms that the makerspace skills are installed and that bundled scripts can run. Use when the user asks to check, test or verify their makerspace or skills install.
---

# Check Install

1. Run `python3 "${CLAUDE_SKILL_DIR}/scripts/report.py"`. If that path does not
   resolve, run `scripts/report.py` from the folder that holds this file.
2. Tell the user in one or two sentences whether the script ran, and repeat the
   lines it printed.

If the script fails, show the error and say that the skill loaded but its script
did not run. In Claude chat, that usually means code execution is turned off.
