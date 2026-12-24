# agent-coding-workflow

An AI coding workflow for existing projects, from the first decision to final acceptance. **The issue defines what to deliver. The pull request (PR) records how it was verified. The current Spec describes only what the system already guarantees.**

For a feature or bug fix, look for an existing issue first. If none exists, follow the project's rules for creating one. Incidental work such as fixing a typo needs no separate issue.

One agent can handle a localized change that's easy to verify. Even a one-line change needs independent review if it materially affects authorization, persistence, or external side effects. The workflow requires no specific model and preserves the project's own permission, testing, and release rules.

## Quick start

To have an agent set up the workflow, give it this prompt in the target project. Replace the path and commit ID:

> Follow `/path/to/agent-coding-workflow/INSTALL.md` to install the workflow at commit `<full SHA>` in this project. Check the project's issue and PR rules, preserve existing templates, and fill in the project profile using the project's own files. Verify the installation and report the changes. Do not commit, push, or publish.

To install the files yourself, check out and verify a trusted commit in **this workflow repository**. From its root, run the following with Git and Python 3.10 or later. No third-party packages are required.

For a new GitHub project without issue or PR templates, add `--github-templates` to **both** commands. Otherwise, omit the flag to keep existing templates.

```bash
project=/absolute/path/to/project
pin=$(git rev-parse HEAD)
python3 scripts/install.py "$project" --commit "$pin"
# Review the preview and confirm permission to write to the target project.
python3 scripts/install.py "$project" --commit "$pin" --apply
```

No harness selection or predefined roles are needed. The main agent [creates subagents on demand](skills/agent-workflow/SKILL.md#runtime-controls) through the current harness.

Follow [INSTALL.md](INSTALL.md) to complete the project profile, confirm delegation permissions, and try a small task. Rerun the installer with the same commit and options to verify the installation. It stops on conflicts rather than upgrading in place.

## Where to start after installation

The managed block in `AGENTS.md` points to the project profile (`.agents/project-workflow.md`) and [workflow-bootstrap](skills/workflow-bootstrap/SKILL.md). Keep project conventions, commands, and permissions in the profile.

- [workflow-bootstrap](skills/workflow-bootstrap/SKILL.md) guides decisions, selects the execution mode, and explains where to record evidence and what to check before handoff. Use the [issue outline](skills/workflow-bootstrap/references/issue.md) and [PR outline](skills/workflow-bootstrap/references/pull-request.md) as needed without replacing project templates.
- [issue-refinement](skills/issue-refinement/SKILL.md) helps when the issue leaves the intended result or acceptance unclear. The agent checks existing evidence first and asks the owner only about decisions that still matter. A short bug report backed by the Spec can go straight to implementation when authorized.
- [agent-workflow](skills/agent-workflow/SKILL.md) coordinates team handoffs, independent review, repairs, and acceptance. [tdd](skills/tdd/SKILL.md) verifies one behavior at a time. [code-review](skills/code-review/SKILL.md) reports contract compliance and project standards separately.
- [prd-writing](skills/prd-writing/SKILL.md), [spec-writing](skills/spec-writing/SKILL.md), and [design-writing](skills/design-writing/SKILL.md) cover product requirements, observable behavior, and technical design. Use [grilling](skills/grilling/SKILL.md), [domain-modeling](skills/domain-modeling/SKILL.md), and [codebase-design](skills/codebase-design/SKILL.md) when needed. Not every change needs a full set of documents.
- The [task-specific methods](skills/agent-workflow/references/task-methods.md) cover Go, PostgreSQL, migrations, error handling, model costs, and prompt caching. Use only the methods relevant to the project and task.

See the [workflow guide](docs/workflow.md), [customization guide](docs/customization.md), and [worked example: request body limits](examples/issue-to-pr/README.md).

## Maintenance

The [distribution manifest](distribution.json) lists 18 skills and the optional GitHub templates. The installer records each installation in the target project's `.agents/workflow.lock.json`. See the [changelog](CHANGELOG.md) for upgrade notes and [NOTICE.md](NOTICE.md) for sources and licenses.

```bash
python3 -B -m unittest discover -s tests -v
```

The tests check distribution contents, links, templates, and installer behavior. They cannot establish whether a harness loaded the skills or completed an independent review.
