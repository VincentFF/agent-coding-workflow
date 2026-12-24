---
name: workflow-bootstrap
description: Plan or resume delivery, check issue readiness, choose direct, team or review-only work, and route decisions, evidence and document updates.
license: MIT
---

# Project Workflow

Read project instructions and `.agents/project-workflow.md` first. Use the project's actual document owners, permissions, validation and tracker rules. Resolve relative skill links from this file. Read only applicable methods and original sources. Report an unreadable required source and stop the affected work.

The issue body owns delivery decisions and acceptance criteria. The PR owns verification evidence. The current Spec owns delivered guarantees. Discussion and planning alone do not authorize implementation, delegation, tracker writes or publication. Review-only work never updates issues or project files.

## Decide in the issue

For a feature or bug fix, find the matching issue first. Reuse it or create one with the project's type, labels and assignment rules when authorized. When starting or resuming, check the live issue, update the body and mark work active where authorized. If a required issue or write permission is unavailable, return a draft or identify the blocker; do not start dependent implementation from a chat summary.

Keep the problem, goal, decision, boundaries and observable acceptance in the [issue body](references/issue.md). Link actual approvals for consequential tradeoffs; keep discussion in comments. Identify dependencies and split by independently verifiable outcomes, not by technical layer. Check relevant lessons by risk, not the entire history. If a secondary tracker is required, link both ways and synchronize status without copying decisions, logs or evidence into it.

- **Mechanical edit:** use focused fact or patch checks. Incidental chores need no separate issue. If they belong to one, record relevant progress there.
- **Settled behavior:** cite the existing contract for a bug; do not rewrite it. Decide how to prove normal and important failure cases at the promised boundaries. A missing runner is work, not evidence.
- **Unsettled guarantee:** follow the [readiness check](#check-issue-readiness) before dependent work. Reconfirm only changed decisions.

Use [product requirements](../prd-writing/SKILL.md) for product scope or value, [behavior contracts](../spec-writing/SKILL.md) for observable rules and [design](../design-writing/SKILL.md) for mechanisms. Link a versioned proposal only when it needs detailed review. Keep the issue authoritative for scope and approval.

For a settled choice that constrains later work or is costly to reverse and whose rationale is not obvious, the main agent records an [ADR](../domain-modeling/SKILL.md#adr-candidates) with the delivery. A confirmed replacement always gets a new record. Link the real decision; do not invent rationale or request a second approval for recording it.

## Check issue readiness

Check each tracked outcome before starting or resuming implementation and when new evidence casts doubt on it. Apply this **Definition of Ready** to the latest issue and its sources:

- What problem matters, and what result would solve it?
- What is in and out of scope? How should key cases, including important failures, behave?
- Has the owner settled consequential choices? What observable result would demonstrate completion?

Judge substance, not filled fields. A trigger, observed bug and applicable Spec clause may suffice. Leave local implementation choices to the writer.

Use these judgments internally, not as required labels, scores or tracker transitions:

- **Needs Refinement:** A missing fact, conflict or open choice could change the result or how to judge it. Pause dependent work and use [issue-refinement](../issue-refinement/SKILL.md). Skip that skill for settled work.
- **Ready:** The outcome is clear but implementation is not authorized. For refinement alone, return the updated issue or draft and stop.
- **Ready to Implement:** The outcome is clear and covered by an implementation request. Proceed under the execution rules without asking again. If scope expands, confirm the addition before acting on it.

While a decision is pending, proceed only with independently verifiable outcomes that are ready, authorized and unaffected by the answer. Keep blocked outcomes visible; partial delivery does not complete the issue.

## Choose the execution mode

Before editing, establish authorization and select the mode for the whole change. Reassess if scope grows. In versioned projects, inspect the branch, worktree, intended base and local branch rules. Never assume the default branch name. Preserve existing changes; clarify ambiguous ownership before editing.

- **Review only:** use just the independent `reviewer` under [agent-workflow](../agent-workflow/SKILL.md) and return findings without repairs.
- **Team:** required for requested multi-agent work, substantial cross-module coordination, or material impact on authorization, external side effects, persistence/recovery, timeouts or required CI coverage. Even one line may qualify. Follow [agent-workflow](../agent-workflow/SKILL.md) through independent review and acceptance.
- **Direct:** for mechanical edits, routine maintenance and localized changes with straightforward validation when no team trigger applies. The main agent implements and verifies. Use [TDD](../tdd/SKILL.md) for behavior changes and [validation responsibilities](../agent-workflow/references/execution.md#validation-responsibilities) for evidence. If the route is unclear, resolve it before writing.

For delegated work, the main agent [creates subagents dynamically through the harness](../agent-workflow/SKILL.md#runtime-controls). Direct execution and discussion start none. Use [task-specific methods](../agent-workflow/references/task-methods.md) only for the relevant stack and risk. An implementation request covers required roles only where delegation is permitted. If a required capability, permission, isolation control or check is unavailable, report the blocker; do not silently replace independent review with self-review.

## Verify in the PR

For direct and team implementation, compare the delivered result with acceptance criteria and preserved promises. Synchronize affected documents before final review or handoff. Only verified guarantees enter the current Spec; restoring a documented promise usually needs no Spec edit. Keep undelivered product goals and target architecture distinct. Do not narrow the contract to pass.

Link each applicable issue in the [PR](references/pull-request.md). Give the behavior difference, candidate identity, actual checks/results, evidence links and limits. Before PR creation, keep that evidence with the candidate for handoff. Keep logs in artifacts and redact sensitive details. Commit, push, PR creation, deployment and destructive operations each follow project authorization.

## Close the issue

Use a closing reference (for example, `Closes #42`) only if merging fulfills every acceptance criterion for that issue. Use an ordinary link for partial deliveries or outstanding deployment or human acceptance. The main agent verifies required checks, review, document updates and acceptance against the issue before closeout. Check current states even after automatic closure. Complete the issue and any linked tracker only as authorized, verify the resulting states, and retry only outstanding actions. If blocked, report the actual state and remaining action.

## Before handoff

Did new evidence expose a missed case or overturn an assumption? If future contributors can recognize the trigger and act differently, capture the trigger, specific check and evidence in the project's lessons location or handoff. Revisit lasting decisions identified during implementation. Prefer a verified regression test or domain method that fully covers the check; retire duplicate guidance. With no useful lesson or decision, write nothing. Lessons cannot authorize new product guarantees or CI gates.

An optional read-only review of recent reversions, reopens and review findings can surface repeated misses. Suggest at most three evidence-linked improvements; with none, produce no report or tracker item. This is not a delivery gate.

See [sources and licenses](../agent-workflow/references/sources.md).
