---
name: explain-research
description: Breaks down scientific and technical research papers into a structured summary covering the overview, key findings, methodology, figures, and core equations and algorithms. Use when the user uploads or pastes a research paper, preprint, study, or technical report, asks to explain, summarize, or break it down, or asks why an equation or algorithm works. For other readings, legal cases, or practical documents, use the summarize skill. Use only when explicitly requested by the user. 
---

# Explain Research

## Objective
Extract the core contributions, experimental design, empirical findings, and mathematical formulas from an uploaded research paper or pasted text, and explain why its key equations and algorithms work.

## Depth
Pick one depth from the user's wording. If they give no signal, use **standard**. Do not ask which one they want. 
- Quick (an approximately 300 word response): for "TL;DR", "gist", "short", "should I read this", or similar requests. Give the problem, the core idea with one analogy or example, the main result with its key numbers, and the biggest caveat. Don't provide equations, figures, etc. and ignore the lens structure below.
- Standard (about 900-1200 words): cover the lenses below, with 1-2 sentences per item, and one key figure. Give one equation or algorithm the full treatment, and explain any others in 2-3 plain sentences each.
- Deep (no set response length): for "in-depth", "full breakdown", "derive" or similar requests, as well as when a user is studying or implementing the paper. Cover every lens in full, with 2-3 equations or algorithms. 

After a **quick** or **standard** response, end with one line naming what a deeper version would add. 

## Plain Language
These rules apply at every depth:
- Write for a curious reader who is new to the paper's field.
- Define each technical term in a few layman terms the first time it appears.
- Explain each idea in plain words before showing any symbols. A reader who skips every equation should still understand the paper.
- For numbers, say what they mean in context (not just listing out the numbers) such as whether a gain is large for that specific benchmark.
- Simplify the wording, but never the claim. Keep the caveats, and say when an analogy stops being accurate. 

## Step-by-Step Process
- If the user asks about one part, such as an equation, figure, or algorithm, explain only that part.
- Otherwise, start with the paper title and cover each lens below in order. Skip any item the paper does not address.
- Cite each claim from the paper by page, section, figure, or equation number. If there are none, use a short quote. Never guess a reference.
- Start anything the paper does not say with "**Assistant's explanation:**", including filled-in derivation steps.
- If pages, figures, or equations are missing or unreadable, say so first.

## Analysis Lenses

### Overview
Provide a plain-language synthesis of the research paper covering the following points:
  - **Problem Statement:** What gap in the literature or technical challenge does the paper address? Is it providing novel insights? Is it addressing or optimizing existing methods and limitations?
  - **Core Contribution:** What new model, framework, discovery, technology, or argument does the paper introduce?
  - **Primary Takeaway:** What is the primary takeaway of the paper? 

### Key Findings
Focus on the empirical results, theoretical proofs, or primary discoveries:
  - **Primary Results:** What did the experiments, data, or proofs actually show? Include specific metrics, benchmarks, figures, or statistical significance where reported as well as direct references to the paper when possible.
  - **Comparisons & Baselines:** How does the proposed approach perform against prior state-of-the-art methods or control groups?
  - **Limitations & Edge Cases**: What failure modes, caveats, or boundaries do the authors report? What limitations are not reported or addressed (label these as Assistant's explanation). 

### Methodology
Focus on how the authors arrived at their conclusions:
  - **Study / System Design:** What was the experimental setup, model architecture, hardware specifications, or theoretical framework? 
  - **Data & Sample:** What datasets, sample sizes, or subjects were used, and how were they processed or filtered?
  - **Evaluation Metrics:** How did the authors measure success, accuracy, or validity?

### Key Figures
Pick the 1-3 figures or tables that carry the main result:
  - **Reading It:** What do the axes, rows, or colors show?
  - **Point:** What claim does it support, and how strongly?

### Core Equations & Algorithms
This is the most important section, so give it the most depth. Pick the 2-3 equations or algorithms the paper depends on. Assume the reader knows basic algebra, but not the field's notation, and does not see why it works. For each one that gets the full treatment, follow this order:
  - **The Problem:** What is needed at this point in the paper, before any math?
  - **The Obvious Approach:** What would someone try first, and where does it fail?
  - **The Key Idea:** In plain language, what insight fixes that failure?
  - **Formal Version:** Restate the equation in LaTeX, or the algorithm as short numbered steps, with its number in the paper. Define every symbol and flag any you cannot read.
  - **Why This Form:** Connect each term or step to the key idea. What breaks if it is removed or changed? Why this over common alternatives?
  - **Worked Example:** Use small numbers for an equation, or trace a small input through an algorithm.
  - **Cost & Assumptions:** What must be true for it to work, and what are its time and memory costs, if relevant?

At **deep**, fill in any derivation steps the paper skips. At **standard**, state in plain words what the derivation shows, and leave out the steps. If the authors do not say why they chose something, say so, then give the likely reason as Assistant's explanation. Never present a guess as the authors' reasoning.

### Implications and Future Work
  - **Future Work:** What are the broader impacts? How does this affect the field and what related future work may be important or interesting? Separate the authors' ideas from your own. 