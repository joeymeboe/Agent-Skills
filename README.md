# Agent Skills

This repository is the source of truth for shared skills across ChatGPT and Codex installations. Update a skill here once so every installation can use the same instructions the next time it runs.

## Instructions for agents

When a user directs you to this repository to use a skill, find the matching `<skill-name>/SKILL.md` on `main`. Create a local Codex skill with that exact name, or reuse its existing local pointer.

Keep the local skill limited to its identifying metadata, a direct GitHub link, and instructions to read and follow the linked skill every time it is invoked. Leave the full instructions, scripts, and reference files in this repository. Resolve any relative paths from the skill’s folder on GitHub.

If you cannot create a local skill, follow the GitHub version directly for the current request. If you cannot read it, tell the user which file you could not access. Do not silently use a stale copy.

## Example local pointer

For `brain-tree`, the local `brain-tree/SKILL.md` should contain only the following.

```markdown
---
name: brain-tree
description: Use when the user requests the Brain Tree skill.
---

Every time this skill is invoked, read and follow the current [brain-tree skill on GitHub](https://github.com/joeymeboe/Agent-Skills/blob/main/brain-tree/SKILL.md).
```

For another skill, substitute its exact name and link. For example, [adversarial-evaluation](adversarial-evaluation/SKILL.md) has its own folder and local pointer.
