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
8. Keep `SKILL.md` concise and place detailed examples, schemas, or reference notes in `references/` or `scripts/` when needed (see `references/utterance-mapping.md` for the full 60-utterance array, category assignments, and CLI mapping reasoning).

## Scenarios

Note: All listed prompts are simplified examples of prompts that exist in the same space—plain, non-embodied software or workflow utterances that map onto the contract without repeating contract boilerplate or embedding raw command syntax.

### Scenario 1: Creating a New Comment on a Scoped Issue to Run a Command

* **Trigger Heuristic:**
  * The utterance requests running or executing a non-embodied software, environment, or workflow task where the active scope has a `README.md` or issue body designating a GitHub issue as a CLI/virtual terminal triggered by comment creation or editing, and the user submits a concise operational utterance (or simplified variant in that space) rather than restating the contract or embedding machine JSON payloads.
* **Simplified Verbatim Prompts (Same Prompt Space):**
  > Deploy `hbbs`, `hbbr`, and `gohttpserver` on Ubuntu WSL2 and verify the stack.
  > Set up facial embedding matching in GitHub Actions with `onnxruntime` and `numpy`.
* **Equivalent Prompts:**
  * "Generate raw RGB and PPM image byte streams in Python using Pillow."
  * "Design a 3D container-and-port geometry spec in JSON and render it with `numpy` and `matplotlib`."
* **Step-by-Step Agent Walkthrough:**
  1. Verify that the task targets a non-embodied software/workflow action and that the active `README.md` or scoped issue body designates the target issue as a CLI/virtual terminal triggered by comment creation or editing.
  2. Read or fetch the scoped issue body to extract the valid comment contract, treating contractually valid comments as command-line inputs to the execution/shell environment.
  3. Create a contractually valid comment translating the requested task into a valid command payload, assert that a command line under the scope contract has been submitted for execution, and assert that the submitter is the executor of that command line.
  4. Record the `commentid` of the newly created comment and immediately fetch the most recent GitHub Actions jobs referencing that `commentid`.
  5. Poll recent running and completed jobs until a candidate is found, then poll the candidate until the run completes in either `success` or `fail` state.
  6. Read the result from the contractually designated surface once the run completes.

### Scenario 2: Editing a Scoped Issue Comment to Execute a Follow-Up Task

* **Trigger Heuristic:**
  * The utterance asks to update, route, configure, or set up a software or workflow change within an active issue-comment CLI scope where comment creation or editing triggers execution under a `README.md` or issue-body contract, and the user speaks a plain operational directive (a simplified example in that space) without repeating contract rules.
* **Simplified Verbatim Prompts (Same Prompt Space):**
  > Route the tunnel traffic through `vpc-tunnel.internal` on port 8765 instead of the public subdomain.
  > Create a new workspace in `local-machine` for the Windows-native server with context artifacts turned on.
* **Equivalent Prompts:**
  * "Refactor the standalone worker to expose a single consolidated bash tool."
  * "Set up a cell-pointer state machine in Google Sheets using JSON return schemas."
* **Step-by-Step Agent Walkthrough:**
  1. Confirm the active scope has a `README.md` or issue body designating the target issue as a CLI/virtual terminal triggered by comment creation or editing.
  2. Read or fetch the scoped issue body to confirm the valid comment contract and execution rules.
  3. Edit or submit a contractually valid comment on the scoped issue, asserting that a command line under the scope contract has been submitted for execution and that the submitter is the executor of that command line.
  4. Record the `commentid` and immediately fetch recent running and completed GitHub Actions jobs referencing that `commentid`.
  5. Poll the search until a candidate run is found, and poll the candidate until it reaches a `success` or `fail` state.
  6. Retrieve the output from the contractually designated surface upon completion.

### Scenario 3: Troubleshooting a Failed Execution Job Without Designated Surface Output

* **Trigger Heuristic:**
  * The utterance requests running or setting up a non-embodied workflow or environment task under an active issue-comment CLI contract (`README.md` or issue body), and the resulting GitHub Actions job fails without generating output on the contractually designated surface, requiring escalation to `@process-error-troubleshooting`.
* **Simplified Verbatim Prompts (Same Prompt Space):**
  > Run lightweight quantized models on the Windows host and route heavy coding to external APIs.
  > Assemble `ENGINEERING_STANDARDS.md` from the Python style guide, code review guide, and error codes.
* **Equivalent Prompts:**
  * "Build a daily Google Drive inventory dashboard script with Google Apps Script."
  * "Build a DOM `MutationObserver` bridge with prime-framed envelopes for the web interface."
* **Step-by-Step Agent Walkthrough:**
  1. Confirm the active scope's `README.md` or issue body designates the issue as a CLI/virtual terminal triggered by comment creation or editing.
  2. Read or fetch the scoped issue body to find the contract for valid comments and submit a contractually valid comment asserting command-line submission and executor identity.
  3. Record the `commentid` and immediately fetch the most recent GitHub Actions jobs referencing that `commentid`, checking recent running and completed jobs.
  4. Poll the search until a candidate is found, and poll the candidate until the run completes in either `success` or `fail` state.
  5. Inspect the completed run to read the result from the contractually designated surface.
  6. Because the job fails without generating a result on that surface, troubleshoot the failed job using `@process-error-troubleshooting` (framing the failure, isolating the single root cause, deciding a bounded solution, implementing the fix cleanly, and verifying full end-to-end execution).

## Gotchas

* Do not trigger on general GitHub issue workflows when the prompt does not repurpose an issue comment as a text input surface or when neither a scoped `README.md` nor the target issue body designates the issue as a CLI/virtual terminal triggered by comment creation or editing.
* Do not treat comment creation or editing as passive note-taking when governed by the issue contract; it submits the resolved command line for immediate execution with the submitter as executor.
* Do not stop polling before a candidate run referencing `commentid` is found or before that run finishes in a `success` or `fail` state.
* Do not skip `process-error-troubleshooting` when a job fails without producing a result on the contractually designated surface.
* Do not pass literal `${{ secrets.BASH_KEY }}` inside an issue comment payload expecting GitHub Actions secret expansion; secrets must be mapped in the workflow YAML `env` block.
* Do not assume `GH_TOKEN` or `gh auth` is already logged in on the runner without checking configured tokens or git extraheaders first.
* Do not leave skill `name` mismatched with its directory name or use uppercase letters, spaces, or underscores.
