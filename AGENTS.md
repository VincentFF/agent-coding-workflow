# agent-coding-workflow

This repository maintains a reusable AI coding workflow. It defines **methods**, not application behavior.

## Before you start

1. Read [README.md](README.md) for the project's scope and the responsibilities of each skill.
2. Before changing skills or workflow rules, read [docs/workflow.md](docs/workflow.md) and [docs/customization.md](docs/customization.md).
3. Before changing installation behavior, read [INSTALL.md](INSTALL.md) and [distribution.json](distribution.json).

## Repository rules

- Treat `skills/` as the single source of truth for shared skills. Keep project-specific changes in the adopting project.
- Write all repository content in English, including skills, documentation, templates, examples, and code comments.
- Keep model and vendor choices, credentials, business terminology, and project-specific test frameworks out of shared skills.
- Update relative links whenever you move or rename a skill.
- After adding or changing a skill, check that the `skills` list in `distribution.json` matches the directories under `skills/`.
- The current harness creates subagents on demand. Define responsibilities, handoff requirements, and necessary runtime controls only. Do not distribute role configurations or require preregistered roles.

## Reviewing skill changes

Report only what you verified. In addition to running the tests, check manually that:

- Each step has a clear completion criterion.
- No project-specific assumption has become a general requirement.
- `distribution.json`, `INSTALL.md`, and `README.md` still agree.
- Relative links resolve.

## Releases

Record versions in [CHANGELOG.md](CHANGELOG.md). Adopting projects install pinned versions. Explain the upgrade impact of any change to the installation layout, skill names, or the meaning of delivery states.

## Out of scope

Do not add business logic, CI pipelines, deployment configuration, or application code outside examples. Use examples only to illustrate workflow artifacts.
