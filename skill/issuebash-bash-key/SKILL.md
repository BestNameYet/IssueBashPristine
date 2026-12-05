---
name: issuebash-bash-key
description: Operate and update GitHub Actions issue-comment command execution workflows and poll issue comments or workflow jobs for runner results. Triggers when an agent is asked or instructed to repurpose a GitHub repository issue comment as a text input surface AND EITHER (1) a README.md scoped to the repository, workspace, or child folder specifically designates the scoped issue as a command-line interface or virtual terminal and designates creating and/or editing comments as the trigger to validate or execute the scoped comment body per a shell, terminal, or CLI contract (such as Bash, WSL, PowerShell, Python, Node, or git/gh), OR (2) the issue body of the scoped issue, where the comment will be added, specifically designates that issue as a command-line interface or virtual terminal and designates creating and/or editing comments as the trigger to validate or execute the scoped comment body per a shell, terminal, or CLI contract (such as Bash, WSL, PowerShell, Python, Node, or git/gh).
---

# issuebash-bash-key

Read the scoped issue contract, submit a contractually valid comment as a command-line execution input, track the comment ID and GitHub Actions job until completion, retrieve results from the contractually designated surface, and troubleshoot failed jobs without surface output.

## When to Use

* An agent is asked or instructed to repurpose a GitHub repository issue comment as a text input surface AND EITHER:
  * A `README.md` scoped to the repository, workspace, or child folder specifically designates the scoped issue as a command-line interface or virtual terminal and designates creating and/or editing comments as the trigger to validate or execute the scoped comment body per a shell, terminal, or CLI contract (such as Bash, WSL, PowerShell, Python, Node, or `git`/`gh`).
  * The issue body of the scoped issue, where the comment will be added, specifically designates that issue as a command-line interface or virtual terminal and designates creating and/or editing comments as the trigger to validate or execute the scoped comment body per a shell, terminal, or CLI contract (such as Bash, WSL, PowerShell, Python, Node, or `git`/`gh`).
* Reading the scoped issue body to extract the valid comment contract, submitting a contractually valid comment, recording the comment ID, and polling GitHub Actions runs/jobs for the result.
* Updating workflow YAML to pass secrets such as `secrets.BASH_KEY` into step environments for authenticated `GET` and `POST` requests.
* Troubleshooting a failed job that does not generate a result on the contractually designated surface.
* Extending or maintaining skill files under `skill/` in the target repository.

## Steps

1. Confirm the primary condition and at least one OR-branch before acting: (a) the task asks or instructs repurposing a GitHub repository issue comment as a text input surface, AND EITHER (b1) a `README.md` scoped to the repository, workspace, or child folder explicitly designates the scoped issue as a CLI or virtual terminal and designates creating and/or editing comments as the trigger to validate or execute the scoped comment body under a shell, terminal, or CLI contract, OR (b2) the issue body of the scoped issue, where the comment will be added, explicitly designates that issue as a CLI or virtual terminal and designates creating and/or editing comments as the trigger to validate or execute the scoped comment body under a shell, terminal, or CLI contract.
2. Read or fetch the scoped issue body to find the contract for entering valid comments in the scoped issue. Treat contractually valid comments as the equivalent of command-line inputs to an execution or shell environment, and treat creating or editing a comment in the scoped issue as submitting the contractually resolved command line for immediate execution under the contract.
3. Choose a skill directory and `SKILL.md` `name` matching `1` to `64` lowercase letters (`a-z`), numbers (`0-9`), and single hyphens (`-`) without leading, trailing, or consecutive hyphens.
4. In workflow YAML, map required secrets (such as `secrets.BASH_KEY`) into step `env` (for example `BASH_KEY: ${{ secrets.BASH_KEY }}` and `GH_TOKEN: ${{ secrets.BASH_KEY || github.token }}`) so authenticated API `GET` and `POST` requests have credentials without embedding literal secret expressions inside issue comment bodies.
5. Submit the contractually valid comment (such as a single-key JSON command payload `{"$": "<chained command>"}`), chaining multi-step shell commands with `&&` in Bash or `;` in PowerShell so failures surface clearly. Assert that a command line under the scope contract has been submitted for execution and that the submitter is the executor of that command line.
6. Record the `commentid` and immediately fetch the most recent GitHub Actions jobs referencing that `commentid`. Check recent running and completed jobs for this search task, poll the search until a candidate is found, and poll the candidate until the run completes in either `success` or `fail` state.
7. Within the completed scoped run, read the result from the contractually designated surface (such as the bot response comment and any uploaded artifact path). If a job fails without generating a result to that surface, troubleshoot the failed job using `process-error-troubleshooting` (write a procedure covering framing the failure, isolating the single root cause, deciding a bounded solution, implementing the fix cleanly, and verifying full end-to-end execution).
8. Keep `SKILL.md` concise and place detailed examples, schemas, or reference notes in `references/` or `scripts/` when needed.

## Example Trigger Scenarios and Step-by-Step Walkthroughs

### Scenario 1: Scoped Repository README Designates Issue as Virtual Bash Terminal

* **Trigger Prompt:** "Use Issue #1 in `BestNameYet/IssueBashPristine` as the command input surface to check `git status` and list recent commits in the workspace."
* **Trigger Gate Check:** Primary condition holds (issue comment repurposed as a text input surface) and OR-branch 1 holds (scoped `README.md` designates Issue #1 as a virtual terminal/CLI triggered by comment creation or editing).
* **Step-by-Step Walkthrough:**
  1. Read the scoped `README.md` to confirm Issue #1 is designated as a CLI/virtual terminal and comment creation/editing triggers execution.
  2. Fetch Issue #1 body and extract the valid comment schema (for example, `{"$": "<command>"}`).
  3. Treat the valid comment as a shell command-line input and comment creation/editing as immediate command submission.
  4. Post the contractually valid comment (`{"$": "git status && git log -n 5 --oneline"}`) to Issue #1, assert that a command line under the scope contract has been submitted for execution, and assert that the submitter is the executor of that command line.
  5. Record `commentid` from the created comment response.
  6. Query recent running and completed GitHub Actions jobs referencing `commentid`, poll the search until a candidate run appears, and poll that candidate run until it completes in `success` or `fail`.
  7. Read the result from the contractually designated surface (bot response comment or workflow artifact).

### Scenario 2: Scoped Issue Body Designates Issue as CLI Surface with Edited Comment Trigger

* **Trigger Prompt:** "Add a comment on Issue #4 in `BestNameYet/IssueBashPristine` to inspect Python and Node versions on the runner, then edit it if needed to check `git branch --show-current`."
* **Trigger Gate Check:** Primary condition holds (issue comment repurposed as a text input surface) and OR-branch 2 holds (Issue #4 body designates the issue as a CLI/virtual terminal triggered by comment creation and/or editing).
* **Step-by-Step Walkthrough:**
  1. Fetch Issue #4 body and verify that Issue #4 designates itself as a CLI/virtual terminal where creating or editing a comment validates and executes the comment body under a shell/CLI contract.
  2. Extract the valid comment format from Issue #4 body.
  3. Post the initial contractually valid comment (`{"$": "python3 --version && node --version"}`), assert submission of the command line under the contract, and assert that the submitter is the executor.
  4. Record the initial `commentid`, poll recent running and completed GitHub Actions jobs for that `commentid` until a candidate run appears, and poll until the run reaches `success` or `fail`.
  5. When editing the comment to `{"$": "git branch --show-current && git status -s"}`, treat the edit as immediate submission of a new command line under the contract, record the updated or target `commentid`, and poll recent running and completed GitHub Actions jobs until a candidate run completes in `success` or `fail`.
  6. Retrieve the output from the contractually designated surface.

### Scenario 3: Failed Job Without Output on the Designated Surface

* **Trigger Prompt:** "Run a test command via a comment on Issue #1 to verify environment variables, and follow up if the workflow fails without posting a result."
* **Trigger Gate Check:** Primary condition holds (issue comment repurposed as a text input surface) and OR-branch 1 or 2 holds (scoped `README.md` or Issue #1 body designates the issue as a CLI/virtual terminal triggered by comment creation or editing).
* **Step-by-Step Walkthrough:**
  1. Fetch Issue #1 body to confirm the valid comment contract.
  2. Submit the contractually valid comment (`{"$": "env | sort && pwd"}`), assert command-line submission under the contract, and assert that the submitter is the executor.
  3. Record `commentid` and poll recent running and completed GitHub Actions jobs referencing `commentid` until a candidate run is found and finishes in `success` or `fail`.
  4. Inspect the contractually designated surface for the run result. When the job ends in `fail` without generating a result on that surface, transition to `process-error-troubleshooting`: frame the failure, isolate the single root cause, decide a bounded solution, implement the fix cleanly (such as mapping required secrets in workflow `env` rather than comment text), and re-run end-to-end verification.

## Gotchas

* Do not trigger on general GitHub issue workflows when the prompt does not repurpose an issue comment as a text input surface or when neither a scoped `README.md` nor the target issue body designates the issue as a CLI/virtual terminal triggered by comment creation or editing.
* Do not treat comment creation or editing as passive note-taking when governed by the issue contract; it submits the resolved command line for immediate execution with the submitter as executor.
* Do not stop polling before a candidate run referencing `commentid` is found or before that run finishes in a `success` or `fail` state.
* Do not skip `process-error-troubleshooting` when a job fails without producing a result on the contractually designated surface.
* Do not pass literal `${{ secrets.BASH_KEY }}` inside an issue comment payload expecting GitHub Actions secret expansion; secrets must be mapped in the workflow YAML `env` block.
* Do not assume `GH_TOKEN` or `gh auth` is already logged in on the runner without checking configured tokens or git extraheaders first.
* Do not leave skill `name` mismatched with its directory name or use uppercase letters, spaces, or underscores.
