# Review beyond the diff

Compare the intended base and proposed change. Name the observable contract that changed and the single assumption most likely to make the change safe. Try to disprove it. Trace callers in both directions, including registrations, defaults, persisted values, generated bindings and consumers on older releases. Inspect pinned dependency behavior and local patches when the answer depends on a library.

For each suspected failure, walk a concrete input through reachable branches. Look for an earlier guard or later recovery. Exercise the real boundary in an isolated fixture when authorized. Compare with the base to distinguish regressions from existing issues.

Example. A serializer now omits empty lists. The safety claim is that all readers default missing fields to empty. Feed its actual output to the oldest supported reader. A reader that treats absence as "leave unchanged" can silently retain removed items. Check the resulting state even if decoding succeeds.

Lead with confirmed findings in severity order. Give location, triggering conditions, consequence, evidence and a focused remedy or test. Separate speculative risks and missing coverage. If clean, name the paths checked and the strongest remaining uncertainty.
