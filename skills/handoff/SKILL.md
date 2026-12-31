---
name: handoff
description: Writes a portable summary document that allows a new conversation to seamlessly continue from this one across different interfaces or LLMs (e.g. local CLI to web chat, or between different AI providers). Use when the user asks for a handoff, wants to move or continue the work somewhere else, or says that the conversation is getting too long. Use only when explicitly requested by the user. 
---

# Handoff

## Objective
Write a self-contained summary of the current conversation, assuming that the receiving party has zero prior context. Aim for roughly one page in length (slightly over is fine). Omit any section that has no relevant content.

## Rules
* **Preserve User Intent**: Quote the user's exact words for core requirements, constraints, and preferences whenever possible.
* **Be Honest**: Clearly label assumptions or guesses as `[Unverified/Guess]`. Never report code, commands, or solutions as "working" unless they were explicitly tested and confirmed in this session.
* **Security**: Replace all passwords, API keys, tokens, secrets, or sensitive personal information with `[REDACTED]`.

## Handoff Format
Use the exact markdown structure below when generating the handoff.

```markdown
# Handoff: <Short Descriptive Title>
**Generated**: <YYYY-MM-DD HOUR:MINUTE TIME-ZONE> or "Unknown" if the system time is unknown.

## Goal
What the user wants to achieve in this conversation, and how they will know when they've reached their goal.

## Where Things Currently Stand
* **Completed**: What has been finished and verified to be complete.
* **In Progress**: The current state of active work.
* **To Do**: What still needs to be done.

## Important Context & Artifacts
Any background information that is needed to understand the conversation such as important file paths, git branches/commits, environment details, URLs, or critical snippets that the next session needs to reference (especially when moving from local tools to a web interface). 

## Decisions
* A list of key decisions made and why.
* Approaches outright rejected or tried and failed (so that the next session doesn't repeat the same mistakes).
* User preferences, style rules, or technical constraints established in this conversation.

## Next Steps
The first action to take upon continuing this conversation. Make this specific enough to start on immediately.

## Open Questions
Any unresolved questions or ambiguities that require user input before finishing.
```

## Deliver It
1. **Save or Output**: Save the document as `handoff-<title>.md` (converting the title to lowercase-kebab-case with no special characters) in the current working directory or as a downloadable file. If file creation is unavailable, output the document as a single markdown code block. If you output it as a single markdown code block, be sure to use four backticks (````) to wrap it as code snippets could otherwise end the output prematurely.
2. **Provide Resume Prompt**: Tell the user where the file was saved (if applicable) and provide this copy-pasteable prompt to start their next session:

```
"Read this handoff document, confirm that you have the context you need (or ask for any missing files/details), and proceed with the next steps."
```