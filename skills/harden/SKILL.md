---
name: harden
description: Find and prevent uncaught errors ("gacks") that would crash a program or show the user a raw error. Use after implementing a feature that handles external data, before committing code, or when asked to harden/audit code for production. Do not use for throwaway scripts or style reviews. This skill can be explicitly invoked by the user or independently triggered by the AI.
---

# Harden

## Objective
Make sure the user never sees an error that was not planned for. Prevent the errors you can, handle the ones you can't, and never hide a bug to avoid a crash. If the user only asks for a review or audit, report what you find and do not change the code.

## Where to Look in the Code
- **Missing Values**: Nulls, empty lists or strings, missing fields or keys.
- **Outside Data**: User input, files, databases, settings, and API responses that can fail or come back in an unexpected shape.
- **Conversions and Math**: Reading JSON, dates, or numbers, and dividing by zero.
- **Lists and Loops**: Going out of bounds, or changing a list while looping over it.
- **Timing**: Calls that never finish, background errors nobody catches, and two things changing the same data at once.
- **Limits**: Handling too much data, too many requests, or running out of memory or time.

## Step-by-Step Process
1. **Find**: List each place that can fail and the input or event that would cause it. If you can't name a realistic cause, leave it out.
2. If the user only asked for a review or audit, stop after step one and output the final report. Otherwise, apply fixes as needed.
3. **Prevent**: Check outside data once where it enters the program. Don't repeat the check deeper in the code. **Trust internal boundaries**. Once data is validated at the system boundary (an API route, CLI parser, file reader, etc.), don't add un-necessary defensive checks inside internal helper functions.
4. **Handle**: If a failure can't be prevented, catch it where the program can do something useful, such as retry, ask again, or stop with a clear message.
5. **Add a Safety Net**: Make sure one handler at the outermost level of the program catches anything unexpected. It logs the full error and shows the user a short, helpful message. Use the framework's own handler if it has one. 
6. **Test**: Run each fix with the input that would have caused the failure. If you can't run the code, say so and give the user the inputs to try. Run existing or temporary tests to verify each fix, and remove any temporary test harnesses before finishing.

## Rules
- **Don't Invent Values.** Only use a default when it is truly correct. A missing price is not `0`.
- **Don't Swallow Errors.** Never leave a `catch` empty or log an error and carry on as if nothing happened.
- **Don't Wrap Everything.** Catch specific errors around specific operations. Only the safety net catches everything.
- **Don't Expose Details.** Keep stack traces and private data out of messages shown to users.
- **Don't Change Anything Else.** Leave working behavior as it is.

## Final Report
List the most serious problems first.

| Location | What Could Go Wrong | Fix | Tested? |
| :--- | :--- | :--- | :--- |
| `file:line` | The cause and what the user would have seen. | How it is prevented or handled. | Yes / No |

**Remaining Risks**: List anything this code can't control, such as failures inside a platform or outside service. Leave this out if there are none.