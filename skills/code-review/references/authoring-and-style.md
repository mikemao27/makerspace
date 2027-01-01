# Authoring, Change Sizing & Dependency Hygiene

Use this alongside `SKILL.md` when preparing changes for code-review or asking an author to split/clean up a diff. This is based on Google's developer best practices.

## Change Sizing & Splitting
- [ ] **Target Size**: Aim for ~100 changed lines (ideal) per code-review. ~300 lines is acceptable if it is one logical change. Flag code changes that are ~1000+ lines for splitting.
- [ ] **Watch Total File Size**: Around ~1000 total lines in a single file is a signal to take a closer look as to whether the file should be decomposed into smaller sections before piling more onto an already-large file.
- [ ] **One Logical Change**: Addresses one self-contained concern, includes its tests, and leaves the system functional after submit.
- [ ] **Separate Refactors from Behavior**: Structural moves/renames go in their own CL/PR rather than being mixed with new features.
- [ ] **Acceptable Large Changes**: Complete file deletions and automated refactorings where the reviewer verifies intent rather than every line.
- [ ] **Splitting Strategies**: If a set of code changes need splitting, follow the following strategies:
  - *Stack*: Small base change, follow-up built on top (sequential dependencies).
  - *By File Group*: Separate changes needing different reviewers (cross-cutting concerns).
  - *Horizontal*: Shared code/stubs first, consumers second (layered architecture).
  - *Vertical*: Smaller full-stack slices (feature work).

## CL & PR Descriptions
- [ ] **First Line**: A short, imperative, standalone summary of the changes made to the codebase (e.g., *"Delete the FizzBuzz RPC"*, not *"Deleting..."* or *"Fix Bug"*).
- [ ] **Body**: Explains *what* is changing and *why*, including non-obvious context, trade-offs, shortcomings, and links to bugs/docs/benchmarks, and tests run (with the results).
- [ ] **Avoid Anti-patterns**: No *"Fix build"*, *"Add patch"*, *"Moving code from A to B"*, *"Phase 1"*, or *"Add Convenience Functions"* as such CLs and PRs are non-descriptive.

## Dependencies
- [ ] **New Dependency Justification**: Confirm the existing stack and dependencies can't solve it. Check size/bundle impact, maintenance health, known advisories, and license compatibility.
- [ ] **Upgrades Isolated**: One dependency per change (avoid bulk "bump dependencies" PRs, so causes and reverts stay clean).
- [ ] **Changelog & Lockfile**: Read the changelog/migration notes. Commit and review the lockfile diff, never hand-edit it.
- [ ] **Verified Green**: The test suite passes before and after. Add tests first if the coverage around the dependency is thin.

## Style Guide Precedence
1. **Repository Conventions First**: Follow existing `.editorconfig`, linter/formatter configs, `CONTRIBUTING.md`, and local patterns.
2. **Google Style Guide as Tie-breaker**: Apply Google's language style guides (`https://google.github.io/styleguide/`) only when the repository has no established convention for that language.
3. **Don't Waste Time**: Automated formatters own formatting. Label non-mandatory style notes with `NIT` so authors know they are not critical issues in a code-review and that they can ignore them.