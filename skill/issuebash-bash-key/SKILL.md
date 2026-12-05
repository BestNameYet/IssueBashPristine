---
name: issuebash-bash-key
description: Operate and update GitHub Actions issue-comment bash execution workflows using secrets.BASH_KEY for authenticated API GET/POST requests and repository operations, and poll issue comments for runner results. Use when working with IssueBashPristine, posting JSON bash command comments, wiring secrets.BASH_KEY in workflows, or polling issue comments for workflow output.
---

# issuebash-bash-key

Author, update, and run GitHub Actions issue-comment bash workflows backed by `secrets.BASH_KEY` and poll issue comments for runner results.

## When to Use

* Posting JSON command comments (`{"$": "..."}`) to trigger issue-comment bash execution workflows.
* Updating workflow YAML to pass `${{ secrets.BASH_KEY }}` into step environments for authenticated `GET` and `POST` requests.
* Polling issue comments via `gh api` or GitHub MCP tools to verify workflow completion and read runner output.
* Extending or maintaining skill files under `skill/` in the target repository.

## Steps

1. Choose a skill directory and `SKILL.md` `name` matching `1` to `64` lowercase letters (`a-z`), numbers (`0-9`), and single hyphens (`-`) without leading, trailing, or consecutive hyphens.
2. In workflow YAML, map `secrets.BASH_KEY` into step `env` (for example `BASH_KEY: ${{ secrets.BASH_KEY }}` and `GH_TOKEN: ${{ secrets.BASH_KEY || github.token }}`) so authenticated API `GET` and `POST` requests use `secrets.BASH_KEY` with a fallback when unset.
3. Post valid single-key JSON command comments (`{"$": "<chained bash command>"}`) to the target issue, chaining multi-step shell commands with `&&` so failures surface clearly.
4. Poll the issue comments endpoint until a new bot response appears, capturing both inline `STDOUT:`/`STDERR:` lines and any artifact path saved for large outputs.
5. Keep `SKILL.md` concise and place detailed examples, schemas, or reference notes in `references/` or `scripts/` when needed.

## Gotchas

* Do not pass literal `${{ secrets.BASH_KEY }}` inside an issue comment payload expecting GitHub Actions secret expansion; secrets must be mapped in the workflow YAML `env` block.
* Do not assume `GH_TOKEN` or `gh auth` is already logged in on the runner without checking `BASH_KEY` or configured git extraheaders first.
* Do not leave skill `name` mismatched with its directory name or use uppercase letters, spaces, or underscores.
