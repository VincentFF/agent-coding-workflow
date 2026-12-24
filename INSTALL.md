# Install the issue-driven workflow

Before installing, confirm the target project root, the pinned workflow commit, and where you may write. Installation does not authorize creating tracker items, committing, pushing, deploying, installing plugins, or modifying application code or CI. Do not request application credentials for installation.

## 1. Check the project and the workflow source

- Read the project rules. Confirm the root, branch, working tree, agent instructions, existing skills, and delegation permissions. Identify the project's issue and PR platforms, any secondary tracker, existing templates, document owners, and verification commands.
- Check out a trusted commit of this workflow repository outside the target project and verify its full SHA. Do not follow a moving branch tip by default or treat uncommitted files as release content.
- Compare existing paths with the [distribution manifest](distribution.json). If names or entry instructions conflict, an installation is incomplete, or ownership is unclear, report the paths and differences. Do not overwrite or delete project files to resolve conflicts. Project security and approval rules take precedence.

## 2. Install the files

The installer requires Git and Python 3.10 or later. The commands below use `"$PWD"` as the destination, so run them from the **target project root**, outside the workflow checkout. Make sure no other process is writing to the target files.

The example below creates issue and PR templates for a GitHub project that has neither. **Omit `--github-templates` from both commands** if the project already has templates or does not use GitHub.

```bash
workflow=/absolute/path/to/agent-coding-workflow
pin='<verified full commit SHA>'
python3 "$workflow/scripts/install.py" "$PWD" --commit "$pin" --github-templates
# Review the preview and confirm permission to write.
python3 "$workflow/scripts/install.py" "$PWD" --commit "$pin" --github-templates --apply
```

The installer reads files from the pinned Git commit, not the working tree. It does not contact a remote. No harness selection or role files are required. Leave existing user and project harness configuration untouched.

On first installation, the script creates new files, appends the [managed block](templates/agent-entry-block.md) to `AGENTS.md`, and writes the installation record last. With `--github-templates`, it also installs:

- The [issue template](skills/workflow-bootstrap/references/issue.md) at `.github/ISSUE_TEMPLATE/delivery.md`.
- The [PR template](skills/workflow-bootstrap/references/pull-request.md) at `.github/pull_request_template.md`.

If installation stops midway, preserve the files and inspect the differences. Do not delete the entire directory and retry. The installer verifies an existing installation only with the same commit and options. It does not upgrade in place.

### Manual installation

If you cannot run the script or the project uses a different agent entry file:

1. For each skill in the manifest, copy the entire `skills/<name>/` directory, including references and licenses, to `.agents/skills/<name>/`. Copy the GitHub templates only if requested.
2. Create `.agents/project-workflow.md` from the [project profile template](templates/project-workflow.md). Append exactly one managed block to the actual agent entry file, preserving the rest of its contents.
3. Follow steps 3 and 4 to complete the profile and record and verify the installation. Do not copy the workflow repository's top-level scripts, guides, or tests.

## 3. Complete the project profile

The installer leaves project-specific settings blank. Fill in `.agents/project-workflow.md` using project sources, preferably by linking to existing instructions. Mark missing information as unknown or pending confirmation. Never guess commands or treat a missing entry as authorization.

1. **Tracking:** Record the issue platform, assignment rules, types, labels, and creation permissions, plus the PR template and issue closure criteria. If the project requires a linked task, document two-way links, status transitions, and how to verify them. If required issue permissions are missing, provide a draft and report the blocker. Do not substitute another document for an issue.
2. **Documentation and checks:** Locate product goals, current behavior, designs, architecture decision records (ADRs), terminology, and lessons learned. Do not create empty documents. Record actual commands, working directories, dependencies, and which checks must run.
3. **Permissions and runtime:** Record branch policies, delegation and publication limits, and human acceptance requirements. The current harness [creates subagents on demand](skills/agent-workflow/SKILL.md#runtime-controls) during task execution. Record only confirmed capabilities as available. Mark the rest as `Unverified`. Installation itself does not start subagents.

## 4. Verify the installation and try a task

Check the installation record at `.agents/workflow.lock.json`. For a manual installation, create it with the same fields:

| Field | Contents |
| --- | --- |
| `repository`, `version`, `commit` | Source repository, workflow version, and full commit ID |
| `files` | Map of project-relative paths to hexadecimal SHA-256 digests of the raw bytes of managed skill files and selected GitHub templates |
| `entryBlock` | The actual entry file's `path` and the `sha256` digest of the template block, including its trailing newline |

The project owns the profile and everything outside the managed block in the entry file. For a scripted installation, repeat the command with the same arguments. Expect no file changes. For either installation method, check relative links, confirm there is exactly one managed block, and inspect project customizations and templates.

File checks cannot establish that the harness follows the instructions or isolates agents. Reload skills as required by the harness. Once authorized, use the [trial scenarios](skills/agent-workflow/references/scenarios.md) to check on-demand subagent creation and verify that the first independent review starts with a fresh context and stays read-only.

Report the version and commit, skill count, selected templates, actual changes, check results, remaining unknowns, and actions not taken. Distinguish **files installed** from **runtime controls verified**.
