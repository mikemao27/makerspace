# Code Review Checklist

Use this alongside `SKILL.md`. Judge code on whether it improves the overall health of the codebase and matches local conventions.

## Context & Scope
- [ ] **Intent & Specification Match**: The diff fulfills the stated goals without adding un-requested scope creep.
- [ ] **Right-sized Change**: The changes are focused enough to review in one sitting. Split large/multi-concern changes.
- [ ] **Refactors Separated**: Structural renames and code moves aren't tangled with new behavior.
- [ ] **Clean Ref Verified**: Any test/probe claims match a clean checkout (`git status --short`, `git rev-parse HEAD`).

## Functionality & Correctness
- [ ] **Behavioral Tests**: The tests verify intended code behavior and check for edge cases (e.g. null, empty, and boundary values, concurrency, race conditions), not just implementation details.
- [ ] **Mutations:** Flipping a condition/operator makes at least one test fail. 
- [ ] **Regression Tests Included**: Bug fixes add or update coverage for the failure mode.
- [ ] **Boundaries & Errors**: External inputs are validated once at entry. There are no silent fallbacks or swallowed errors (use `/harden` for a deep audit).

## Readability & Simplicity
- [ ] **Simplicity**: Code is no more complex or over-engineered than necessary. No relocated-only complexity or bolted-on conditionals.
- [ ] **Module Boundaries**: No feature logic leaks into shared modules. Utilizes helper-methods to avoid duplicate code.
- [ ] **Naming & Comments**: Concise and descriptive naming consistent with project conventions. Comments are written in understandable English to explain *why* code exists (not *what* the code does, unless it is a regular expression or a complex algorithm). Stale comments and untracked `TODO`s are gone.
- [ ] **Dead Code Removal**: Dead code (unused helpers, imports, shims) are flagged for removal.
- [ ] **Organization**: Code is logically organized.

## Architecture & Design
- [ ] **Existing Patterns**: Code changes follow existing patterns. If they introduce new patterns, are they justified?
- [ ] **Dependencies**: Trusted dependencies with no known vulnerabilities. No circular dependencies
- [ ] **Abstraction**: Abstraction levels are appropriate and all abstractions earn their complexity.
- [ ] **Type Boundaries**: Type boundaries are explicit.

## Security & Performance
- [ ] **Authentication & Data Safety**: Authentication is checked. Queries are parameterized. Outputs are encoded. There are no secrets in code/logs. External data is treated as untrusted.
- [ ] **Performance**: No N+1 queries, unbounded loops/fetches, or missing pagination. No synchronous operations that should be async, un-necessary re-renders in UI components, or large objects created on hot paths.

## Sign-Off & Reports
- [ ] **Severity Labels Applied**: Required, `CRITICAL`, `OPTIONAL`/`CONSIDER`, `NIT`, `FYI`.
- [ ] **Pre-existing vs. Regression Separated**: Base defects aren't misattributed to this diff.
- [ ] **Emergencies**: If emergency-flagged, only critical/rollback gates block the merge. A follow-up review is tracked.