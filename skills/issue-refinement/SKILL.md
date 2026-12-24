---
name: issue-refinement
description: Clarify an incomplete or conflicting issue before or during delivery. Use when asked to refine an issue or when a gap blocks an observable outcome, not for routine implementation choices.
license: MIT
---

# Issue Refinement

Follow the project's workflow entry for readiness and permissions. The main agent coordinates refinement. Start with the blocked outcome: what would you have to guess to implement or verify it? Keep unrelated decisions settled. Refinement grants no permission to write, delegate, implement or publish.

## Establish the facts

Read the latest issue, relevant discussion, linked approvals and applicable contracts. Compare them with the affected code, tests or examples. Investigate facts yourself; use the smallest authorized read-only check for an external assumption. If a source is unavailable, name what is missing and what depends on it. Do not present current behavior as the intended result.

Use only the method needed for a remaining gap: [product requirements](../prd-writing/SKILL.md) for goals or scope, [behavior contracts](../spec-writing/SKILL.md) for observable rules and exceptions, or [design](../design-writing/SKILL.md) for feasibility or structural tradeoffs. None requires a new document just to refine an issue.

## Resolve decisions in rounds

If the evidence settles the question, cite it and move on. Otherwise:

1. Ask the owner directly about a simple ambiguity. For interdependent choices, use [grilling](../grilling/SKILL.md). Ask independent questions together; defer any question whose premise depends on an unanswered one.
2. Explain the options and consequences, recommend an answer with a reason, then wait for the owner's decision. When permitted, record the tradeoff in the issue. Never treat a recommendation or silence as approval.
3. Apply the answers, recheck affected assumptions and reassess readiness. Repeat only for remaining blockers. If a decision or access is unavailable, report the blocked outcome and the specific next action rather than guessing.

For example, “make exports faster” does not specify whether to reduce time to first byte or time to completion. Check existing targets and representative workloads before asking which delay matters. Do not invent a threshold or ask the owner to choose a buffering algorithm.

## Return to the issue

When authorized, update the original issue body with the problem and goal, settled decisions and boundaries, and observable acceptance cases, including material failures. Link existing contracts and actual approvals. Keep discussion in comments and distinguish unresolved choices from exclusions. Preserve concurrent edits. If writes are not authorized, return a draft; if the project requires a recorded decision, dependent implementation waits for it.

Reapply the workflow entry's readiness check to each affected outcome. Report what is ready and what still waits on a fact or decision. Resume only within existing authorization; an answer clarifying the original request is not a new approval gate. Do not narrow acceptance to match work already done.
