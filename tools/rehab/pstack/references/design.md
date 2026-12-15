# Design from the caller inward

Name the user action, expected result and failure the user must recover from. Trace the current path across entry point, domain, storage and downstream readers. Identify who owns each mutable fact. Ask what the design would look like if the new requirement had always existed.

For a consequential choice, sketch two plausible shapes using actual signatures, state variants and module boundaries. Run the same success, cancellation and retry through both. Compare how many facts each caller must know, how many places can disagree and how a change reaches tests. Prototype the disputed property if code inspection cannot settle it.

Example. For resumable uploads compare callers orchestrating three storage methods with a session owning `append(offset, bytes)` and `finish()`. If two clients may resume, the session still needs an atomic offset check in storage. Demonstrate that a stale append cannot advance the offset.

Choose the smallest shape that preserves the invariant. Identify redundant paths safe to remove and contracts that must remain. Sequence a thin working slice, its failure path and remaining callers. Give each slice an observable exit check. Revisit the choice if implementation starts duplicating decisions.
