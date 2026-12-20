---
name: handoff
description: Write a private continuation note and a paste-ready prompt for a fresh session.
disable-model-invocation: true
license: MIT (adapted from mattpocock/skills; see LICENSE)
---

Use the requested scope or infer it from the last exchange. Reuse the task directory if set. Otherwise run `../../scripts/task-dir.sh <slug>` from the target checkout, resolving the script relative to this skill.

Write a new `handoff-<slug>.md` there. Give the next session the repo, branch, goal, current state, next action and how to verify it. Include decisions that would be costly to reopen, unresolved questions and relevant uncommitted work. Point to evidence by path or commit. Omit secrets and personal data.

Return the absolute note path and a short prompt to resume from it.
