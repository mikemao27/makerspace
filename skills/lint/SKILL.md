---
name: lint
description: Reviews the current session for mistakes Claude made and corrections the user gave, then proposes a lasting fix for each, such as a ruff rule, a skill edit or a CLAUDE.md line. Use only when the user runs lint by name or asks for a retro or a review of how the session went. Not for running a linter on code.
---

# Lint

Lint the session, not the code. The goal is that the user never has to give the
same correction twice.

## 1. Find the corrections

Read back through the session. Collect:

- Places where the user corrected, repeated or undid something.
- Mistakes that Claude found late, or that a check should have caught.
- Facts the user had to supply that Claude could have looked up.

Quote the moment for each one. Drop anything unlikely to happen again. If nothing
is left, say so and stop.

## 2. Pick the strongest fix

Take the first one that works, because each is easier to ignore than the last:

1. **A ruff rule.** Search with `uvx ruff rule --all --output-format json`. Then
   run `uvx ruff check --isolated --select CODE` on the bad code to prove that the
   rule catches it.
2. **Another check.** A test, a type, a pre-commit hook or a CI step.
3. **A skill edit.** For a way of working that applies in many projects.
4. **A CLAUDE.md line.** For a fact about this project that Claude cannot find by
   looking. Suggest a line to remove too if the file is near 100 lines.

Where commands cannot run, propose the rule and say it is untested.

## 3. Propose

Show a table, most costly mistake first, and wait for approval:

| What happened | Fix | Exact change |
|---|---|---|

Below it, list what you left out and why, in one line each.

## 4. Apply

Make only the changes the user approved, then run the affected check. Edit a
skill in the repo it comes from, never the installed copy, because updates
overwrite that. If the repo is not available, give the user the edit to paste.
