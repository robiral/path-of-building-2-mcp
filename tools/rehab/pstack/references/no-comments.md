# Review comments and claimed constraints

Use the requested files or diff. Otherwise compare with the project base branch (default main), including working tree edits. Keep review-only requests read-only. Follow project comment exceptions and native review rules. Use a fresh reviewer when authorized and required, otherwise make a separate comment-only pass.

1. Record each location, reason and proposed disposition. Keep required notices, public documentation, tool directives and proven external constraints. Flag narration, stale workarounds and surprising code under our control. Trace "IMPORTANT" and "do not remove" through the symbol and [history](explain.md). Inspect scoped lint and TypeScript suppressions, especially ones hiding correctness or safety failures.
2. Audit findings against the diff. Reject scope escapes, application edits during review, unsupported exceptions and mistaken deletions. Restore only your own mistaken edits. Repeat a rejected pass once with the failure named. Report a second rejection as unresolved.
3. When edits are authorized, remove redundant comments and fix accepted causes in scope. Drop a dead parameter or use the real API. For structural fixes, make one [design sketch](design.md) first. Verify before removing suppressions. Preserve unresolved safety information.
4. Offer the cheapest type, test, runtime check or lint for a claimed constraint. Require approval for a new enforcement mechanism, including advance approval unattended. Verify the encoding before removing its reminder. Report open constraints and out-of-scope causes.

Example. For "never rename this key", trace the consuming client. If approved, test the serialized key and show a rename fails. Rerun scoped lint, type checks and behavior tests. Report counts removed and restored, reruns, design decisions, fixes, offers, enforcement and remaining risks.
