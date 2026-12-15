# Explain how and why

For **how**, trace one real input from entry point to visible effect. Name the owner of each state transition, where data changes shape, which work is deferred and where failures surface. Cite a few decisive source locations. For placement questions, compare a neighboring feature and the direction of dependencies.

For **why** or **history**, locate the introduction and later changes. Where Git is available, use focused read-only history such as `git log -S'retryLimit' -- path` and inspect the relevant patches. Follow renames and consult available decision records, linked discussions and measurements. Distinguish what authors documented, what the implementation implies and what remains unknown.

Example. A test proves retries stop after three attempts. A change note says retries were capped to limit queue growth. Neither explains why three was optimal. Cite each separately and identify the missing workload data.

For **teach** or **explain**, start with the reader's task, show the normal path and one surprising edge, then connect the documented tradeoff. Define terms on first use. End with a small prediction the reader can verify, such as what happens when the third attempt succeeds.
