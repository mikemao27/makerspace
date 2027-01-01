# Makerspace: A Meaningful Skills Repository

These are my LLM and agent skills that I use every day. They cover a multitude of applications beyond engineering to productivity and everyday tasks. 

Large skills repositories have a lot to offer, but it can be hard to know where to start. **makerspace** takes a different approach (opting for a small set of skills where each solves a problem that I've run into). If a skill didn't feel purposeful for me, I didn't include it in this repository.

There is a sense that AI produces a lot of slop. Part of that is due to factors beyond our control such as how the LLM is trained (the diversity of the training data, and how it is pre-trained and post-trained can impact downstream performance) or the model context. Furthermore, prompting can be an art and LLMs can be especially picky. 

With these skills, you can go deep on one agent and trust it to produce high-quality, verifiable outputs regardless of your level of expertise or parallelize across multiple agents.

Star it, fork this repository, improve it, and make it your own! PRs and GitHub issues are welcome and encouraged.

## Why Use Skills at All?
These skills are largely built to help with productivity and everyday pain points that plague us all. Oftentimes, we will encounter issues where we assume that the AI has understood what we've asked for, but upon seeing what it has built, we realize that our expectations couldn't have been further apart. Skills like [`/scrutinize`](./skills/scrutinize/SKILL.md) handles that perfectly (allowing you and your agent to initiate a **grilling session** and align your expectations before building). 

Another worry is that the outputs are too verbose. It has been shown that LLMs often prefer the longer response regardless of response quality. Hence, many outputs may seem too verbose or lack the exact formatting you desire. The fix is a set of shared expectations or even a set of specifications on how you want certain output formats ([`/summarize`](./skills/summarize/SKILL.md) and [`/explain-research`](./skills/explain-research/SKILL.md)).

To ensure that generated code works, skills provide LLMs with tools to help verify that the code works as intended and meets all expectations.

> [!IMPORTANT]
> Think of skills as a tool-box. And like any tool-box, too many tools leads to unwanted clutter. The skills here are meant to be purposeful.

## Installation Instructions
Installation instructions are coming soon!

## Skills Guide
The skills included in this repository are as follows (organized by category alongside a brief explanation as to their purpose). A **user-invoked** skill is meant to only be called (invoked) by the user by entering them as part of your prompt (`/skill-name`). In contrast, a **model-invoked** skill can be invoked by either the user, or the LLM.

### Productivity Skills
**User Invoked**:
* [`/summarize`](./skills/summarize/SKILL.md): Summarize any document.
* [`/explain-research`](./skills/explain-research/SKILL.md): This is [`/summarize`](./skills/summarize/SKILL.md), but specialized for research papers and other technical works. 
* [`/handoff`](./skills/handoff/SKILL.md): Generates a handoff document of the current session so that work can be resumed from a different interfaces or LLMs.

### Development Skills
**Model Invoked**:
* [`/scrutinize`](./skills/scrutinize/SKILL.md): Stress-tests any plans, proposals, or designs with the user before implementation.
* [`/harden`](./skills/harden/SKILL.md): Find and prevent unhandled errors ("gacks"). 
* [`/code-review`](./skills/code-review/SKILL.md): Performs a code-review of the CL.

> [!NOTE]
> Anthropic already has a `/code-review` skill. As such, if the **makerspace** `/code-review` skill is copied into Claude, then it will overwrite the pre-existing Claude skill. If **makerspace** is installed as a plugin, then both `/code-review` skills will exist, with the **makerspace** one listed as `/makerspace:code-review`.

## Credits
- `/code-review` is adapted from [Addy Osmani's agent-skills Repository](https://github.com/addyosmani/agent-skills) (MIT) and draws on [Google's Engineering Practices](https://google.github.io/eng-practices/).
- The idea for this repository came from [Matt Pocock's skills Repository](https://github.com/mattpocock/skills) and [Lauren Tan's pstack Repository](https://github.com/cursor/plugins/tree/main/pstack).

## License
This repository operates under an MIT license.