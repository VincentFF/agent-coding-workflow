# Changelog

## 0.5.0 — Issue refinement

- Added the [readiness check](skills/workflow-bootstrap/SKILL.md#check-issue-readiness) and the on-demand `issue-refinement` skill. Readiness applies to each outcome, including gaps discovered during implementation. It does not grant permission or require new tracker states.
- New installations include 18 skills. Adopt the new skill and its entry and recovery rules together from the same pin. The optional issue template allows open questions; existing projects need no template or tracker migration.

- All repository documentation, examples, and installation templates are now in English. New installations use English for the managed `AGENTS.md` block and the initial project profile. Adopting projects still choose their own documentation language.
- Existing installations remain pinned. Use the original commit and options to verify an installation. The installer does not replace an existing entry block or translate a customized profile in place.

## 0.4.0 — On-demand subagent creation

- The main agent supplies the task, responsibilities, skill paths, permissions, and handoff requirements when delegating. Implementer, reviewer, and technical adviser are responsibilities, not preregistered roles. If independent read-only review cannot be established, the agent reports a blocker.
- Removed runtime adapters, predefined role files, and installation-time environment selection. The installation record no longer lists environments. New installations require no harness selection and do not manage or remove existing project role configurations.

## 0.3.0 — Issue-driven delivery

This release replaces the previous workflow. It provides no legacy entry point or migration tool. Follow [INSTALL.md](INSTALL.md) for a separate installation rather than overwriting existing customizations.

- `workflow-bootstrap` is the sole entry point for delivery. Features and bug fixes start with an issue. The PR records verification evidence. The current Spec contains only delivered guarantees.
- Task risk determines whether to use direct, team, or review-only execution. Implementation, independent review, and final acceptance have distinct responsibilities.
- Agents load the 17 skills on demand. The distribution includes no executable tools for the target project. GitHub issue and PR templates are optional.
- The local installer uses a pinned commit and previews changes by default. It records the installation in `.agents/workflow.lock.json`. Repeat checks preserve project rules and customizations.
