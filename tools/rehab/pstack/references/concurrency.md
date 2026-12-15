# Separate writers before adding locks

List actors, shared keys, reads and writes, and the invariant after any interleaving. Try separate per-job outputs with one publisher, immutable snapshots or partitioning by owner. For unavoidable sharing, choose the smallest atomic operation covering every writer. Identify the instant a write becomes visible. A process-local lock cannot coordinate other hosts.

For retries, assign a stable operation ID before the first attempt. Persist the ID, payload identity and result atomically with the local effect. Reject reuse with different input. For external effects use durable delivery and downstream deduplication or reconciliation. A crash after remote success can leave local status unknown.

Example. Two workers claim the same job. Pause both after reading "ready", then release them together. A conditional update from ready to claimed must give exactly one winner. Expire that claim and verify the old worker's token cannot finalize the replacement's work.

Inject interruption before commit and after commit before acknowledgment. Retry with the same ID, then a distinct one. Inspect durable effects, returned results and eventual progress. Check that unrelated keys still progress and that a lost owner cannot block recovery indefinitely.
