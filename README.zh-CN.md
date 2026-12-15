# Agent Skills

[English](README.md) · **简体中文**

一组可复用的 Agent Skills，帮助 Agent 持续推进长任务、实施软件工程变更和审查工程质量。

四个 [Agent Skills](https://agentskills.io/specification) 可独立使用或按需组合。名称为英文，执行指令与按需阅读的参考资料为中文。它们引导 Agent 做判断，不是权限控制机制，也不保证软件正确。

## 选择 Skill

| 名称及源码 | 什么时候用 | 职责边界 |
| --- | --- | --- |
| [engineering-practices](skills/engineering-practices/SKILL.md) | 开发、修复、重构。追踪实际调用方，权衡设计与运行成本，验证业务结果并自审变更。 | 不预设架构，不要求每次实施都另做独立审计。 |
| [document-guided-execution](skills/document-guided-execution/SKILL.md) | 迁移、排障或跨仓任务需要跨阶段、跨会话推进。用一份正本恢复工作，隔离过程记录，将有证据的决策提炼到正式文档。 | 管理执行连续性，不定义工程政策；短任务不必建立文档体系。 |
| [engineering-quality-review](skills/engineering-quality-review/SKILL.md) | 审查变更或存量系统、核验交付证据、复验修复。查找遗漏的消费者和错误实现仍可能通过的验收条件。 | 审查不授予整改权限；需指定对象并明确授权修复。 |
| [java-engineering-practices](skills/java-engineering-practices/SKILL.md) | 按实际 JDK 和框架处理 Java 建模、持久化、外部服务、异常与日志。 | 补充 Java 专项判断，不推动技术栈升级，也不替代通用工程决策。 |

普通实施先用 **engineering-practices**；长周期迁移叠加 **document-guided-execution**，涉及 Java 再加 **java-engineering-practices**。只读审计可单用 **engineering-quality-review**；获准整改时与 **engineering-practices** 配合，并复验原问题。

例如：“审查导入器变更和调用方。说明损坏的快照如何可能通过当前检查。只报告，不改文件。”更多例子见[使用指南](docs/USAGE.md)。

## 安装与更新

同名 Skill **任选一种渠道**，避免在项目、用户和插件目录重复安装。本仓库目前在 GitHub 上公开，文档中的克隆、ZIP 和 Skills CLI 示例无需仓库认证；如果使用私有 Fork，仍需授予相应权限。默认分支为 `main`。安装或更新后开启新会话，检查 Agent 实际识别的版本与名称。

### Codex Plugin Marketplace — 整套安装

在 Codex 应用的 **Plugins → Add marketplace** 输入 `fundoc-io/agent-skills`，从 **fundoc-io** 安装 **Agent Skills**。入口受客户端版本和工作区策略影响。也可以使用 CLI：

```sh
codex plugin marketplace add fundoc-io/agent-skills
codex plugin add agent-skills@fundoc-io
codex plugin list --marketplace fundoc-io --json
```

确认已安装版本及启用状态。在新会话里只选任务所需的 Skill；插件内名称可能带前缀，例如 `agent-skills:engineering-quality-review`。

主动刷新 Git 来源并核对已安装插件：

```sh
codex plugin marketplace upgrade fundoc-io
codex plugin list --marketplace fundoc-io --json
```

在 Git 来源隔离测试中，CLI 0.146.0 同时更新了已安装缓存。不能只凭目录刷新成功判定升级完成。若仍为旧版，可从刷新后的来源重跑 `codex plugin add agent-skills@fundoc-io`，再开新会话核对。卸载用 `codex plugin remove agent-skills@fundoc-io`；不再需要来源时执行 `codex plugin marketplace remove fundoc-io`。

### Vercel Skills CLI — 按需安装或跨 Agent 使用

需 Node.js 和 `npx`（实测 Node 24、Skills CLI 1.11.0）。先列出 Skill，再选一种安装命令：

```sh
npx skills add fundoc-io/agent-skills --list
# 按 CLI 的 Agent 与范围选择安装
npx skills add fundoc-io/agent-skills
# 或仅为当前项目的 Codex 安装一个 Skill
npx skills add fundoc-io/agent-skills -p -a codex --skill engineering-quality-review
```

`--skill` 后可列多个名称；整套用 `--skill '*'`。用户级安装将 `-p` 换成 `-g`。保留 CLI 记录来源的锁文件。在项目目录主动检查和更新：

```sh
npx skills check -p --source fundoc-io/agent-skills
npx skills update -p --source fundoc-io/agent-skills
```

用户级安装的两条命令都改用 `-g`。先用 `npx skills list -g --json` 确认来源已跟踪；未跟踪时应从原来源重装，不要把空检查当作最新。检查返回非零时请阅读输出，可能是存在更新、本地修改或出错。更新后再次检查。详见 [CLI 文档](https://github.com/vercel-labs/skills)。

### 手动安装 — 无需插件或 Skills CLI

在 GitHub 选择 **Code → Download ZIP** 并解压，或克隆仓库：

```sh
git clone https://github.com/fundoc-io/agent-skills.git
```

从 [skills/](skills/) 选择需要的 **完整 Skill 目录**，连同 `references/` 一起复制到 Codex、Claude Code 或其他兼容工具支持的项目级或用户级 Skill 位置。不要只复制 `SKILL.md`，也不要把整个仓库当成一个 Skill。更新时重新获取源码，将本地修改备份到搜索路径外，再替换旧目录。

### 使用 AI Agent 安装

你可以让 AI 编程 Agent 代为安装并配置这些 Skill。复制下面的指令并发送给你的 Agent：

```text
Read https://raw.githubusercontent.com/fundoc-io/agent-skills/main/INSTALL.md and follow its instructions to install and configure Agent Skills for my current environment.
```

## 推荐配套 Skill（Recommended Complementary Skills）

以下可选能力由 [Google Gemini DemoLab](https://github.com/google-gemini/demolab) 独立维护。本项目不复制其源码、不捆绑或自动安装；它们不是强制依赖，也不替代工程实施与质量审计。

- [deep-research](https://github.com/google-gemini/demolab/tree/main/skills/deep-research)：拆分技术调查方向，并行研究并综合证据。
- [gemini-frontend-design](https://github.com/google-gemini/demolab/tree/main/skills/gemini-frontend-design)：设计前端界面，处理排版、布局、色彩并验证视觉质量。

按需使用，安装条件和方法以第三方项目说明为准。

## 项目资料

- [使用指南](docs/USAGE.md) · [Agent 辅助安装](INSTALL.md) · [设计取舍](docs/DESIGN-PRINCIPLES.md) · [维护、迁移及验证边界](docs/MAINTENANCE.md)
- [评估场景](evaluation/scenarios.md) · [试用提示](evaluation/first-trial-handoff.md) · [版本记录](CHANGELOG.md)
- [Apache-2.0](LICENSE) · [来源与归属](SOURCES.md)

[skills/](skills/) 是唯一的 Skill 源码。[插件](.codex-plugin/plugin.json)与[市场配置](.agents/plugins/marketplace.json)使用同一份目录。项目文档与评估资料不是额外的 Skill 执行指令。
