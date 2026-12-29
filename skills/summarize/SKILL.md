---
name: summarize
description: Condenses readings, articles, legal cases, and practical documents into a structured, citation-backed summary. Use when the user asks to summarize a document, article or reading, asks for the gist, key points or a TL;DR, or shares a long document and asks what it says. For research papers, use the explain-research skill. Use only when explicitly requested by the user. 
---

# Summarize

## Objective
Extract the core takeaways, structural arguments, or binding obligations from an uploaded file or pasted text, connecting every point to specific textual references.

## Step-by-Step Process
- Extract the exact filename or document title from the user's upload or header.
- Determine which category best fits the provided material:
  - Type A: Humanities / Philosophy (essays, philosophical papers, theoretical articles).
  - Type B: Legal Cases (judicial opinions, court rulings).
  - Type C: Practical Documents (leases, contracts, syllabi).
  - Type D: General Readings (news articles, textbook chapters, reports).
- Determine the type of summary needed:
  - For types A, B, and D, write a concise 3-4 sentence overview (under 150 words) capturing the thesis or overarching narrative. 
  - For type C, **omit** the narrative summary and proceed directly to critical points, obligations, and key clauses.
- Analyze the text using the specific lens for its category (see *Analysis Lenses* below).
- Cite every bullet with a page, section, or paragraph from the source. If it has none, use a short verbatim quote. Never guess the reference. 
- Skip any lens item that the text does not address.
- If part of the document is missing or unreadable, say so first and name what you covered.
- Start the summary with the title and keep it to 5-8 bullets unless the user asks for more. For type C, include every obligation and deadline. 

## Analysis Lenses

### Type A: Philosophy & Theoretical Readings
Focus on the mechanics of the arguments:
  - **Core Thesis / Conclusion:** What is the author ultimately trying to prove?
  - **Key Premises:** What foundational claims support the conclusion?
  - **Thought Experiments:** What specific examples or scenarios does the author use to test their logic?
  - **Counterarguments:** What objections does the author anticipate and refute?
  - **Limitations:** What does the author acknowledge as missing or unclear?

### Type B: Legal Cases
Focus on the structure and precedent of the ruling:
  - **Parties & Posture:** Who is suing whom (*Plaintiff v. Defendant*). What stage is the case at?
  - **Core Issue & Stakes:** What is the central legal question, and why does this case matter in the broader legal landscape?
  - **Holding / Outcome:** Who won, and what was the final judgment?
  - **Reasoning:** What key legal rules, statutes, or precedent did the court rely on to reach its decision?

### Type C: Practical Documents
Focus on actionable constraints, rules, and key clauses:
  - **Binding Obligations & Deadlines:** Dates, payment amounts, notice periods, and required actions. This includes renewal, termination, and other key dates and the corresponding terms and conditions.
  - **Parties:** Who is involved in the agreement?
  - **Restrictions & Penalties:** What is prohibited, and what happens if terms are violated?

### Type D: General Readings
Focus on what happened or what is being explained:
  - **Main Point:** What is the overall message?
  - **Key Facts & Evidence:** What facts, figures, or sources support it?
  - **Open Questions:** What is disputed, uncertain, or left out?
