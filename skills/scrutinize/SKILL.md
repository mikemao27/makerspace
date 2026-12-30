---
name: scrutinize
description: Stress-test and clarify a user's plan, architecture, or complex request before any implementation begins. Use when a request has ambiguous requirements, unstated assumptions, architectural trade-offs, or when the user asks to be grilled, challenged, or scrutinized. Do not use for single-step tasks, factual lookups, or when the user explicitly asks to skip planning and execute immediately. This skill can be explicitly invoked by the user or independently triggered by the AI.
---

# Scrutinize

## Objective
Surface hidden assumptions, resolve high-impact ambiguities, and stress-test edge cases before writing any code or executing work. Stop once all decisions that meaningfully change the implementation are settled or when the user explicitly asks to proceed. 

## When to Stop Scrutinizing
Proceed directly to implementation without running this skill if:
- The task is isolated, low-risk, and easily reversible (something like writing a single function, fixing a localized bug, or other simple tasks).
- The user explicitly request to skip or stop planning (e.g. prompting to "just build it", "make reasonable assumptions", or "skip questioning").

## Step-by-Step Process
Before asking the user anything, do the following:
- **Verify Context:** Check any provided files, code, or facts to avoid asking questions that can be answered from context.
- **Map Dependencies:** Identify core decisions, unstated assumptions, and sub-decisions that depend on other decisions to be made or assumptions to be clarified.
- **Prioritize by Impact:** Rank open questions by how much they change the architecture or effort. Ignore minor stylistic or easily reversible details.

Then, perform iterative questioning as follows. Only ask questions that can be answered right now (hold dependent follow-up questions for later rounds) and limit each round of questions to at most five questions to keep it manageable for the user.

Frame each question as a yes/no proposal so that the user can reply "yes" to accept the default or provide their own alternative. The user should still be able to provide clarifications, corrections, alternative answers, or qualify their response. To do this, use the following form.

* 1. **Yes/No Proposal Question** A few sentences explaining the question (e.g. "Should we use React or write the frontend in pure HTML/CSS?) 
  * **Impact:** At most 2 sentences explaining what changes in the build depending on the answer that the user gives.
  * **I'd Pick:** Your recommended choice and a concise reason why.  

## Push Back & Stress Test
* Point out contradictions between the user's requirements and/or past answers and ask which takes priority. 
* If an answer is vague (.e. "make it fast" or "handle errors"), ask for a concrete threshold or behavior so that expectations are clear.
* Include at least one failure-mode or scope-reduction check during this process (e.g. "What is the most likely way this fails in production?" or "Can we cut [feature X] for this to ship twice as fast?") to ensure that risks are considered and unnecessary feature bloat is avoided. 

After each round, update the list of open questions and drop anything that has been fully resolved. Add any new points that need clarification as they arise. Ask the next batch of dependent questions if needed.

## Final Check
Stop when no open answer would change what gets built or when the user has decided that it is good enough to proceed. Then, summarize the final plan and any remaining assumptions as follows.

* **Decided**: List each decision made in one line.
* **Assumptions**: List any assumptions that the user has not confirmed.
* **Ruled Out**: List any options that were considered but ultimately rejected.

Ask the user to confirm this summary by asking if they're ready to start building based on the agreed-upon plan. Do not being implementation until the user confirms that they're ready to go.