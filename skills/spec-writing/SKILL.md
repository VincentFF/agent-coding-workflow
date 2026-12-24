---
name: spec-writing
description: Write behavior contracts. Use when drafting a proposed behavior contract, creating a missing current baseline, merging delivered targets into the application Spec, reorganizing a Spec, or reviewing contract changes; planning, execution and review coordinate these operations.
license: MIT
---

# Spec Writing

Write a coherent behavior contract by capability, distinguishing proposed behavior in the issue from the application's current Spec. Choose target drafting, baseline creation, delivered-target merge, reorganization or read-only review from the request. This skill owns Spec content and format; the [workflow entry](../workflow-bootstrap/SKILL.md) owns location, approval, write ownership and lifecycle. Discussion and review requests produce findings only.

## 1. Establish the Effective Contract

Read project instructions, the affected Spec sections, effective requirements and the issue decision, and relevant implementation/tests. Locate the project's document owners before editing; reuse unchanged sources already read. Treat code as evidence of behavior, not authority to weaken an approved promise. Resolve consequential conflicts with the decision owner.

Determine which branch applies:

- **Target:** Define the observable inputs, outcomes, state transitions, failures and limits in the issue. If the contract needs line-by-line review, link a versioned proposal from the issue and name the current baseline. Approval is not delivery.
- **Create:** A current behavior baseline is missing. Establish only the affected capability, supported by effective decisions and observed behavior. Keep unresolved choices in the issue or its linked proposal; never promote future behavior into the current baseline.
- **Update or merge:** After implementation and appropriate validation, semantically merge delivered targets into the application Spec. A bug fix restoring an already documented promise usually needs no main Spec change; a newly exposed important boundary may need clarification. Internal refactors alone do not generate entries.
- **Reorganize:** Preserve every effective promise while merging duplicates, separating topics, and repairing inbound references. Do not infer new semantics from current code or discard compatibility limits as historical clutter.
- **Review:** For a target, assess decisions, completeness and consistency without claiming implementation; for a delivered merge, also compare implementation/evidence and preserved current rules. Keep the tree unchanged.

This step is complete when the affected capability, effective sources, and current versus proposed behavior are distinguishable. Report unknowns rather than turning them into assertions.

## 2. Select Content and Its Owner

Include a statement when a caller, user, operator, or future maintainer needs it to judge correct behavior, compatibility, or reliability.

| Content | Owning document |
| --- | --- |
| Input/output, API paths and schemas, errors, UI behavior, persisted meaning, retry and duplicate semantics | Application Spec for current behavior; issue for the proposed target |
| Resource limits, configuration semantics, startup/readiness/shutdown/recovery and compatibility guarantees | Current Spec for delivered rules; issue for proposed changes |
| Product purpose, scope decisions, value assessment, future requirements | PRD |
| Modules, dependencies, libraries, internal algorithms and implementation mechanisms | Design |
| Installation, command recipes, deployment steps and troubleshooting procedures | README or runbook |
| Delivery differences, approval history, tasks, executed checks and acceptance evidence | Issue for decisions; PR for executed checks and evidence |
| Reasons, alternatives and consequences of consequential decisions | ADR |

Follow explicit project ownership where it differs; refer unresolved overlaps to the main agent rather than silently moving authority. Product documents may explain user intent and link to detailed effective behavior. Move an existing fact with its meaning and necessary inbound links, leaving a pointer instead of a second normative copy.

Keep observable guarantees even when they involve technical boundaries. For example, “exports must not exhaust the capacity reserved for edits” belongs in Spec; the number and type of database pools belong in Design. A migration compatibility restriction belongs in Spec; migration commands belong in README. Safety and data-integrity constraints remain even when they make the document longer. At the same time, distinguish application-owned guarantees from external boundaries: specify only what this application can enforce, and treat upstream services, deployment configuration, and external models as black-box boundaries unless an approved requirement explicitly assigns compensation or filtering to this application.

This step is complete when each retained rule has a clear purpose and an owner. References to evidence need not become a per-sentence provenance table.

## 3. Write by Capability

Use this lightweight shape, adapted to the existing document. Start with the behavior the reader needs to understand: who acts, under what condition, and what happens. Follow with a short scope/status note and baseline links. Omit irrelevant sections and keep small capabilities together; there is no required section count, word count, or separate file per interface.

```markdown
# <Application or Capability> Behavior Contract

<Explain in 1-2 sentences who acts, under what conditions, and what observable outcome occurs; introduce complex behaviors with a brief scenario.>

<State whether this is current delivered behavior or a target contract, the scope, and the baseline; proposals link to the issue and affected Spec sections.>

## <Capability, e.g. File Import>

### Inputs and Preconditions
<Interface, authentication, required/optional input and validation that affects behavior.>

### Results and State
<Success output, persisted effects, invariants, duplicates and retries as applicable.>

### Failures and Limitations
<Error outputs, state retained on failure, relevant resource and compatibility boundaries.>

### Key Scenarios
<Only the examples needed to explain interactions among the rules above.>

## Configuration and Lifecycle
<Include when startup, readiness, shutdown or recovery has its own effective contract.>
```

Choose headings that express the reader's actual questions; the template labels are optional. For example, distinguish “Submitting an Import” from “Reconciling Uncertain Commits” when those operations have different rules. Keep scope and compatibility notes together so they do not interrupt the behavior they qualify.

State rules with concrete actors and actions. Define necessary domain terms at first use and use one name consistently for each object or operation. Prefer an existing term or a direct description when an extra abstract noun adds no useful distinction. Explain illustrative IDs before using them and preserve their meaning across the document.

Express each rule's condition, action, observable outcome and retained state where they affect correctness. Separate independent checks into sentences or a list, preserving whether all or any conditions must hold. Keep ordering and timing boundaries explicit when splitting a rule. Use tables for enumerable errors, configuration rules or state transitions; use prose for connected explanations.

Keep a few representative scenarios for complex behavior, reusing approved examples. For example: “An import contains two rows with the same identifier. The service rejects the second row, reports both row numbers and stores the first row once.” Each scenario states the starting condition, action and expected result. Fixture setup, fault injection and runner steps belong in tests or verification evidence; link them when needed. If no example adds meaning, omit it.

Write in the project's language with stable references. Make current versus target effect explicit, without chronological narratives; review results stay in the PR. Current behavior must be understandable without delivery history, and a target capability must be understandable without reconstructing a patch instruction list.

## 4. Merge the Current Contract

For a delivered merge, compare the approved target, latest application Spec and implementation/evidence. Recheck concurrent deliveries affecting the same capability; resolve semantic conflicts rather than overwriting newer guarantees. Replace superseded rules and merge additions with existing conditions. Remove obsolete claims and duplicates within scope; do not append the proposal or blindly replace the whole application Spec. Undelivered clauses stay out of current behavior; incomplete approved scope needs an explicit decision before acceptance. Keep the original decision as evidence, not a second current Spec.

For ordinary updates, use the same replacement/merge method. A cancellation or deferral updates the application Spec only if it changes effective behavior or corrects a false delivery claim; update the owning target material for undelivered plans.

Read the complete affected capability after editing, including its errors, limits and lifecycle links. Verify preserved guarantees as well as new outcomes. Keep changes local unless nearby repetition or organization prevents a coherent contract. Match evidence to the claim: a fake Store cannot establish transaction durability, and one captured sample cannot establish the whole input protocol.

Complete the edit only when a reader can determine the behavior without guessing among conflicting paragraphs or duplicate authorities. Return the affected sections, semantic changes or preservation, source/evidence pointers and unresolved gaps concisely in the existing handoff or response. No new report, approval stage, keyword lint, or generated ledger is required.

## 5. Review the Final Spec Diff

For read-only review and author self-check, read the changed capability as a whole and check:

- Every added or changed promise follows an effective decision; current/delivered claims have appropriate evidence, and target claims remain identified as targets. Implementation detail has not silently become a contract.
- Old guarantees, important failures, data invariants and compatibility limits survive unless their change was approved; removed and replaced rules agree with the final text.
- Interfaces, state changes and representative scenarios agree; a delivered merge also agrees with implementation/evidence. Important gaps are identified without inventing extra requirements.
- Each fact has an owner; the text can be navigated by capability without delivery history or unnecessary cross-document round trips.

After checking contract correctness, make a separate readability pass from the intended reader's perspective:

- The opening explains the behavior before scope/status metadata. Headings let the reader locate the normal operation, uncertain outcomes and failures.
- Each necessary term or illustrative ID is explained before use and named consistently. Each rule identifies who acts, under which conditions, and what the reader can observe; independent checks are easy to distinguish without losing their logical or timing relationships.
- Scenarios describe behavior in complete sentences. Test setup and execution instructions are in their owning documents, and links do not replace explanations needed to understand the affected behavior.

Complete the review only when a reader can explain the normal path and consequential failures from the text, without inferring missing meanings from code. Resolve readability problems while preserving the contract; surface semantic gaps instead of filling them through wording.

Use existing document/patch checks for links and formatting. These checks establish neither contract correctness nor readability. In team execution, the existing independent reviewer inspects the final Spec diff; if synchronization follows implementation review, send that diff to the same reviewer for focused review. New semantics need the decision owner's approval; faithful synchronization does not require renewed product approval.
