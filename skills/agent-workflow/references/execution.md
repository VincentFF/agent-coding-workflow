# Execution Handoff

This reference owns handoff, evidence and recovery details. The workflow owns progression; tdd, code-review and writing skills own their specialist methods. Use the issue and runtime handoffs rather than extra ledgers.

## Skill Paths

Resolve skill files from the actual project collection and supply readable absolute paths. An implementer receives tdd; a reviewer receives code-review and any writing-skill paths its assigned review requires. Each subagent reads its assignment, project instructions, applicable skills and original contracts. A name, summary or claim of loading is not a substitute for required text. On an unreadable source, report the path and block affected work; do not install tools or change harness configuration as preflight.

Select task-specific skills through the [task methods navigation](task-methods.md), then hand off their resolved absolute SKILL.md paths and only the applicable reference paths. A Go implementation task typically needs golang-patterns, golang-testing, and error-handling's Go reference; the reviewer additionally receives go-review and silent-failures for corresponding doubts. A SQL migration needs postgres-patterns, database-migrations, and postgres-review; TypeScript errors need only error-handling's TypeScript reference and relevant silent-failure checks. LLM cost or cache paths are conditional on the actual question. Do not pass an entire library merely because it exists. Existing tdd, code-review, and design-writing entry points reach these methods for implementer, reviewer, and oracle roles; they are not new agent roles or automatic dispatch rules.

## Context Boundaries

Continue the same implementer where useful and send incremental tasks/results. A new agent receives a focused handoff, with relevant prior investigation when it avoids rediscovery; scope and authorization remain unchanged.

The first `reviewer` starts without inherited parent conversation through the runtime's actual context controls and reads original contracts. Asking it to ignore inherited history is insufficient. Keep it read-only and the candidate stable; checks that write generated files belong to a writer or isolated environment. If required isolation is unavailable, report the review gate unresolved. Follow-up review retains the original baseline, scope and findings while receiving only new diffs/evidence.

## New Implementer

Provide only what the assigned task needs:

- Goal, completion conditions, dependencies and required validation.
- Repo/worktree, fixed delivery baseline, allowed write scope and current write owner.
- Issue link, decision and acceptance criteria for tracked work, applicable proposed contract/PRD/Design and relevant current/source clauses, with approval basis.
- Absolute tdd path, necessary code pointers and existing evidence location.

Return implemented outcomes, changed scope, actual commands/results, proof limits and unresolved gaps. Detailed red/green evidence stays in runtime artifacts. Local choices are the implementer's; consequential contract changes return to the main agent.

## Reviewer

Provide the original issue and approval sources for tracked work, applicable contracts and preserved current guarantees, fixed comparison baseline, final candidate and complete changed scope (including commits, uncommitted changes and relevant untracked files). Include implementer evidence as claims, specific doubts and the absolute code-review path, plus conditional writing-skill paths. Identify target contracts versus final main-document merge diffs.

The reviewer returns findings with sources and evidence, separate Spec/Standards conclusions under code-review, and pending closeout obligations. Continuation sends affected diffs, original unresolved findings and new evidence; it does not erase the baseline-to-candidate review scope. Passing review does not establish main-agent acceptance.

## Oracle

Give the specific question, relevant constraints, source locations and applicable methods. Request a read-only comparison of evidence, assumptions, tradeoffs and a recommendation. The oracle does not write files, approve decisions or replace the independent reviewer.

## Validation Responsibilities

Assign each required check against the issue's acceptance criteria (or the explicit scope of an incidental chore). In direct execution the main agent owns development proof and final validation. Explicit project and delivery commitments take precedence; each required check has an owner and result before acceptance.

| Role | Responsibility |
| --- | --- |
| implementer | TDD, affected-package/static checks and real-boundary proof required for task delivery |
| reviewer | Independently inspect contracts, complete changes and evidence; reproduce concrete doubts with focused checks rather than rerunning every suite by default |
| Main agent | Check handoff completeness and evidence applicability, perform the delivery's required final validation and closeout |

Evidence must answer: which candidate was checked, what actually ran and resulted, what it proves and what remains unproven. A fixed commit is adequate for a stable committed candidate; dirty trees need reliable content identity covering relevant untracked inputs. Reuse adequate existing runner/handoff records. Record dependent binaries, versions or external configuration when material; a source hash alone proves neither equivalent runtime inputs nor correct behavior. No snapshot per role or mandatory JSON report is required.

Changed implementation invalidates affected behavior checks and review. Changed tests/runners/dependencies/build/environment inputs require reassessing coverage and rerunning affected proof. Faithful document merging needs source/meaning comparison, affected-reference/patch inspection and focused review of final merge diffs; it does not require unrelated implementation reruns unless consumed inputs or semantics changed. With uncertain impact or doubtful evidence, expand validation to resolve the actual concern. Retained results keep their original candidate labels rather than pretending to be new runs.

Check cheap environment and fixture prerequisites before expensive runs; sequence competing resource-heavy checks. Never weaken behavioral deadlines to fit a runner timeout. Investigate reported baseline failures, establish their scope and cause, and keep them visible without automatically expanding task scope.

No quota reduces required checks. No role repeats full validation solely to demonstrate activity.

## Issues and Recovery

| Issue | Main-agent action |
| --- | --- |
| Settled requirement violated | Send a defect to implementer; validate and review the repair |
| Product goal/scope/tradeoff is missing | Coordinate the necessary product clarification without reopening settled requirements |
| Target behavior is incomplete or conflicting | Resolve the issue decision and obtain required approval before dependent implementation |
| Consequential structure must change | Coordinate the affected design and required decision |
| Local implementation choice | Leave it with implementer |
| Delivery/acceptance scope changes | Update the issue decision and confirm affected scope; never hide partial delivery |
| No useful next hypothesis, or a dispute needs a user decision | Preserve attempts/evidence and report the specific decision/blocker; new evidence may justify continuation |
| Required check failed or unavailable | Keep acceptance blocked, report actual result and owner, and resolve or obtain an authorized exception |
| Agent, tool or isolation failure | Preserve work and partial results, report the failed action and use only recovery methods already authorized; no silent role/model/method substitution |

Do not infer failure from a healthy long-running check. Preserve delegated scope and authorized runtime settings; publishing and destructive cleanup remain separately authorized. Preserve evidence through review, acceptance and recovery, and redact sensitive values.

A short recovery checkpoint is needed when replacing an agent, pausing, resuming interrupted work or integrating parallel work: record repo/worktree, ownership, completed/pending work, candidate/evidence, unresolved findings and next hypothesis/action. A replacement verifies the tree and ownership before writing. Normal continuation sends deltas, not a fresh full checkpoint each turn. Transfer write ownership explicitly; each worktree has one writer and no writer races a read-only review.
