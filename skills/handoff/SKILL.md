---
name: handoff
description: Writes a document that lets a new conversation continue this one, including between Claude chat and Claude Code. Use when the user asks for a handoff, wants to move or continue the work somewhere else, or says the conversation is getting too long.
---

# Handoff

Write for a reader who has never seen this conversation. If the user said what the
next one is for, keep only what serves that.

Check where it is going. Claude chat cannot open files on the user's computer, so
paste in the parts it needs. Claude Code can open the repo, so give paths, branch
names and links, and do not copy what is already saved there.

## Write the document

```markdown
# Handoff: the task in a few words
Written: date and time

## Goal
What the user wants, and how they will know it is done.

## Where things stand
What is finished, what is half done, and what has not been tested.

## Decisions
Each decision and its reason, including what was rejected or tried and failed.

## Next step
The first action to take, specific enough to start on.

## Open questions
Anything only the user can answer.
```

- Leave out empty sections, and aim for one page.
- Quote the user's own words for requirements and preferences.
- Mark guesses as guesses. Never report something as working if it was not run.
- Replace passwords, keys and tokens with `[REDACTED]`.

## Deliver it

Save it as `handoff-<topic>.md`: in Claude chat, as a file to download; in Claude
Code, in the system's temporary folder, so it is not committed by accident. If
files are not available, use one code block.

Then give the user the file's location and one line to paste into the new
conversation: "Read this handoff, check that it still matches the current state,
then continue from Next step."
