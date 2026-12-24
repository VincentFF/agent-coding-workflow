# agent-coding-workflow

把一套从决策、实现到验收的 AI 编程工作流接入现有项目。**Issue 记录要做什么，PR 记录如何验证，当前 Spec 只写已交付的保证。** 功能和缺陷先查找已有 Issue；没有就按项目规则创建。改错字等零星工作不必另开 Issue。

局部且验证清晰的改动可以直接执行；改变权限、持久化或外部副作用，即使只有一行，也要独立评审。工作流不绑定模型，不代替项目的授权、测试或发布规则。

## 快速接入

在目标项目中把下面这段交给 AI，替换工作流路径、固定提交即可：

> 按 `/path/to/agent-coding-workflow/INSTALL.md`，将指定提交 `<完整 SHA>` 的工作流接入当前项目。核对 Issue 和 PR 的项目规则，保留已有模板，按项目文件填写接入信息，验证后报告差异。不要提交、推送或发布。

也可以自行安装文件。先在本仓库检出并核对要采用的固定提交，在仓库根目录运行（Python 3.10+ 与 Git，无第三方依赖）：

```bash
project=/absolute/path/to/project
pin=$(git rev-parse HEAD)
python3 scripts/install.py "$project" --commit "$pin"
# 核对预览，确认目标项目允许写入后执行
python3 scripts/install.py "$project" --commit "$pin" --apply
```

- 无需指定运行环境。主代理在执行时通过当前 harness [动态创建子代理](skills/agent-workflow/SKILL.md#runtime-controls)，不依赖预定义角色。
- 新项目要生成 GitHub Issue 和 PR 模板，在预览和写入命令中都加 `--github-templates`。已有模板的项目直接沿用，不加此选项。
- 安装后按 [INSTALL.md](INSTALL.md) 补齐项目事实，确认委派权限，再用一个小任务试跑。脚本只处理首次安装和相同安装的核对；发现冲突即停止。

## 接入后从哪里开始

- `AGENTS.md` 的受控区块指向项目接入文件 `.agents/project-workflow.md` 和 [workflow-bootstrap](skills/workflow-bootstrap/SKILL.md)。项目约定、实际命令和授权留在项目中。
- [workflow-bootstrap](skills/workflow-bootstrap/SKILL.md) 负责决策、执行模式、证据位置和交接检查。按需使用 [Issue 提纲](skills/workflow-bootstrap/references/issue.md) 和 [PR 提纲](skills/workflow-bootstrap/references/pull-request.md)，不改项目现有模板。
- [agent-workflow](skills/agent-workflow/SKILL.md) 负责团队交接、独立评审、修复与验收。[tdd](skills/tdd/SKILL.md) 逐个验证行为，[code-review](skills/code-review/SKILL.md) 分别报告契约符合性和项目标准。
- `prd-writing`、`spec-writing`、`design-writing` 分别处理产品、行为和技术设计。按需使用 `grilling`、`domain-modeling` 和 `codebase-design`，不要求每次生成整套文档。
- [专项方法索引](skills/agent-workflow/references/task-methods.md) 按实际问题选择 Go、PostgreSQL、迁移、错误处理及模型调用成本和缓存方法，不要求采用这些技术栈。

完整路径见[工作流说明](docs/workflow.md)，接入边界见[项目定制](docs/customization.md)，具体产物见[请求正文大小限制示例](examples/issue-to-pr/README.md)。

## 维护

[分发清单](distribution.json) 列出 17 个技能和可选的 GitHub 模板。安装记录保存在目标项目的 `.agents/workflow.lock.json`。版本与升级影响见 [CHANGELOG.md](CHANGELOG.md)，来源与许可见 [NOTICE.md](NOTICE.md)。

```bash
python3 -B -m unittest discover -s tests -v
```

这些测试验证分发内容、入口链接、模板和安装行为，不能证明宿主实际加载了技能或完成了独立评审。
