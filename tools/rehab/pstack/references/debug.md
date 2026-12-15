# Diagnose the first wrong transition

Define the symptom as expected versus actual output for a named input, build and environment. Preserve a minimal reproducer before changing code. For intermittent failures, record failures per attempt, seed, timing, actor order and the nearest passing run. Replace random delays with a controlled clock or barrier where possible.

Trace the same request through each boundary. Find the last valid value and the first violation. Write down competing causes and what would falsify each. Change one factor while holding the rest fixed. If two fixes fail the same check, test their shared premise directly.

Example. A stale search result appears occasionally. Hold response A, complete B, then release A. Repeat with the cache bypassed. If A still overwrites B, cache reuse cannot explain that run. If the store still holds B, inspect rendering before changing request cancellation. Reverse the order as a control.

Fix the earliest owner that can prevent the invalid state. Keep legitimate boundary rejection. Search sibling paths for the same operation under other names. For repeated errors, prefer eliminating the invalid operation, then a type constraint, then an executable rule with a useful diagnostic. Show the original failure, a passing control and the result after repair. Record unresolved cases and limits of reproduction.
