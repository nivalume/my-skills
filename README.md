# My Skills

这个仓库用来保存和安装适用于 Codex、Claude Code 等工具的可复用 Skills。我自己维护的 Skills 存放在 `skills/`，收藏的第三方 Skills 在这里记录用途和安装命令，可直接从原仓库安装。

## 我自己的 Skills

| Skill | 作用 |
| --- | --- |
| [`canvas`](skills/canvas/) | 将分析、图表和交互式说明做成可独立打开的 HTML 页面。 |
| [`excalidraw-whiteboard`](skills/excalidraw-whiteboard/) | 生成可编辑的手绘风格架构图、数据流图和技术流程图。可查看[示例预览](assets/excalidraw-whiteboard-example.png)或打开[原图](assets/excalidraw-whiteboard-example.excalidraw)。 |
| [`notetaker`](skills/notetaker/) | 从音视频、PDF 或文本整理笔记。 |
| [`paper`](skills/paper/) | 精读和复现学术论文，生成 Markdown 学习笔记或可运行的 Jupyter Notebook。 |
| [`prompt-generator`](skills/prompt-generator/) | 根据需求编写或优化提示词，包括系统提示词和少样本示例。 |

### 安装

查看可安装的 Skills。

```bash
npx skills add nivalume/my-skills --list
```

将 `paper` 全局安装到 Codex 和 Claude Code。

```bash
npx skills add nivalume/my-skills --skill paper -g \
  -a codex -a claude-code -y
```

将本仓库的所有 Skills 全局安装到 Codex 和 Claude Code。

```bash
npx skills add nivalume/my-skills --skill '*' -g \
  -a codex -a claude-code -y
```

CLI 默认使用符号链接。需要为每个工具保留独立副本时，可加上 `--copy`。

## 我收藏的 Skills

| Skill | 原仓库 | 作用 | 安装方式 |
| --- | --- | --- | --- |
| `diagram-design` | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 根据自然语言描述生成架构图、流程图、时序图等，支持品牌配色和字体，输出内嵌 SVG 的独立 HTML 文件。 | **Skills CLI**<br>`npx skills add cathrynlavery/diagram-design`<br>按提示选择工具。<br><br>**Codex 插件市场**<br>`codex plugin marketplace add cathrynlavery/diagram-design`<br>`codex plugin add diagram-design@diagram-design`<br><br>**Claude Code 会话内**<br>`/plugin marketplace add cathrynlavery/diagram-design`<br>`/plugin install diagram-design@diagram-design` |
| `tdd` | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd) | 用测试驱动开发功能或修复 Bug，每次先写一个失败的行为测试，再实现让它通过的最少代码。 | `npx skills add mattpocock/skills --skill tdd -g -a codex -a claude-code -y` |
| `research` | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/research) | 依据可信的一手来源调查问题，并将结论和引用写入仓库中的 Markdown 文件。 | `npx skills add mattpocock/skills --skill research -g -a codex -a claude-code -y` |
| `codebase-design` | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/codebase-design) | 指导模块和接口设计，用简洁的接口封装复杂行为，并让模块能通过公开接口测试。 | `npx skills add mattpocock/skills --skill codebase-design -g -a codex -a claude-code -y` |
| `code-review` | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/code-review) | 从编码规范和需求符合度两个角度审查指定基准之后的代码改动。 | `npx skills add mattpocock/skills --skill code-review -g -a codex -a claude-code -y` |
| `pr` | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/pr) | 撰写 PR 描述，说明改动、提供验证证据，并交代合并风险和影响范围。 | `npx skills add mattpocock/skills --skill pr -g -a codex -a claude-code -y` |
| `wizard` | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/wizard) | 生成交互式 Bash 向导，逐步引导操作者完成凭据配置、基础设施开通或一次性迁移等步骤。 | `npx skills add mattpocock/skills --skill wizard -g -a codex -a claude-code -y` |
| `improve-codebase-architecture` | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/improve-codebase-architecture) | 扫描代码库，找出可简化接口、改善模块边界的重构候选项，并生成 HTML 报告。 | `npx skills add mattpocock/skills --skill improve-codebase-architecture -g -a codex -a claude-code -y` |
| `pstack` | [cursor/plugins · pstack](https://github.com/cursor/plugins/tree/main/pstack) | 面向 Cursor 和 Claude Code 的开发工作流插件。通过 `/poteto-mode` 按任务选用工作流程，支持架构设计、Bug 复现与修复、性能诊断、多代理审查和 PR 跟进。 | **Cursor 会话内**<br>`/add-plugin pstack`<br><br>**Claude Code 会话内**<br>`/plugin marketplace add cursor/plugins`<br>`/plugin install pstack@cursor-plugins` |

## 仓库维护

### 目录结构

```text
my-skills/
├── .codex-plugin/plugin.json
├── .claude-plugin/plugin.json
├── claude-marketplace/.claude-plugin/marketplace.json
├── claude-marketplace/plugins/my-skills -> ../..
├── skills/
│   ├── canvas/
│   ├── excalidraw-whiteboard/
│   ├── notetaker/
│   ├── paper/
│   └── prompt-generator/
└── assets/
```

每个 Skill 独占一个目录，目录名用小写字母和连字符。入口文件是 `skills/<skill-name>/SKILL.md`，可在对应目录下放置 `agents/`、`references/`、`scripts/` 和 `assets/`。

### 新增自己的 Skill

```bash
(cd skills && npx skills init my-skill)
```

用实际名称替换 `my-skill`，再编辑生成的 `SKILL.md`。将稳定的 Skill 加入 `.claude-plugin/plugin.json`。Codex 会递归发现 `./skills/` 下的 Skills。

### 插件验证

在仓库根目录运行以下命令。验证 Codex 插件时，将 `/path/to/validate_plugin.py` 替换为本机的验证脚本路径。

```bash
uv run --with PyYAML python /path/to/validate_plugin.py .
```

验证并在 Claude Code 中加载本地插件。

```bash
claude plugin validate .
claude --plugin-dir "$PWD"
```

也可以通过本地 Claude Code 插件市场安装。

```bash
claude plugin marketplace add "$PWD/claude-marketplace"
claude plugin install my-skills@my-skills-local
```

## 许可

本仓库的插件清单声明为 `UNLICENSED`。收藏的第三方 Skills 适用各自原仓库的许可证。
