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

## Scenarios

### Scenario 1: Creating a New Comment on a Scoped Issue Designated by README or Issue Body

* **Verbatim Prompts:**
  > Read/fetch the scoped Issue body to find the contract for entering valid comments in the scope Issue.
  > Understand that the contract implicitly asserts that contractually valid comments are the equivalent of command-line inputs to an execution/shell environment. Moreover, by creating or editing a comment in the scope Issue, the agents has submitted the command-line-as-contractually-resolved-comment for immediate execution per the terms of the scope contract.
  > Submit the contractually valid comment, and assert that a command-line under the scope contract has been submitted for execution, assert that the submitter is the executor of that command-line.
  > Record the commentid and immediately fetch the most recent Github Action jobs which references that commentid. Check recent running and completed jobs for this search task, poll the search until a candidate is found, and poll the candidate until the run completes in either success or fail state, in the scoped run find the result in the contractually designated surface, or it a job fails without generating a result to that surface, troubleshoot the failed job using @process-error-troubleshooting.
  > Use that prompt to update the skill definition
* **Equivalent Prompts:**
  * "Fetch the scoped Issue body to find the valid comment contract, treat valid comments as command-line inputs to the execution/shell environment, create a valid comment to submit the command line for immediate execution, assert submission under the contract and that the submitter is the executor, record commentid, poll recent running and completed GitHub Actions jobs referencing commentid until a candidate completes in success or fail state, and read the result from the designated surface or troubleshoot via @process-error-troubleshooting if a job fails without generating a result to that surface."
  * "Use the scoped Issue as a command-line input surface per its contract: submit a valid comment, assert command-line submission and executor identity, record commentid, poll GitHub Actions jobs referencing commentid until completion, and retrieve the result from the designated surface or use @process-error-troubleshooting on failure without surface output."
* **Step-by-Step Agent Walkthrough:**
  1. Read/fetch the scoped issue body to find the contract for entering valid comments in the scoped issue.
  2. Treat contractually valid comments as command-line inputs to an execution/shell environment, and treat creating or editing a comment in the scoped issue as submitting the contractually resolved command line for immediate execution per the contract.
  3. Submit (create) the contractually valid comment, assert that a command line under the scope contract has been submitted for execution, and assert that the submitter is the executor of that command line.
  4. Record the `commentid` of the newly created comment.
  5. Immediately fetch the most recent GitHub Actions jobs referencing that `commentid`, checking recent running and completed jobs for the search task.
  6. Poll the search until a candidate run referencing `commentid` is found, and poll the candidate until the run completes in either `success` or `fail` state.
  7. In the completed scoped run, read the result from the contractually designated surface; if a job fails without generating a result to that surface, troubleshoot the failed job using `@process-error-troubleshooting`.

### Scenario 2: Editing an Existing Comment on a Scoped Issue to Submit a New Command Line

* **Verbatim Prompts:**
  > Read/fetch the scoped Issue body to find the contract for entering valid comments in the scope Issue.
  > Understand that the contract implicitly asserts that contractually valid comments are the equivalent of command-line inputs to an execution/shell environment. Moreover, by creating or editing a comment in the scope Issue, the agents has submitted the command-line-as-contractually-resolved-comment for immediate execution per the terms of the scope contract.
  > Submit the contractually valid comment, and assert that a command-line under the scope contract has been submitted for execution, assert that the submitter is the executor of that command-line.
  > Record the commentid and immediately fetch the most recent Github Action jobs which references that commentid. Check recent running and completed jobs for this search task, poll the search until a candidate is found, and poll the candidate until the run completes in either success or fail state, in the scoped run find the result in the contractually designated surface, or it a job fails without generating a result to that surface, troubleshoot the failed job using @process-error-troubleshooting.
  > Use that prompt to update the skill definition
* **Equivalent Prompts:**
  * "Fetch the scoped Issue body for its valid comment contract, edit a comment in the scoped Issue with a contractually valid command line, assert that a command line under the scope contract has been submitted for execution and that the submitter is the executor, record commentid, poll recent running and completed GitHub Actions jobs referencing commentid until a candidate completes in success or fail state, and read the result from the designated surface or troubleshoot via @process-error-troubleshooting if a job fails without surface output."
  * "Update the scoped Issue comment per its contract so the edited comment acts as a shell command-line input submitted immediately for execution, record commentid, poll GitHub Actions jobs referencing commentid until success or fail, and retrieve the result from the designated surface or run @process-error-troubleshooting if it fails without generating a result to that surface."
* **Step-by-Step Agent Walkthrough:**
  1. Read/fetch the scoped issue body to find the contract for entering valid comments in the scoped issue.
  2. Treat contractually valid comments as command-line inputs to an execution/shell environment, and treat editing a comment in the scoped issue as submitting the contractually resolved command line for immediate execution per the contract.
  3. Submit (edit) the contractually valid comment, assert that a command line under the scope contract has been submitted for execution, and assert that the submitter is the executor of that command line.
  4. Record the `commentid` of the edited comment.
  5. Immediately fetch the most recent GitHub Actions jobs referencing that `commentid`, checking recent running and completed jobs for the search task.
  6. Poll the search until a candidate run referencing `commentid` is found, and poll the candidate until the run completes in either `success` or `fail` state.
  7. In the completed scoped run, read the result from the contractually designated surface; if a job fails without generating a result to that surface, troubleshoot the failed job using `@process-error-troubleshooting`.

### Scenario 3: Handling a Failed Job Without Designated Surface Output via `@process-error-troubleshooting`

* **Verbatim Prompts:**
  > Read/fetch the scoped Issue body to find the contract for entering valid comments in the scope Issue.
  > Understand that the contract implicitly asserts that contractually valid comments are the equivalent of command-line inputs to an execution/shell environment. Moreover, by creating or editing a comment in the scope Issue, the agents has submitted the command-line-as-contractually-resolved-comment for immediate execution per the terms of the scope contract.
  > Submit the contractually valid comment, and assert that a command-line under the scope contract has been submitted for execution, assert that the submitter is the executor of that command-line.
  > Record the commentid and immediately fetch the most recent Github Action jobs which references that commentid. Check recent running and completed jobs for this search task, poll the search until a candidate is found, and poll the candidate until the run completes in either success or fail state, in the scoped run find the result in the contractually designated surface, or it a job fails without generating a result to that surface, troubleshoot the failed job using @process-error-troubleshooting.
  > Use that prompt to update the skill definition
* **Equivalent Prompts:**
  * "Fetch the scoped Issue body to read the valid comment contract, submit a valid comment asserting command-line submission and executor identity, record commentid, poll recent running and completed GitHub Actions jobs referencing commentid until a candidate finishes in success or fail state, check the contractually designated surface for the result, and if a job fails without generating a result to that surface, troubleshoot the failed job using @process-error-troubleshooting."
  * "Execute a command through the scoped Issue comment contract, record commentid, poll GitHub Actions jobs referencing commentid until completion, read the result from the designated surface, and escalate to @process-error-troubleshooting when the job fails without producing output on that surface."
* **Step-by-Step Agent Walkthrough:**
  1. Read/fetch the scoped issue body to find the contract for entering valid comments in the scoped issue.
  2. Treat contractually valid comments as command-line inputs to an execution/shell environment, and treat creating or editing a comment in the scoped issue as submitting the contractually resolved command line for immediate execution per the contract.
  3. Submit the contractually valid comment, assert that a command line under the scope contract has been submitted for execution, and assert that the submitter is the executor of that command line.
  4. Record the `commentid` and immediately fetch the most recent GitHub Actions jobs referencing that `commentid`, checking recent running and completed jobs for the search task.
  5. Poll the search until a candidate is found, and poll the candidate until the run completes in either `success` or `fail` state.
  6. Inspect the completed scoped run to find the result in the contractually designated surface.
  7. When the job fails without generating a result to that surface, troubleshoot the failed job using `@process-error-troubleshooting`.

## Gotchas

* Do not trigger on general GitHub issue workflows when the prompt does not repurpose an issue comment as a text input surface or when neither a scoped `README.md` nor the target issue body designates the issue as a CLI/virtual terminal triggered by comment creation or editing.
* Do not treat comment creation or editing as passive note-taking when governed by the issue contract; it submits the resolved command line for immediate execution with the submitter as executor.
* Do not stop polling before a candidate run referencing `commentid` is found or before that run finishes in a `success` or `fail` state.
* Do not skip `process-error-troubleshooting` when a job fails without producing a result on the contractually designated surface.
* Do not pass literal `${{ secrets.BASH_KEY }}` inside an issue comment payload expecting GitHub Actions secret expansion; secrets must be mapped in the workflow YAML `env` block.
* Do not assume `GH_TOKEN` or `gh auth` is already logged in on the runner without checking configured tokens or git extraheaders first.
* Do not leave skill `name` mismatched with its directory name or use uppercase letters, spaces, or underscores.
