# Sharpen a prompt

Keep the same deliverable, scope, audience and constraints. Answer these four questions explicitly before rewriting.

1. What would a top professional in this field do here that the request leaves out?
2. What is the rawest material they would start from, before anyone summarized it?
3. Which specific methods and tools would they use on that material?
4. What independent evidence would show the result is right, beyond either person's opinion?

Return a ready-to-use prompt incorporating all four answers. Require a small prototype for each choice an experiment can settle. Compare options on the same inputs, report observations and recommend one on that evidence. Reserve irreducible product and preference decisions for the user. Name missing inputs. A prompt rewrite alone authorizes no experiments.

Example. For "speed up export", an expert would isolate the slow stage, start with the original files and traces, profile CPU and I/O, and compare elapsed time and output equivalence. Rewrite as "Profile export on the supplied files. Prototype the viable fixes for the slowest stage. Repeat under identical conditions and compare timings and decoded output with baseline. Recommend the fastest equivalent result. Leave any quality tradeoff to me."

Check that a third party can reproduce the comparison and reject a faster but incorrect export. Remove any extra deliverable.
