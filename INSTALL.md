# 接入 Issue 工作流

在采用工作流的项目中执行。先确认目标项目、固定提交和可写范围。安装不授权创建工单、提交、推送、部署、安装插件或修改业务代码及 CI。不要为安装索取业务凭据。

## 1. 核对项目

- 读项目规则，确认根目录、分支、工作区、Agent 入口、现有技能与委派权限。检查项目采用的 Issue、PR 和关联任务系统，识别现有模板、文档归属及验证命令。
- 选择可信的工作流提交，检出后核对完整 SHA。不要默认跟随远端最新分支或把未提交文件当作发行内容。
- [分发清单](distribution.json) 定义文件位置。遇到同名文件、入口冲突、部分安装或不明确的归属时，报告路径与差异，不强制覆盖，不删除已有项目文件。项目安全与审批要求优先。

## 2. 安装文件

在目标项目根目录运行，要求 Python 3.10+ 与 Git。安装不区分 harness。以下示例为尚无模板的 GitHub 项目生成两个模板：

```bash
workflow=/absolute/path/to/agent-coding-workflow
pin='替换为已确认的完整提交 SHA'
python3 "$workflow/scripts/install.py" "$PWD" --commit "$pin" --github-templates
# 核对预览，确认允许写入后
python3 "$workflow/scripts/install.py" "$PWD" --commit "$pin" --github-templates --apply
```

- 无需选择宿主或安装角色文件。不要改动项目或用户已有的 harness 配置。
- `--github-templates` 将 [Issue 模板](skills/workflow-bootstrap/references/issue.md) 和 [PR 模板](skills/workflow-bootstrap/references/pull-request.md) 写入 `.github/ISSUE_TEMPLATE/delivery.md` 与 `.github/pull_request_template.md`。已配置模板或不用 GitHub 时省略。不会访问远端。
- 首次写入只新增文件并向 `AGENTS.md` 追加[入口区块](templates/agent-entry-block.md)，最后写入安装记录。脚本从固定 Git 提交取文件，不复制工作区杂项。使用独占工作区。写入中断时保留现场并核对差异，不要删除整个目录重试。

没有脚本环境或使用其他 Agent 入口时，手工复制清单列出的 `skills/<name>/` 完整目录（含参考和许可）到 `.agents/skills/<name>/`。按请求分发上述模板。从[项目接入模板](templates/project-workflow.md)生成接入文件，在实际入口追加唯一区块，保留其余内容。按第 4 节记录和核对。不要复制仓库根目录的脚本、说明或测试。

## 3. 填写项目事实

脚本只安装文件。接下来按实际项目填写 `.agents/project-workflow.md`，优先引用已有说明。没有依据的事项注明未提供或待确认，不猜测命令，也不把未登记当作授权。

1. 写明 Issue 平台、指派、类型、标签与创建权限，PR 模板与关闭条件。若项目要求关联任务，记录双向链接、状态流转和核对方式。缺少必需的 Issue 权限时只交付草稿并报告阻塞，不以其他文档代替 Issue。
2. 指明产品目标、当前行为、设计、ADR、术语与经验记录的实际位置。不要创建空文档。记录实际检查命令、工作目录、依赖和必跑范围。
3. 记录分支、委派、人工验收和发布限制。子代理由当前 harness 在任务执行时[动态创建](skills/agent-workflow/SKILL.md#runtime-controls)。只记录已确认的运行能力，无法确认时标为“未验证”。安装本身不启动子代理。

## 4. 核对并试跑

`.agents/workflow.lock.json` 中的 `repository`、`version` 和 `commit` 记录来源、版本和完整提交。`files` 记录受管技能及所选模板的项目相对路径和原始字节 SHA-256 十六进制摘要。`entryBlock` 记录实际入口 `path` 和模板区块的 `sha256`（含末尾换行）。项目接入文件与区块外的内容由项目维护。

重复运行相同参数，预期没有文件差异。核对相对链接、入口唯一性、项目定制和模板；手工接入时也要逐项核对。摘要不能证明语义或运行时隔离。

按宿主需要重新加载技能。获得试跑授权后，用[试跑场景](skills/agent-workflow/references/scenarios.md)核对子代理是否按需创建、首次评审是否使用独立上下文并保持只读。报告版本与提交、技能数、模板、实际改动、验证结果、未确认项和未执行的操作。区分文件已安装与宿主已验证。
