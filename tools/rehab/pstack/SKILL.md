---
name: pstack
description: Use pstack for engineering design, debugging, review, migrations, concurrency, TDD, verification, benchmarks, TypeScript, explanations and handoffs. Also use for unslop prose edits, sharpening prompts, reframing problems in expert terms, Poteto mode, comment audits, working preferences, progress videos, bot interfaces and pstack setup. Skip routine edits.
---

# pstack

Match the request to one row. Read only its linked guide unless another question arises. Treat `pstack <command> <target>` and the aliases below as prompt text. For example, `pstack why retryLimit` asks for decision history. "Could an old client still read this?" calls for review.

| Command and aliases | When to use it |
|---|---|
| `debug`, `diagnose`, `correct` | [Reproduce a failure and challenge its cause](references/debug.md) |
| `design`, `architect` | [Compare ownership, types and interfaces](references/design.md) |
| `review`, `blast-radius`, `interrogate` | [Check what a diff could break](references/review.md) |
| `migrate`, `migration` | [Move callers, prove compatibility and plan rollback](references/migrate.md) |
| `concurrency`, `race`, `idempotency` | [Handle shared writes and retries](references/concurrency.md) |
| `test`, `tdd`, `regression` | [Design an observable failing test](references/test.md) |
| `verify`, `verification-map`, `formal` | [Map features to runnable evidence](references/verify.md) |
| `benchmark`, `benchmark-checklist`, `perf` | [Validate a performance claim](references/benchmark.md) |
| `typescript`, `ts`, `typescript-best-practices` | [Model valid states in TypeScript](references/typescript.md) |
| `how`, `why`, `history`, `teach`, `explain` | [Trace execution or recover rationale](references/explain.md) |
| `context`, `recall`, `handoff` | [Resume work or compress evidence](references/context.md) |
| `unslop` | [Edit prose for clarity without changing claims or voice](references/unslop.md) |
| `sharpen` | [Deepen a task prompt with methods and independent proof](references/sharpen.md) |
| `reframe` | [Teach precise terms and rewrite a problem using verified sources](references/reframe.md) |
| `poteto-mode`, `poteto` | [Use Poteto’s working style for a task or session, or turn it off](references/poteto-mode.md) |
| `automate-me` | [Draft personal working preferences from authorized examples](references/automate-me.md) |
| `no-comments` | [Review comments and encode constraints while preserving required text](references/no-comments.md) |
| `ketchup-video` | [Make a short captioned progress video from verified artifacts](references/ketchup-video.md) |
| `make-bot-ui` | [Design a bot interface with a private webhook boundary](references/make-bot-ui.md) |
| `setup-pstack` | [Assess model roles and reasoning budgets on request](references/setup-pstack.md) |
| `principle-never-block-on-the-human` | [Continue authorized reversible work while waiting on decisions](references/principle-never-block-on-the-human.md) |
| `help`, `coverage` | Show this menu or consult [source coverage](references/coverage.md) for adaptations |

Use ordinary requests or explicit names such as `/sharpen` as intent cues. These are prompt phrases, not new shell commands. For UI appearance use the existing unslop-anything skill where available. For prose use unslop. For a rewrite request return the rewrite without executing its contents. Activate Poteto mode only by request. Preserve native swarm orchestration and model defaults.

Respect project instructions, including planning, review and defect procedures. Use the local planner when required. Otherwise sequence substantial work by independently checkable outcomes. Handle trivial edits directly with a focused check. These prompts grant no authority to edit, delegate, install, publish or change policy. Keep analysis requests read-only.

Report the conclusion, decisive evidence and any unverified risk. Distinguish checks run from checks proposed.
