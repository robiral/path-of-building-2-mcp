# Tests that distinguish a fix

For TDD or a cheap regression target, choose the narrowest existing harness that crosses the failing boundary. Express setup, action and observable result in domain terms. Prefer direct values, persisted state or user-visible output. Mock only dependencies that must be controlled. Keep implementation call order out of assertions unless ordering itself is the contract.

Run the new case on the broken path. Confirm it fails for the expected semantic reason. A setup exception, missing fixture or already-green test gives no such proof. Adjust the reproducer first. Make the smallest authorized repair, rerun that case and adjacent controls, then refactor with the checks green.

Example. Submit one event twice. Assert one durable receipt and identical responses. Submit two distinct IDs with identical bodies and expect two receipts. This catches both duplicate processing and accidental deduplication by content. A check on handler call count misses both.

If testing after the fix, restore the fault only in an isolated copy or inject an equivalent bad input and confirm the assertion detects it. If automation is unavailable, give exact manual steps, observed values and remaining gaps. Never claim a red run you did not see.
