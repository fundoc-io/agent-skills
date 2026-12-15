# Agent Skills

**English** · [简体中文](README.zh-CN.md)

Reusable agent skills for document-guided execution, software engineering practices, and engineering quality review.

Use these four [Agent Skills](https://agentskills.io/specification) independently or together. Instructions and on-demand references are in Chinese, with English skill names. They guide decisions; they do not enforce permissions or guarantee correctness.

## Choose a skill

| Skill and source | Choose it when… | Where it stops |
| --- | --- | --- |
| [engineering-practices](skills/engineering-practices/SKILL.md) | Building, fixing or refactoring software. Trace callers, weigh design and runtime costs, test outcomes and review your own changes. | Does not prescribe an architecture or require a separate audit. |
| [document-guided-execution](skills/document-guided-execution/SKILL.md) | A migration, investigation or multi-repository task spans stages or sessions. Keep one resumable record, separate working notes and fold verified decisions into maintained docs. | Manages continuity, not engineering policy. Short tasks need no document system. |
| [engineering-quality-review](skills/engineering-quality-review/SKILL.md) | Auditing a change or an existing system, checking delivery evidence or retesting a fix. Look for missed consumers and cases where a misleading test could pass. | Review does not authorize repairs. Identify the target and explicitly authorize any remediation. |
| [java-engineering-practices](skills/java-engineering-practices/SKILL.md) | Working on Java models, persistence, service clients, exceptions or logging under the project's JDK and framework. | Adds Java-specific judgment, not a stack upgrade or a replacement for general engineering decisions. |

Start with **engineering-practices** for an ordinary change. Add **document-guided-execution** for a long migration and **java-engineering-practices** for its Java code. For a read-only audit, **engineering-quality-review** can stand alone. For an authorized fix, pair it with **engineering-practices** and recheck the original failure.

Example: “Review the importer change and its callers. Show how a malformed snapshot could pass the current checks. Report only; do not edit files.” See the [usage guide](docs/USAGE.md) for more examples.

## Install and update

Pick **one** channel per skill. Avoid duplicate names across project, user and plugin locations. This repository is public on GitHub, so the documented clone, ZIP and Skills CLI examples do not require repository credentials; a private fork still needs the corresponding access. The default branch is `main`. After installing or updating, start a fresh session and check what the agent discovers.

### Codex Plugin Marketplace — full suite

In the Codex app, open **Plugins → Add marketplace**, enter `fundoc-io/agent-skills`, then install **Agent Skills** from **fundoc-io**. Availability depends on client and workspace policy. Or use the CLI:

```sh
codex plugin marketplace add fundoc-io/agent-skills
codex plugin add agent-skills@fundoc-io
codex plugin list --marketplace fundoc-io --json
```

Check the installed version and that the plugin is enabled. Select just the skills you need in a new thread; plugin names may be prefixed, e.g. `agent-skills:engineering-quality-review`.

Refresh the Git source and check the installed plugin:

```sh
codex plugin marketplace upgrade fundoc-io
codex plugin list --marketplace fundoc-io --json
```

CLI 0.146.0 also updated the installed cache in our Git-backed test. A refreshed catalog alone is not proof of an upgrade. If the installed copy is stale, run `codex plugin add agent-skills@fundoc-io` again from the refreshed source, then recheck in a new thread. Uninstall with `codex plugin remove agent-skills@fundoc-io`; optionally unregister the source with `codex plugin marketplace remove fundoc-io`.

### Vercel Skills CLI — selective or cross-agent

With Node.js and `npx` (tested with Node 24 and Skills CLI 1.11.0), list the skills, then choose an install command:

```sh
npx skills add fundoc-io/agent-skills --list
# Use the CLI's agent and scope selection
npx skills add fundoc-io/agent-skills
# Or install one skill for Codex in this project
npx skills add fundoc-io/agent-skills -p -a codex --skill engineering-quality-review
```

Pass multiple names after `--skill`, or use `--skill '*'` for the suite. Use `-g` instead of `-p` for a user-wide install. Keep the CLI's source lock for updates. From the project directory:

```sh
npx skills check -p --source fundoc-io/agent-skills
npx skills update -p --source fundoc-io/agent-skills
```

For global installs use `-g` in both commands. Confirm the source is tracked with `npx skills list -g --json`; if untracked, reinstall from the original source rather than relying on an empty check. A nonzero check status can indicate available updates, local changes or errors. Read the output and check again after updating. See the [CLI documentation](https://github.com/vercel-labs/skills).

### Manual — no plugin or Skills CLI required

Download and extract **Code → Download ZIP** on GitHub, or clone:

```sh
git clone https://github.com/fundoc-io/agent-skills.git
```

From [skills/](skills/), copy each **entire skill directory**, including `references/`, into the project or user skills location supported by your agent (Codex, Claude Code or another compatible tool). Do not copy just `SKILL.md` or install the repository as one skill. To update, fetch a fresh copy and replace the old directory after backing up local edits outside the discovery path.

### Install with your AI Agent

You can ask your AI coding agent to install and configure these skills for you. Copy and send the following instruction to your agent:

```text
Read https://raw.githubusercontent.com/fundoc-io/agent-skills/main/INSTALL.md and follow its instructions to install and configure Agent Skills for my current environment.
```

## Recommended Complementary Skills

These optional skills are maintained independently by [Google Gemini DemoLab](https://github.com/google-gemini/demolab). We do not copy, bundle or automatically install them. They are not dependencies or substitutes for implementation and engineering review.

- [deep-research](https://github.com/google-gemini/demolab/tree/main/skills/deep-research) — split a technical investigation into parallel research questions and synthesize evidence.
- [gemini-frontend-design](https://github.com/google-gemini/demolab/tree/main/skills/gemini-frontend-design) — design and visually check web interfaces, including typography, layout and color.

Consult the upstream instructions for prerequisites and installation.

## Project resources

- [Usage](docs/USAGE.md) · [Agent-assisted installation](INSTALL.md) · [Design decisions](docs/DESIGN-PRINCIPLES.md) · [Maintenance, migration and validation limits](docs/MAINTENANCE.md) (Chinese)
- [Evaluation scenarios](evaluation/scenarios.md) · [Trial prompts](evaluation/first-trial-handoff.md) · [Changelog](CHANGELOG.md)
- [Apache-2.0](LICENSE) · [Sources and attribution](SOURCES.md)

Only [skills/](skills/) contains skill source. The [plugin](.codex-plugin/plugin.json) and [marketplace](.agents/plugins/marketplace.json) use the same tree. Project docs and evaluation materials are not additional skill instructions.
