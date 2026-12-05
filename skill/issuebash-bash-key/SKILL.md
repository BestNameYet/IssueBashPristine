---
name: issuebash-bash-key
description: Operate and update GitHub Actions issue-comment command execution workflows and poll issue comments for runner results. Triggers when an agent is asked or instructed to repurpose a GitHub repository issue comment as a text input surface AND a relevant README.md (at the repo root or in a workspace or child folder scoped to recent tasks) specifically designates the scoped issue as a command-line interface or virtual terminal and designates creating and/or editing comments as the trigger to validate or execute the scoped comment body per a shell, terminal, or CLI contract (such as Bash, WSL, PowerShell, Python, Node, or git/gh).
---

# issuebash-bash-key

Author, update, and run GitHub Actions issue-comment command workflows and poll issue comments for runner results.

## When to Use

* An agent is asked or instructed to repurpose a GitHub repository issue comment as a text input surface, and a relevant `README.md` (at the repo root or in a workspace or child folder scoped to recent tasks) specifically designates the scoped issue as a command-line interface or virtual terminal and designates creating and/or editing comments as the trigger to validate or execute the scoped comment body per a shell, terminal, or CLI contract (such as Bash, WSL, PowerShell, Python, Node, or `git`/`gh`).
* Posting command payloads to trigger issue-comment execution workflows.
* Updating workflow YAML to pass secrets such as `secrets.BASH_KEY` into step environments for authenticated `GET` and `POST` requests.
* Polling issue comments via `gh api` or GitHub MCP tools to verify workflow completion and read runner output.
* Extending or maintaining skill files under `skill/` in the target repository.

## Steps

1. Confirm both trigger conditions before acting: (a) the task asks or instructs repurposing a GitHub repository issue comment as a text input surface, and (b) a relevant `README.md` (at the repository root or in a workspace or child folder scoped to recent tasks) explicitly designates the scoped issue as a CLI or virtual terminal and designates comment creation and/or editing as the execution or validation trigger under a shell, terminal, or CLI contract.
2. Choose a skill directory and `SKILL.md` `name` matching `1` to `64` lowercase letters (`a-z`), numbers (`0-9`), and single hyphens (`-`) without leading, trailing, or consecutive hyphens.
3. In workflow YAML, map required secrets (such as `secrets.BASH_KEY`) into step `env` (for example `BASH_KEY: ${{ secrets.BASH_KEY }}` and `GH_TOKEN: ${{ secrets.BASH_KEY || github.token }}`) so authenticated API `GET` and `POST` requests have credentials without embedding literal secret expressions inside issue comment bodies.
4. Create or edit the scoped issue comment according to the `README.md` contract (such as a single-key JSON command payload `{"$": "<chained command>"}`), chaining multi-step shell commands with `&&` in Bash or `;` in PowerShell so failures surface clearly.
5. Poll the issue comments endpoint until a new bot or runner response appears, capturing both inline output lines and any artifact path saved for large outputs.
6. Keep `SKILL.md` concise and place detailed examples, schemas, or reference notes in `references/` or `scripts/` when needed.

## Gotchas

* Do not trigger on general GitHub issue workflows when neither the prompt repurposes an issue comment as a text input surface nor a relevant `README.md` designates the issue as a CLI/virtual terminal triggered by comment creation or editing.
* Do not pass literal `${{ secrets.BASH_KEY }}` inside an issue comment payload expecting GitHub Actions secret expansion; secrets must be mapped in the workflow YAML `env` block.
* Do not assume `GH_TOKEN` or `gh auth` is already logged in on the runner without checking configured tokens or git extraheaders first.
* Do not leave skill `name` mismatched with its directory name or use uppercase letters, spaces, or underscores.
