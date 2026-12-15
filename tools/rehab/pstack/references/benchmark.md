# Audit a performance claim

Before measuring, predict the limiting resource, expected range and user-visible improvement. Define units, timed region, dataset, concurrency, build flags, warmup and success criteria. Compare equally tuned release configurations. Keep cold and warm runs separate. Profile separately from reported timings.

Count completed correct work inside the timer. Await deferred writes, inspect output values, count errors and retries, and check whether caching skipped work. Compare claimed throughput with physical bounds. For example, 2,000 reads/s of 1 MiB each implies about 2 GiB/s. On a 500 MiB/s disk investigate cache hits, compression or missing reads.

When practical run at least five trials per variant, alternating A and B on the same host. Retain raw samples. Report median and spread, failures, environmental drift and enough workload detail to reproduce. Use adequate request counts for tail percentiles. If the difference is comparable to noise, leave the claim open.

Ask what prevents another doubling. Vary one suspected limiter and predict how the result should move. Pair the microbenchmark with the end-to-end operation. Halving a 10 ms step in a 100 ms request saves at most 5 ms when everything else is unchanged.
