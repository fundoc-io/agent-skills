# Agent-Assisted Installation

This document provides installation and update instructions for AI agents assisting users with Agent Skills.

Repository: [https://github.com/fundoc-io/agent-skills](https://github.com/fundoc-io/agent-skills)

## Objective

Install or update Agent Skills in the user's current agent environment using an appropriate supported distribution method.

Perform the actual installation and verification when the required permissions and tools are available. Do not merely repeat installation commands to the user.

## 1. Inspect the Environment

Identify:

- The current agent and its supported skill installation mechanisms.
- Available CLI tools and native plugin management capabilities.
- Existing installations of skills from this repository.
- The requested installation scope and selected skills.

Respect explicit user preferences and existing environment conventions.

Do not assume a fixed operating system, home directory, or skill installation path.

## 2. Select an Installation Method

Choose one appropriate installation method.

### Codex Plugin Marketplace

Prefer the native Codex Plugin Marketplace when available and appropriate.

Follow the current repository README and supported Codex plugin management commands.

### Skills CLI

Use the Skills CLI when the user prefers it or when it is appropriate for the target agent.

Support selective installation and the requested installation scope.

Do not install Node.js or modify system-wide tooling without authorization.

### Manual Installation

If native plugin management and the Skills CLI are unavailable or unsuitable, clone or download the repository and copy the required complete skill directories into the appropriate skill location.

Preserve all required resources and relative paths.

These methods are alternatives. Do not install the same skills through multiple channels unnecessarily.

## 3. Handle Existing Installations

If skills from this repository are already installed, identify their installation source before making changes.

Prefer updating through the existing installation mechanism.

Check for duplicate skill names, conflicting installations, and outdated manually installed copies.

Preserve user modifications and do not silently delete or overwrite unrelated skills.

When migration between installation methods is necessary, explain the change and obtain authorization before removing existing installations.

Do not modify installations actively required by ongoing tasks without considering their impact.

## 4. Optional Default Skill Usage

Users may choose to configure default skill usage through their agent's global or project-level instruction files, such as `AGENTS.md`.

Suggested usage policy:

- Use `$engineering-practices` by default for software engineering tasks.
- Additionally use `$java-engineering-practices` for Java projects.
- Use `$document-guided-execution` for complex, long-running, multi-stage, or cross-session tasks.
- Use `$engineering-quality-review` for engineering audits, implementation reviews, and systematic quality assessments.
- Combine applicable skills without loading unrelated skills.

Resolve skills from the currently available installations without relying on hardcoded installation paths.

Only modify persistent user or project instruction files when requested or authorized.

Preserve existing instructions and avoid duplicate or conflicting rules.

## 5. Verify the Installation

Verify, where supported:

- Installation source and version.
- Availability of the requested skills.
- Integrity of required skill resources.
- Absence of unintended duplicate installations.
- Appropriate installation scope.
- Supported update mechanism.

Distinguish actual verification from assumptions based on file presence or command success.

If restarting the agent or starting a new session is required, inform the user.

## 6. Report the Result

Provide a concise summary of:

- Installation method and scope.
- Installed or updated skills.
- Installed version or source revision, when available.
- Existing installations retained or migrated.
- Optional configuration changes.
- How to update the installed skills.
- Any unresolved limitations.

Refer to the repository README for current distribution commands and additional documentation.
