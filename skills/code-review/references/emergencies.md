# Emergencies

Use alongside `SKILL.md` when a change is marked as an emergency.

## Emergency Reviews
An emergency is a change when the **speed of rolling out code changes outweighs polish** (typically fixing a major production outage or reverting a broken release). A looming feature deadline is *not* an emergency.

- [ ] **Verify An Emergency**: Confirm the urgency and impact of the code changes justify a narrowed review.
- [ ] **Narrow the Gate:** Check only critical correctness, security/data-loss risks, and clean rollback safety.
- [ ] **Approve Fast:** Do not block on style, naming, refactoring, or minor structural nits.
- [ ] **Require Follow-up:** Track a post-incident cleanup/full review issue, so temporary shortcuts don't become permanent debt.