# 来源、归属与许可

## 本项目编写的内容

四个 Skill、参考说明、通用示例和评估场景由本项目根据工程需求与试用反馈编写。v0.5.2 从既有 v0.5.1 交付物整理，新增文档资产治理、分发配置和验证。项目内容按 [Apache-2.0](LICENSE) 提供。仓库保留 [Apache Software Foundation 发布的许可证全文](https://www.apache.org/licenses/LICENSE-2.0.txt)，再分发时请保留相应许可及归属信息。

## 第三方参考（非内置代码或指令）

以下为历次设计参考。吸收思想、格式和惯例，并非逐条采用或翻译原文；不要求 Agent 执行时访问，也不表示获得上游背书。

- [Agent Skills specification](https://agentskills.io/specification)：目录格式、元数据、渐进式加载。
- [Google Engineering Practices](https://google.github.io/eng-practices/review/reviewer/looking-for.html)：整体复杂度、设计、可读性及评审。
- [Google Java Style Guide](https://google.github.io/styleguide/javaguide.html)：Java 文件组织及基础格式；不照搬其所有格式限制。
- [Alibaba Java Coding Guidelines](https://github.com/alibaba/Alibaba-Java-Coding-Guidelines)：Java 编码、日志、异常等参考。
- [Alibaba Java Coding Guidelines Skill](https://github.com/ns3154/alibaba-java-coding-guidelines-skill)：语言专项资源组织参考。
- [Agent Drift Guard](https://github.com/masterno/agent-skills/tree/main/agent-drift-guard)：避免不必要抽象和偏离工程的思想；不采用固定的少文件偏好。
- [Karpathy Guidelines community skill](https://github.com/multica-ai/andrej-karpathy-skills)：简单实现及验证意识；不将局部修改偏好用于已授权的全量治理。
- [Codex 插件创建](https://developers.openai.com/codex/plugins/build/)与[插件使用](https://developers.openai.com/codex/plugins/)：插件及市场格式、安装入口。
- [Skills CLI](https://github.com/vercel-labs/skills) 与 [Agent Skills 参考工具](https://github.com/agentskills/agentskills/tree/main/skills-ref)：分发和验证参考。

## 实际引入与第三方归属

v0.5.2 核对现有来源记录、源码、示例及评估资料，未发现直接复制或改编入库的第三方 Skill、工程源码或需另附版权声明的第三方素材。除许可证文本外，未将上述资料原文作为交付物。校验依赖、GitHub Actions 及命令行工具按各自许可证使用，未将其实现纳入源码。

[Google Gemini DemoLab](https://github.com/google-gemini/demolab) 的 [deep-research](https://github.com/google-gemini/demolab/tree/main/skills/deep-research) 和 [gemini-frontend-design](https://github.com/google-gemini/demolab/tree/main/skills/gemini-frontend-design) 仅为独立推荐，未引入其源码。外部仓库、文档、商标与工具仍由各权利人负责，不受本项目许可重新授权。

## 迭代依据

v0.4.0 将实际维护反馈提炼为通用原则，语言特有知识放入对应专项。不分发公司的源码、内部地址、凭据、业务台账或审计包副本。

### v0.5.0

基于 v0.4.0 归档与一次工程质量案例调查，仅保留[匿名归纳与证据边界](docs/history/v0.5.0-evidence-and-decisions.md)。这是事后对照而非随机样本，不分发原调查及私有证据。

### v0.5.1

基于 v0.5.0 实际工程试用、后续范围收敛资料（2026-12-13）及用户明确的授权边界要求。案例包括公共行为修改、既有独立缺陷移出却仍须报告、必要消费者及测试夹具保留。仅提炼通用原则，不打包项目资料或源码；原 Handoff 的授权过宽也是原因，未进行受控模型对照。

### v0.5.2

基于长期任务中重复记录随源码扩散、有效知识仅留在本地的反馈，补充资产分工与持续晋升。[评估场景](evaluation/scenarios.md)使用合成任务，不包含私人项目输入或原始模型输出。
