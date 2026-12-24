# Adopting and customizing the workflow

## Set up a project

1. Give the agent the workflow repository URL and a trusted commit ID. Ask it to follow [INSTALL.md](../INSTALL.md).
2. Have it check existing project rules, document locations, and verification commands. Confirm anything it cannot determine from the project.
3. The agent installs the skills, creates the project profile at `.agents/project-workflow.md`, and appends the managed block to the project's agent instructions.
4. Ask it to report what changed and what it could not verify.

You can also run the [quick start commands](../README.md#quick-start) yourself, then fill in the profile. Try a small task to check that the agent follows the entry instructions and selects the right execution mode.

## Where to make changes

| What needs to change? | Where to change it |
| --- | --- |
| A shared method, such as a step, completion criterion, or rule for selecting another skill | This upstream repository, rather than a project-specific fork |
| Project conventions, such as document locations, verification commands, or permissions | `.agents/project-workflow.md` |
| Additional project rules, such as an extra review or special release procedure | The project's `AGENTS.md` outside the managed block, or [Project-specific constraints](../templates/project-workflow.md#project-specific-constraints) in the project profile |

Do not edit installed skills to fit a project. Changes to managed copies will cause the installer verification to fail.

## Work with existing trackers

Use the project's issue and PR platforms. Keep existing templates and map decisions, acceptance criteria, and evidence to their sections. New GitHub projects without templates can opt in with `--github-templates`.

If the project also requires a linked task, record its parent task, assignment rules, two-way links, and status transitions. Synchronize only references and status. Keep decisions in the issue and verification evidence in the PR.

## What the project decides

The workflow defines methods and responsibilities. The project chooses its models and providers, test frameworks and required checks, domain terminology, deployment and release procedures, and internal compliance or audit requirements.

### Documentation language

This repository uses English throughout. Adopting projects keep their own documentation language as specified in the project profile or established by project conventions. They do not need to translate existing documents or rewrite the shared skills.

### Runtime environments

All harnesses use the same `.agents/skills/` directory. The workflow does not install agent configurations. Before delegating, the main agent checks the current harness against the [runtime controls](../skills/agent-workflow/SKILL.md#runtime-controls). Verifying one harness does not establish what another can do.

### Technology stack

Specialist skills provide methods without requiring particular tools. For example:

- If the project uses Atlas, goose, golang-migrate, or Flyway, name it in the profile. Follow the project's actual migration rules.
- The project owns its LLM provider configuration and SDK integration. Shared skills explain how to measure token usage, set budgets, and compare caching strategies.
- A Python or frontend task with no Go component does not need `golang-patterns`. Load specialist skills only when the task calls for them.
