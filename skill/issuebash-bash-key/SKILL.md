---
name: issuebash-bash-key
description: Operate and update GitHub Actions issue-comment command execution workflows and poll issue comments for runner results. Triggers when an agent is asked or instructed to repurpose a GitHub repository issue comment as a text input surface AND EITHER (1) a README.md scoped to the repository, workspace, or child folder specifically designates the scoped issue as a command-line interface or virtual terminal and designates creating and/or editing comments as the trigger to validate or execute the scoped comment body per a shell, terminal, or CLI contract (such as Bash, WSL, PowerShell, Python, Node, or git/gh), OR (2) the issue body of the scoped issue, where the comment will be added, specifically designates that issue as a command-line interface or virtual terminal and designates creating and/or editing comments as the trigger to validate or execute the scoped comment body per a shell, terminal, or CLI contract (such as Bash, WSL, PowerShell, Python, Node, or git/gh).
---

# issuebash-bash-key

Author, update, and run GitHub Actions issue-comment command execution workflows and poll issue comments for runner results.

## When to Use

* An agent is asked or instructed to repurpose a GitHub repository issue comment as a text input surface AND EITHER:
  * A `README.md` scoped to the repository, workspace, or child folder specifically designates the scoped issue as a command-line interface or virtual terminal and designates creating and/or editing comments as the trigger to validate or execute the scoped comment body per a shell, terminal, or CLI contract (such as Bash, WSL, PowerShell, Python, Node, or `git`/`gh`).
  * The issue body of the scoped issue, where the comment will be added, specifically designates that issue as a command-line interface or virtual terminal and designates creating and/or editing comments as the trigger to validate or execute the scoped comment body per a shell, terminal, or CLI contract (such as Bash, WSL, PowerShell, Python, Node, or `git`/`gh`).
* Posting command payloads to trigger issue-comment execution workflows.
* Updating workflow YAML to pass secrets such as `secrets.BASH_KEY` into step environments for authenticated `GET` and `POST` requests.
* Polling issue comments via `gh api` or GitHub MCP tools to verify workflow completion and read runner output.
* Extending or maintaining skill files under `skill/` in the target repository.

## Steps

1. Confirm the primary condition and at least one OR-branch before acting: (a) the task asks or instructs repurposing a GitHub repository issue comment as a text input surface, AND EITHER (b1) a `README.md` scoped to the repository, workspace, or child folder explicitly designates the scoped issue as a CLI or virtual terminal and designates creating and/or editing comments as the trigger to validate or execute the scoped comment body under a shell, terminal, or CLI contract, OR (b2) the issue body of the scoped issue, where the comment will be added, explicitly designates that issue as a CLI or virtual terminal and designates creating and/or editing comments as the trigger to validate or execute the scoped comment body under a shell, terminal, or CLI contract.
2. Read the scoped issue body to establish the comment contract (such as single-key JSON `{"$": "<command>"}`, authorized caller rules, and output/artifact rules). Treat contractually valid comments as command-line inputs to the execution/shell environment, so creating or editing a comment submits that command line for immediate execution under the contract and makes the submitter the executor of that command line.
3. Choose a skill directory and `SKILL.md` `name` matching `1` to `64` lowercase letters (`a-z`), numbers (`0-9`), and single hyphens (`-`) without leading, trailing, or consecutive hyphens.
4. In workflow YAML, map required secrets (such as `secrets.BASH_KEY`) into step `env` (for example `BASH_KEY: ${{ secrets.BASH_KEY }}` and `GH_TOKEN: ${{ secrets.BASH_KEY || github.token }}`) so authenticated API `GET` and `POST` requests have credentials without embedding literal secret expressions inside issue comment bodies.
5. Submit the contractually valid comment on the scoped issue, assert that the command line has been submitted for execution under the contract and that the submitter is its executor, and record the resulting `comment_id`.
6. Poll recent running and completed GitHub Actions workflow runs/jobs referencing that `comment_id` until a matching candidate run is found, then poll that run until it completes in `success` or `failure` state.
7. Locate the result in the contractually designated surface (such as the reply issue comment or uploaded artifact when truncated). If a job fails without generating a result on that surface, follow `process-error-troubleshooting` (writing the procedure first and executing steps 1 through 5) to diagnose, fix, and verify execution.
8. Keep `SKILL.md` concise and place detailed examples, schemas, or reference notes in `references/` or `scripts/` when needed.

## Gotchas

* Do not trigger on general GitHub issue workflows when the prompt does not repurpose an issue comment as a text input surface or when neither a scoped `README.md` nor the target issue body designates the issue as a CLI/virtual terminal triggered by comment creation or editing.
* Do not pass literal `${{ secrets.BASH_KEY }}` inside an issue comment payload expecting GitHub Actions secret expansion; secrets must be mapped in the workflow YAML `env` block.
* Do not assume `GH_TOKEN` or `gh auth` is already logged in on the runner without checking configured tokens or git extraheaders first.
* Do not leave skill `name` mismatched with its directory name or use uppercase letters, spaces, or underscores.
