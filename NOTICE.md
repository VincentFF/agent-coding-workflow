# Sources and licenses

`agent-coding-workflow` combines adaptations of MIT-licensed skills and references with an original workflow for planning, delivery, review, and installation.

## Upstream sources

### mattpocock/skills

The following skills adapt [mattpocock/skills](https://github.com/mattpocock/skills/tree/f3fc5632f401156837ee3872f14fe33ccf1024ea) at revision `f3fc5632f401156837ee3872f14fe33ccf1024ea` under the MIT license.

| Local skill | Upstream source |
| --- | --- |
| `workflow-bootstrap` | `to-spec`, `to-tickets` |
| `agent-workflow` | `implement`, `implement-spec` |
| `tdd` | `tdd` and its testing and mocking references |
| `code-review` | `code-review` |
| `codebase-design` | `codebase-design` and its references |
| `domain-modeling` | `domain-modeling` and its ADR and glossary formats |
| `grilling` | `grilling` |

See the [workflow source notes](skills/agent-workflow/references/sources.md) for retained methods and local changes, and the [original MIT license](skills/agent-workflow/references/UPSTREAM-LICENSE).

### Everything Claude Code (ECC)

Seven specialist skills and five review and recovery references adapt [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/b38be6a7f6350964d59328b52f0624e1d1d552d1) at revision `b38be6a7f6350964d59328b52f0624e1d1d552d1` under the MIT license.

| Local skill or reference | Upstream source |
| --- | --- |
| `golang-patterns` | `skills/golang-patterns/SKILL.md` |
| `golang-testing` | `skills/golang-testing/SKILL.md` |
| `postgres-patterns` | `skills/postgres-patterns/SKILL.md` (Supabase team MIT attribution retained) |
| `database-migrations` | `skills/database-migrations/SKILL.md` |
| `error-handling` (including Go and TypeScript references) | `skills/error-handling/SKILL.md` |
| `cost-aware-llm-pipeline` | `skills/cost-aware-llm-pipeline/SKILL.md` |
| `prompt-caching-strategy` | `skills/prompt-caching-strategy/SKILL.md` (cyberspace-cs attribution retained) |
| `code-review/references/go-review.md` | `agents/go-reviewer.md` |
| `code-review/references/silent-failures.md` | `agents/silent-failure-hunter.md` |
| `code-review/references/postgres-review.md` | `agents/database-reviewer.md` (Supabase team MIT attribution retained) |
| `code-review/references/output-evaluation.md` | `agents/agent-evaluator.md` and `skills/agent-self-evaluation/` |
| `tdd/references/go-build-recovery.md` | `agents/go-build-resolver.md` |

See the [ECC source notes](skills/agent-workflow/references/ecc-sources.md) for retained methods, local changes, and maintenance guidance, and the [original MIT license](skills/agent-workflow/references/ECC-UPSTREAM-LICENSE).

## Original contributions

This project developed the following independently of the upstream sources:

- The `prd-writing`, `spec-writing`, and `design-writing` skills.
- The distinction between proposed behavior and the current Spec, and the rules for merging delivered guarantees into the Spec.
- The division of responsibilities between issues and PRs, risk-based execution modes, and the check for lessons learned before handoff.
- The installation protocol, distribution manifest, subagent handoff rules, and project profile template.

## Use in other projects

This project describes working methods. It does not supply application-specific rules, model choices, or credentials. Adopting projects retain their own security, authorization, and verification requirements. Installation does not relax those requirements.
