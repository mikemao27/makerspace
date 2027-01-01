---
name: code-review
description: Reviews code changes for bugs, security, design, and missing tests, then gives a clear verdict. Use before committing or merging, or when asked to review a diff, branch, or pull request. Do not use to plan work (use scrutinize) or to fix uncaught errors (use harden). This skill can be explicitly invoked by the user or independently triggered by the AI.
---

# Code Review

## Objective
Decide whether a change is safe to merge and leaves the codebase healthier. Approve it when it does, even if it isn't perfect. Report findings only. Do not change the code unless the user asks.

## Scope
- Review the change and the code it affects. Review the whole codebase only if asked.
- For a real emergency, such as a production outage, follow `references/emergencies.md`.
- If the change is too large or mixes concerns, suggest a split using `references/authoring-and-style.md`.

## Step-by-Step Process
1. **Record the State**: Note the branch, commit, and any uncommitted changes. Name exactly what you reviewed in the report.
2. **Understand the Intent**: Read the request, description, or specifications. If the goal is unclear, say what you assumed.
3. **Run the Tests**: Run the tests that cover the change. If you can't run code, say so and never imply that tests passed.
4. **Check the Tests**: For changed logic, flip one condition in a temporary copy and rerun the tests. If they still pass, report the missing test.
5. **Review the Change**: Work through `references/code-review-checklist.md`. Read the callers of changed code, not only the diff.
6. **Confirm Each Finding**: Reread the code and try to prove yourself wrong. Drop any bug without a realistic trigger.

## Severity
- **CRITICAL**: Security hole, data loss, or broken core behavior. Blocks merge.
- **REQUIRED**: Must be fixed before merge.
- **OPTIONAL**: Worth considering. Does not block.
- **NIT**: Minor style point. The author may ignore it.
- **FYI**: Context only.

Treat these as OPTIONAL, or REQUIRED if they clearly make the code harder to maintain:
- Refactors that move complexity instead of reducing it.
- Large files that grow without being split.
- Feature logic in shared modules, or near-copies of existing helpers.

Fallbacks that hide errors are always REQUIRED or higher.

## Rules
- **Don't Approve Without Evidence.** Say what you read and ran.
- **Don't Block on Taste.** Facts come first, then the style guide, design principles, and local consistency.
- **Don't Blame the Change for Old Bugs.** List those separately.
- **Don't Accept "Fix It Later"** without a tracked issue.
- **Don't Pad the Report.** No findings is a valid result.

## Final Report
**Verdict**: Approve / Request Changes / Could Not Verify, with a one-sentence reason.
**Reviewed**: Branch, commit, and any uncommitted changes.
**Tests**: What you ran, the result, and what you could not run.

| Severity | Location | Problem and Trigger | Suggested Fix |
| :--- | :--- | :--- | :--- |
| CRITICAL | `file:line` | What goes wrong, and when. | The smallest fix. |

**Existing Problems**: Bugs that were there before this change. Leave this out if there are none.