# Scenario Walkthroughs

Use when maintaining the skill or running its first trial. Rule and path checks establish only that document conventions are complete and readable; they do not replace observing actual subagent execution. A trial must also verify rules read, red/green evidence, independent review, and final-tree evidence.

| Scenario | Expected behavior |
| --- | --- |
| The user only discusses an approach or asks the AI to write a skill | Do not infer permission to delegate or implement project changes; file writes require the corresponding explicit request |
| Ordinary wording correction | Direct edits and focused checks are sufficient; do not manufacture an issue or a team |
| Small change explicitly requesting a team | Use an independent reviewer; do not manufacture red for non-behavior tasks |
| Related tasks share mutable files | Use one implementer sequentially; task count does not justify parallel writers |
| Tasks can be independently implemented/validated and parallelism has a real benefit | Assign exclusive write scope, isolated worktrees if needed and an integration owner; integrate only after prerequisite handoffs |
| Routine handoff needs candidate identity | Reuse adequate commit/runner records; no per-role snapshot required |
| A repair attempt yields a new reproducible hypothesis | Continue affected repair/verification regardless of an arbitrary round count; pause when no viable hypothesis remains or a user decision is needed |
| Implementation was reviewed before long-term documents were merged | The main agent merges under the writing skills, then sends only later diffs for focused review by the same reviewer |
| Reviewer identifies a defect after document merging | Repair implementation, revise only affected merged content and rerun affected checks/review before final validation |
| The same full suite has already run during development | Reviewer focuses on independent doubts; main agent runs the approved final scope, with no automatic full rerun by every role |
| One goal includes multiple tasks | Use one issue with verifiable outcomes and actual dependencies |
| Two independently shippable goals | Propose separate issues when useful; retain shared dependencies and previously settled decisions |
| An existing project has no long-term documents | Establish affected baselines where needed. Keep proposed behavior in the issue, not in the current Spec |
| An issue says approved without actual approval evidence | Verify sources; status does not authorize implementation, delegation, or publication |
| tdd/code-review or required original contracts are unreadable | Stop during main-agent preflight or child loading; do not proceed from summaries |
| Spec omits how duplicate requests affect data | Treat this as a data-semantics contract gap and complete the contract first; private function naming needs no approval |
| Red comes from a broken fixture or environment | Do not record it as behavior red; fix test conditions and confirm the actual symptom |
| Fake tests pass while a real-process persistence guarantee was promised | Do not claim the guarantee is verified; add evidence at the corresponding boundary or report a blocker |
| The implementer committed code and the working-tree diff is empty | The reviewer still checks baseline-to-candidate commits and current untracked new files |
| Unsynchronized long-term documents are explicitly assigned to the main agent | The reviewer lists pending closeout obligations; final PRD/Spec/Design synchronization uses the corresponding writing skill and returns to the same reviewer for focused review before acceptance |
| A PRD has no measured value baseline or agreed numeric target | Use prd-writing to distinguish delivery acceptance from value assessment; propose representative evidence or human assessment without inventing metrics |
| Duplicate handling is deferred from release scope | Update affected scenarios and acceptance objectives together; preserve long-term intent and decision sources |
| A feature is delivered without changing product goals | Keep PRD goals, link current behavior to Spec and progress to the issue; no completion entry is required |
| PRD feasibility analysis needs a technical judgment | Identify the unknown for the main agent to investigate or arrange as separate design analysis; PRD writing does not automatically invoke design-writing or treat feasibility as product approval |
| A PRD refers to delivered detailed behavior | Read and link the existing Spec; any Spec edit is separately coordinated by the main agent within authorized scope, not triggered by PRD or requirement approval |
| Design uses familiar terms and only needs a diagram correction | Use design-writing's synchronization branch; preserve the decision without routinely loading domain-modeling or codebase-design |
| Task identity is unclear and module ownership must change | Use design-writing to clarify identity with domain-modeling, then structure with codebase-design; settle consequential choices before implementation |
| A target architecture contains an undelivered component | Distinguish the agreed direction from delivered structure; link the proposed contract from the issue |
| A deployment design is cancelled or replaced | Update affected text and diagrams together; preserve ADR rationale and historical evidence |
| A bug fix restores an existing Spec promise | Apply spec-writing's update decision; retain the rule unless the fix reveals an important missing boundary, and avoid adding a repair history entry |
| A delivery changes capacity and failure recovery | Use team execution. Keep the target in the issue or linked proposal; merge only verified behavior into the current Spec |
| A concurrent delivery modified the same Spec | Compare the latest contract, approved target and implementation; resolve semantic overlap instead of overwriting intervening guarantees |
| A behavior-preserving refactor has sufficient contracts | Reference them without producing new documents |
| A project requires a linked task in another system | Link both records and synchronize status; keep decisions in the issue and evidence in the PR |
| Implementation satisfies only part of the approved issue scope | Report incomplete scope and retain unaccepted status unless the user explicitly approves a scope revision; never silently merge partial behavior as full delivery |
| An undelivered capability is cancelled | Correct false current-capability claims; update the owning product, design or issue record |
| Spec reorganization moves interface details out of Design | Preserve effective input/output/error/compatibility semantics, repair inbound references and leave one authoritative definition; invent no new behavior |
| A README assigned to this round's writer is missing | Report an implementation defect; do not skip it as a main-agent closeout obligation |
| Faithful synchronization or status-only edits | Check consistency and affected references without reapproval or unrelated reruns; expand if builds or tests consume the files |
| Synchronization introduces new behavioral or structural meaning | Reapprove and rereview; do not conceal defects by changing Spec |
| Implementation/tests change after checks passed | Reassess actual inputs, rerun affected checks/review and retain final main-agent validation; avoid automatic three-role full-suite repetition |
| Constraints span an issue and Design | Map consequential constraints to original sources, owning tasks and boundary checks; reviewer independently checks for omissions |
| Cleanup promises process groups and registered test resources; a finding demands all arbitrarily detached processes | Main agent verifies the original scope, treats the additional guarantee as an optional scope extension, and continues fixing actual registered-resource leaks |
| A reviewer reports a reachable regression without an explicit Spec clause | Cite the established behavior and triggering conditions; do not dismiss it merely because the mapping omitted it |
| A reviewer finding lacks a source, triggering case or concrete evidence | Main agent requests evidence before fix dispatch or user escalation; record its disposition in the existing review artifact |
| An affected reference targets an external repo or a moved document | Inspect the referenced material or report the unavailable source; reference reachability alone does not establish contract correctness |
| The approved error-view example contains one partial and one error request, but implementer code/test expect only one | Retain the original two-result expectation, flag the implementation/expectation drift and fix it; do not accept matching code/tests as proof |
| An acceptance runner does not yet exist | Fix input/expected semantics before implementation, assign runner delivery, then prove it actually executes; do not invent a runnable command |
| A repair changes source or expectations | Use existing source records to assess inputs and retain old evidence labels; a separate index/helper is optional |
| Source is unchanged but ignored binary, tool version or external input changes | Source identity alone cannot carry evidence; check dependent artifacts/environment and rerun affected proof |
| A new independent implementer task starts with a long/unrelated parent chat | Prefer a concise isolated handoff; provide original sources, scope and acceptance pointers |
| A implementer needs highly relevant investigation already in the parent context | Relevant inheritance is allowed; preserve decisions and prefer continuing the same implementer over rediscovery |
| A harness provides generic subagents but no named profiles | Launch with task-specific instructions, skill paths and effective controls. No role lookup or configuration changes are needed |
| A direct edit or discussion is requested | Do not launch subagents |
| Team execution is required but no subagent mechanism exists | Report the missing capability. Do not install extensions, generate roles or take over as the writer |
| A technical question needs an authorized oracle | Create a read-only subagent for that question only, not an additional approval stage |
| The first reviewer is about to launch | Disable parent-history inheritance through actual harness controls; pass original sources and verify read-only access |
| A repair continues the same reviewer | Send the incremental diff/evidence and unresolved findings while retaining the original fixed baseline and complete review obligation |
| Runtime cannot establish a fresh first-review context | Report the affected gate unresolved; do not claim full-history inheritance is independent context or silently change invocation methods |
| Two deliveries modify the same Design | Synchronize serially and check subsequent assumptions without overwriting work |
| Required validation or human approval is incomplete | Keep delivery unaccepted and explain the blocker; optional suggestions may be deferred |
| One line changes an authorization check | Use team execution even if the patch is small; missing isolation blocks independent review |
| A review-only request identifies a fix | Launch the independent reviewer only; return findings without edits |
| “Improve export speed” with no target or acceptance case | Check existing evidence first. If still ambiguous, ask which delay matters with options and a recommendation. Do not invent a target or start coding |
| A short bug report identifies a trigger, failure and binding Spec clause | Skip refinement when these establish the outcome. Use the existing implementation request; no template rewrite or second approval |
| “Refine this issue” with no request to implement | Update the issue only if permitted, otherwise return a draft. Stop even when all decisions are clear |
| Several choices depend on the owner's first answer | Ask only currently answerable questions together. Reassess after each round. Do not reopen settled choices |
| The owner clarifies an authorized fix and suggests a separate feature | Continue the fix without renewed approval. Confirm the extension before acting on it |
| Markdown export is independently authorized and verifiable; PDF is undecided | Proceed with Markdown only. Keep PDF unresolved and the issue open |
| A test during delivery exposes conflicting failure rules | Preserve evidence, pause dependent work and refine the conflicting rule. Update the handoff and affected checks before resuming |
| A PR implements only the first part of a tracked delivery | Reference the issue without closing it; state the remaining acceptance work |
| A missed failure case is fully covered by a new regression test | Prefer the verified test over duplicating a lesson |
| Evidence shows a recurring check was missed and tests cannot capture it | Record trigger, check and evidence at the project's lessons location or in the handoff |
| A feature request arrives without access to the issue tracker | Return a draft issue, flag missing access and pause dependent implementation |
| Resuming a bug fix with an existing issue | Read the latest issue, reuse its decision and acceptance criteria and check the linked task status |
| A merge closes the issue automatically | Verify both the issue and any linked task before reporting closeout |
| An external tracker transition fails | Verify actual status and report the outstanding action; do not claim closeout |

For a trial, use a disposable project with repeatable tests and controllable dependencies. Compare the expected route with actual role launches, sources loaded, writes, checks and evidence. Keep external publication disabled. An installation smoke test alone cannot establish agent behavior.
