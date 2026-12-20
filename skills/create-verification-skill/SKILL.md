---
name: create-verification-skill
description: Create or refresh a project-local skill for exercising a real app and checking the result.
disable-model-invocation: true
---

Use the project's existing tools to exercise a representative user path. Capture how to start an isolated instance, confirm its identity and readiness, drive it and observe the result. Include side effects a screen alone can't prove.

Write or update `.agents/skills/verify-<app>/SKILL.md` with a matching name and description, concrete commands, stable selectors or inputs, expected results and cleanup. Preserve useful project-specific recipes. Link to existing fixtures and tests.

Try the instructions from a fresh start. Clean up only what you started and keep evidence outside the checkout. State what you couldn't verify.
