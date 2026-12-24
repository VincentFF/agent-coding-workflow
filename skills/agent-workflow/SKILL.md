---
name: agent-workflow
description: Execute an issue decision through implementation, independent review, long-term document merging and final acceptance.
disable-model-invocation: true
license: MIT
---

# Agent Workflow

Follow the [execution mode](../workflow-bootstrap/SKILL.md#choose-the-execution-mode) selected by the main agent. For review only, use the reviewer controls and [code-review](../code-review/SKILL.md) on the existing candidate. For team execution, deliver the approved scope without replanning settled decisions.

- **Main agent** owns coordination, authorization interpretation, user communication, long-term document synchronization, final validation assignment, and acceptance.
- **`implementer`** owns assigned implementation and development proof under [tdd](../tdd/SKILL.md).
- **`code-reviewer`** independently reviews the stable candidate under [code-review](../code-review/SKILL.md).
- **`oracle`** is used only for a defined technical question, not as a routine stage.

Reading or editing this skill does not itself authorize delegation.

## Entry

Read the project intake, issue body (when tracked), acceptance criteria, actual approval and relevant current Spec, Design or ADR sections. Identify the changed and preserved guarantees and prerequisites. Do not infer authorization from an issue's existence. Apply [execution handoff](references/execution.md) for skill paths, context isolation, evidence and recovery. For review only, skip implementation, document edits and acceptance; send the stable candidate to the reviewer and return its findings.

## Implement and Review

In team execution, the main agent delegates implementation and repairs to a separate `implementer` subagent and review of the stable candidate to an independent `code-reviewer` subagent. The main agent must not take over implementation to save handoff time.

Use one `implementer` for related tasks in sequence by default. Parallelize only when tasks can be independently implemented and verified within exclusive write boundaries with real benefit; isolate worktrees when needed and name an integration owner. Each worktree has one writer at a time; explicitly transfer write ownership before integration, main-agent edits, or review.

1. The `implementer` completes approved tasks under TDD (non-behavior tasks use fact checks) and hands off passing focused checks for that candidate before independent review. The main agent checks completeness against the issue criteria.
2. Before independent review, the main agent merges affected long-term documents under [spec-writing](../spec-writing/SKILL.md), [design-writing](../design-writing/SKILL.md), and [prd-writing](../prd-writing/SKILL.md), updating affected README sections as needed. Keep undelivered targets distinct, resolve overlap with concurrent deliveries, and never narrow a contract to hide partial delivery. Do not edit a tree under active review.
3. Launch independent review on the stable candidate. Start applicable final checks at the same time if they do not modify the candidate or compete with review for fixtures. Send implementation defects back to the same `implementer` for repair and affected validation, then return repairs to the same `code-reviewer` for focused rereview. An earlier focused review is allowed when useful; later document diffs also receive affected rereview.
4. Continue while new evidence and a testable hypothesis support progress. Never downgrade a real defect because it is hard to fix. If a dispute requires a user decision, repair has no viable hypothesis, or independent review cannot be established, preserve findings and report the specific blocker.

Complete review when assigned results and evidence are available, write ownership has returned to the main agent, no relevant implementation defect or contract blocker remains, and final long-term merge diffs have been reviewed.

## Accept and Close Out

Run the delivery's required final validation under [Validation Responsibilities](references/execution.md#validation-responsibilities). A failed or unavailable required check prevents acceptance. Reuse adequate development/review evidence for unchanged inputs instead of repeating full suites per role.

Acceptance requires agreement of delivered scope, independent review when required, applicable validation, and document synchronization. A `code-reviewer` conclusion is not acceptance or publishing authority. Record the candidate, results and limitations under [Current Reporting](#current-reporting).

Before reporting closeout, the main agent applies the [handoff check](../workflow-bootstrap/SKILL.md#before-handoff) and [issue closeout rules](../workflow-bootstrap/SKILL.md#close-the-issue). Route any resulting document changes through focused review.

Local commits follow applicable policy; push, PR, deployment, and destructive cleanup retain their own authorization. Preserve evidence and in-progress work on failure; do not fall back to self-implementation without matching authorization.

## Runtime Controls

Use the runtime's subagent mechanism to create an agent for the required role, supplying its responsibilities, applicable skills, and [focused handoff](references/execution.md). A matching configured role may be used when available, but is not required. Do not install plugins or alter user role/model configuration as preflight.

Use the host's authorized configuration. Map the reviewer responsibility to the installed `code-reviewer` role or the project's documented equivalent. Do not change model, permissions or context settings to work around a missing capability.

A role name or prompt does not prove the effective model, tools, permissions, or context isolation. Verify task-required controls through the runtime. If a required control cannot be satisfied, report the exact capability gap and leave the affected gate unresolved.

## Current Reporting

Maintain one current user-facing conclusion in the PR (or the candidate handoff before PR creation): delivered scope, candidate identity, applicable checks and results, limitations or approved exceptions, and evidence pointers. Keep detailed logs, failures, and repair chronology in runtime artifacts. Label machine-local temporary evidence as local.

Reflect actual current dispositions when prior findings are superseded. Where orchestration tooling exposes structured results, derive pass/fail branches from actual outcomes rather than hardcoded empty lists or stale reports. Notify meaningful progress, findings, and blockers without presenting running work as complete; ask the user only for unresolved decisions that change the next action.

For optional maintenance trials see [scenarios](references/scenarios.md); for attribution see [sources](references/sources.md).
