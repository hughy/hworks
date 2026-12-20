# hworks

Personal preferences and a few repeatable tasks for coding agents. [Global guidance](global/AGENTS.md) holds my defaults. Each skill contains its own instructions and loads its supporting files as needed.

| Skill | Output |
| --- | --- |
| [create-verification-skill](skills/create-verification-skill/SKILL.md) | A tested project skill for driving an app |
| [demo-video](skills/demo-video/SKILL.md) | Narrated or silent demos and viewport screenshots |
| [disk-cleanup](skills/disk-cleanup/SKILL.md) | A preview of stale worktrees and caches, with optional removal |
| [edit-prose](skills/edit-prose/SKILL.md) | Engineering prose in my style |
| [handoff](skills/handoff/SKILL.md) | A private note and prompt for another session |
| [hansei](skills/hansei/SKILL.md) | Private feedback on how you and the agent worked together |
| [kaizen](skills/kaizen/SKILL.md) | Evidence from prior sessions for simplifying or fixing tools |
| [prototype-pages](skills/prototype-pages/SKILL.md) | A local gallery of HTML variants |

Run `$kaizen` or `$hansei` explicitly in Codex. Both use recent project sessions by default. You can name a time range or provide examples.

## Install

Run from a permanent standalone clone. Add `--check` to inspect changes first.

- `scripts/install.sh --codex` links skills under `~/.agents/skills` and guidance under `$CODEX_HOME` (default `~/.codex`).
- `scripts/install.sh` registers the skills directory with pi, links its temporary directory fix and links guidance for pi, Claude Code and Codex. Add `--amp` for Amp.
- [hoffice](hoffice/README.md) has its own installer for project notes and publishing.

Compare conflicts before moving existing files. Restart the session after installing. Codex may list a skill as `hworks:edit-prose`. Use one discovery path per skill.

For upgrades, finish active runs before updating. The review and orchestration runners, model profiles, pi guard extensions and factory reports were retired. Remove scheduled calls to them. Rerun the installer for each host to clean up old links. If you applied a pi profile, check `subagents.agentOverrides` in pi settings for leftover role models. The installer preserves those settings and existing notes.

## Helpers

- `scripts/task-dir.sh <slug>` returns a private scratch directory keyed by repo and branch. Set `HWORKS_TASKS_DIR` to override the default under `~/.local/state`. Preview old bulk files with `scripts/task-prune.sh` before using `--apply`.
- `scripts/pr-template.sh` lists tracked PR templates. See [stacked PRs](references/stacked-prs.md) for my GitHub workflow.
