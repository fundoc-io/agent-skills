# 仓库维护与验证

## 源码和分发边界

- [skills/](../skills/) 是唯一的安装源码。每个子目录能单独复制；指令只引用本目录内的资源。项目说明、设计、历史和评估不参与 Skill 的按需加载。
- [市场清单](../.agents/plugins/marketplace.json) 的 `local` 指市场快照中的相对位置，不是开发机路径。`./` 把仓库根作为一个插件，[插件清单](../.codex-plugin/plugin.json) 指向 `./skills/`。Codex 可能缓存整个根目录；本地测试使用干净的 Git 快照，不要直接把带有私有文件的开发目录用作安装源。忽略文件不是访问控制。
- 优先保证客户端实际读到名称、版本和资源。对比试验中，Codex CLI 0.146.0 单用根级 `plugin.json` 可发现目录，却报告 `local` 而非目标版本。因此采用兼容布局，不维护两份清单。迁移格式前按[官方说明](https://developers.openai.com/codex/plugins/build/)和目标客户端重验。
- `main` 是默认安装来源，长期未稳定的改动在分支上开发。套件共用一个版本；同步四份 frontmatter 的字符串版本、插件版本、[变更记录](../CHANGELOG.md)，按影响更新两份 README、设计及评估。更新依赖来源与实际内容，不另建版本服务或 npm 包。只有另发独立归档时才按需生成校验和。
- 从 v0.2.0 之前迁移：`engineering-code-quality` → `engineering-practices`，`java-engineering-standards` → `java-engineering-practices`，`doc-tracked-execution` → `document-guided-execution`。把旧版备份至搜索路径外，更新现行指令、脚本及交接引用，历史记录不必改写。

## 修改与检查

先区分规则缺失、歧义、误用、未执行、证据不足及项目特有取舍。只将可迁移的判断放进 Skill，细节按需读；不要把每个反例写成通用禁令。审查与实施自审的分工见[设计基线](DESIGN-PRINCIPLES.md)。

在仓库根目录和独立 Python 环境中运行与 [CI](../.github/workflows/validate.yml) 相同的检查：

```sh
python -m pip install PyYAML==6.0.3
python scripts/validate.py
```

[本地校验](../scripts/validate.py)针对本仓库约定：Frontmatter、目录、版本、双语索引、插件关键字段、内联相对路径及误入 Git 的忽略文件。不是完整规范认证、外链探测、敏感信息扫描或安装试验。可另用 [skills-ref](https://github.com/agentskills/agentskills/tree/main/skills-ref) 的 `validate` 逐目录复核。

过程记录放在本地 `docs/.execution/`，临时评估输出用 `evaluation/.runs/`。有复用价值的脱敏场景与有效结论进入正式文档或评估；公开前复核待提交文件、身份信息、密钥、私有地址、产物和[来源授权](../SOURCES.md)。不提交原始任务包、模型转录或本机日志。

## 分发实测及复验方法（v0.5.2）

以 Windows 隔离目录测试，不复用当前用户安装。安装后对照源码检查四个 Skill 和配套文件的相对路径及字节，而不是只看终端成功信息。

| 层次 | 观察与后续复验 |
| --- | --- |
| 静态 | 四个目录通过 Agent Skills 参考工具和 Codex 本地格式检查。与 v0.5.1 基线比对，除文档执行 Skill 外的三个正文及其 references 未变。 |
| Codex CLI 0.146.0 | 使用独立 `CODEX_HOME` 和受控 Git 来源，注册、安装后由 app-server 的 `skills/list` 核对四个已启用条目的实际路径。以旧内容构造测试插件再升级到 0.5.2，`marketplace upgrade` 刷新了快照和已装缓存；同版本只改参考文件也观察到缓存变化。重新添加、移除插件和移除来源均可用。不要仅根据市场列表判定运行版本。 |
| Skills CLI 1.11.0 / Node 24 | 受控 Git 来源支持列出、单选、多选和全选。项目锁记录提交、来源、路径和内容摘要。分别测试版本变更和只改一份 reference：`check -p` 能区分有更新与无更新，前者退出码为 1 且不替换内容；`update -p` 更新选中来源，再查无待更新。全局复制成功不一定有可用来源锁；先检查 `list -g --json` 是否跟踪，未跟踪时不能把空检查当成最新。 |
| 手动 | 复制完整目录到独立目标，核对文件内容及引用，用新进程检查实际发现路径。更新应替换目录，不合并旧文件。 |

### GitHub 来源与验证边界

2026-12-15，公开前以已认证身份从私有仓库的 `main`（`2668202`）复验。Marketplace 注册、安装和刷新成功；Codex 返回 `Agent Skills`、`0.5.2`，四个启用条目均指向安装缓存。Skills CLI 列出四项，项目级单选与全选、隔离用户级全选成功；两种范围均跟踪 `fundoc-io/agent-skills`，按来源检查和更新均显示已是最新。远端没有更高版本，实际升级差异由上述受控 Git 试验覆盖。

仓库随后改为 **Public**。使用公开 URL、未提供仓库认证凭据且没有复用旧安装缓存的隔离临时目录补验：`git clone`、GitHub ZIP 下载、Skills CLI `add --list` 均成功；Skills CLI 公开项目级单选安装也成功发现并复制 `engineering-quality-review`。公开克隆与 ZIP 各包含 22 个 Skill 文件，和本地 `skills/` 的文件哈希一致。Codex Marketplace 的可见性和安装仍取决于客户端登录状态及工作区策略；此前已完成的已认证 Marketplace 试验继续作为该渠道的证据，未将其推断为匿名桌面验证。仓库当前没有 tag 或 GitHub Release。

这些结果验证的是公开来源可访问及安装路径，不代表真实 Agent 行为已经改善；行为试用和未运行的反例见[评估场景](../evaluation/scenarios.md)。桌面界面及其他 Agent 仍需按目标环境验证。公开、打标签、发布 Release 和外部目录上架均是独立操作。
