# Category Execution Examples

Full step-by-step execution examples for each of the six trigger categories, using context-aware commands and covering every required skill action: reading the scoped issue contract, submitting a valid comment payload, asserting submission and executor identity, recording `commentid`, polling GitHub Actions jobs/runs until `success` or `fail`, reading the designated output surface, and escalating to `process-error-troubleshooting` when a job fails without surface output.

## 1. Environment & Runtime Inspection

* **Scenario Utterance:** Check available memory and free RAM inside the WSL2 container.
* **Context & Scope:** Issue #1 in `BestNameYet/IssueBashPristine` is designated by `README.md` and the issue body as a CLI/virtual terminal triggered by comment creation or editing, accepting single-key JSON payloads `{"$": "<command>"}` in Ubuntu WSL2 (`home-001`).
* **Execution Steps & Context-Aware Commands:**
  1. **Verify contract & read issue body:** Fetch issue #1 in `BestNameYet/IssueBashPristine` (`gh issue view 1 --repo BestNameYet/IssueBashPristine --json body`) and confirm `README.md` designates the issue comment surface as a CLI terminal.
  2. **Submit contractually valid comment & capture `commentid`:** Post a comment with `{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && free -h && cat /proc/meminfo | head -n 5"}` via `gh issue comment 1 --repo BestNameYet/IssueBashPristine --body '{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && free -h && cat /proc/meminfo | head -n 5"}'`, recording the returned comment ID (`commentid`).
  3. **Assert submission & executor identity:** Confirm the command payload was submitted under the scoped contract and that the authenticated submitter (`BestNameYet`) is recorded as the command executor.
  4. **Poll GitHub Actions runs/jobs:** Query recent and completed workflow runs referencing `commentid` (`gh run list --repo BestNameYet/IssueBashPristine --limit 10 --json databaseId,status,conclusion,headBranch,displayTitle`), poll until the matching candidate run is found, and poll (`gh run view <run_id> --repo BestNameYet/IssueBashPristine --json status,conclusion,jobs`) until it finishes in `success` or `fail`.
  5. **Read designated surface (or troubleshoot failure):** Inspect the issue comments (`gh issue view 1 --repo BestNameYet/IssueBashPristine --comments`) for the runner output receipt; if the job fails with no surface output, invoke `process-error-troubleshooting` (frame failure, isolate root cause, bound fix, apply cleanly, verify end-to-end).

## 2. Service & Network Lifecycle Control

* **Scenario Utterance:** Route tunnel traffic through vpc-tunnel.internal on port 8765 instead of the public subdomain.
* **Context & Scope:** Scoped issue CLI in `BestNameYet/IssueBashPristine` governs tunnel and daemon lifecycle operations on port `8765` targeting `vpc-tunnel.internal`.
* **Execution Steps & Context-Aware Commands:**
  1. **Verify contract & read issue body:** Inspect the scoped issue body (`gh issue view 1 --repo BestNameYet/IssueBashPristine --json body`) and `README.md` to verify comment-triggered CLI execution rules.
  2. **Submit contractually valid comment & capture `commentid`:** Submit `{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && ss -tulpn | grep 8765 || true"}` via `gh issue comment 1 --repo BestNameYet/IssueBashPristine --body '{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && ss -tulpn | grep 8765 || true"}'`, saving the created `commentid`.
  3. **Assert submission & executor identity:** Verify the command line was submitted under the issue contract and executed under the submitter's identity.
  4. **Poll GitHub Actions runs/jobs:** Search running and completed runs (`gh run list --repo BestNameYet/IssueBashPristine --limit 10`) until the candidate run for `commentid` appears, then poll `gh run view <run_id>` until completion (`success` or `fail`).
  5. **Read designated surface (or troubleshoot failure):** Read the bot response comment on issue #1 (`gh issue view 1 --repo BestNameYet/IssueBashPristine --comments`) for the port/tunnel output; if the job fails without surface output, execute `process-error-troubleshooting`.

## 3. Codebase & Tooling Refactoring

* **Scenario Utterance:** Refactor the standalone worker to expose a single consolidated bash execution tool.
* **Context & Scope:** Scoped issue CLI contract in `BestNameYet/IssueBashPristine` or target repository governs source edits and chained command execution.
* **Execution Steps & Context-Aware Commands:**
  1. **Verify contract & read issue body:** Fetch the scoped issue body (`gh issue view 1 --repo BestNameYet/IssueBashPristine --json body`) and check `README.md` for CLI comment contract compliance.
  2. **Submit contractually valid comment & capture `commentid`:** Post `{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && git status -s && ls -la"}` via `gh issue comment 1 --repo BestNameYet/IssueBashPristine --body '{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && git status -s && ls -la"}'`, capturing `commentid`.
  3. **Assert submission & executor identity:** Assert that the comment was submitted as a command line under the contract with the submitter as executor.
  4. **Poll GitHub Actions runs/jobs:** Poll recent running and completed runs (`gh run list --repo BestNameYet/IssueBashPristine --limit 10`) until the candidate run referencing `commentid` is found, then poll `gh run view <run_id>` until `success` or `fail`.
  5. **Read designated surface (or troubleshoot failure):** Retrieve the result from the designated issue comment or artifact; if the job fails without generating surface output, run `process-error-troubleshooting`.

## 4. Workspace & Governance Artifact Authoring

* **Scenario Utterance:** Create a new workspace in local-machine for the Windows-native server with context artifacts enabled.
* **Context & Scope:** Scoped issue CLI contract in `BestNameYet/IssueBashPristine` governs creating workspace directories and governance files across repositories (`local-machine` / `IssueBashPristine`).
* **Execution Steps & Context-Aware Commands:**
  1. **Verify contract & read issue body:** Read the scoped issue body (`gh issue view 1 --repo BestNameYet/IssueBashPristine --json body`) and `README.md` to confirm CLI comment-triggered execution.
  2. **Submit contractually valid comment & capture `commentid`:** Submit `{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && pwd && ls -la skill/issuebash-bash-key"}` via `gh issue comment 1 --repo BestNameYet/IssueBashPristine --body '{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && pwd && ls -la skill/issuebash-bash-key"}'`, recording `commentid`.
  3. **Assert submission & executor identity:** Confirm the command line was submitted under the scope contract by the submitter acting as executor.
  4. **Poll GitHub Actions runs/jobs:** Check recent running and completed runs (`gh run list --repo BestNameYet/IssueBashPristine --limit 10`) until a candidate run for `commentid` is found, then poll `gh run view <run_id>` until `success` or `fail`.
  5. **Read designated surface (or troubleshoot failure):** Check issue #1 comments or artifact outputs for the result; if the job fails without surface output, apply `process-error-troubleshooting`.

## 5. Data, Spreadsheet & External App Automation

* **Scenario Utterance:** Schedule an automated script to log API call metrics into a local database.
* **Context & Scope:** Scoped issue CLI contract in `BestNameYet/IssueBashPristine` governs running metric-logging and data-pipeline scripts in the execution environment.
* **Execution Steps & Context-Aware Commands:**
  1. **Verify contract & read issue body:** Fetch issue #1 (`gh issue view 1 --repo BestNameYet/IssueBashPristine --json body`) and verify the `README.md` / issue-body CLI contract.
  2. **Submit contractually valid comment & capture `commentid`:** Post `{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && python3 --version && ls -la"}` via `gh issue comment 1 --repo BestNameYet/IssueBashPristine --body '{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && python3 --version && ls -la"}'`, recording `commentid`.
  3. **Assert submission & executor identity:** Assert that a contractually valid command line was submitted and that the submitter is the executor.
  4. **Poll GitHub Actions runs/jobs:** Poll `gh run list --repo BestNameYet/IssueBashPristine --limit 10` until the candidate run for `commentid` appears, then poll `gh run view <run_id>` until completion (`success` or `fail`).
  5. **Read designated surface (or troubleshoot failure):** Read the output from the designated issue comment surface; if the job fails without surface output, troubleshoot with `process-error-troubleshooting`.

## 6. Simulation, Rendering & Literature Retrieval

* **Scenario Utterance:** Design a 3D container-and-port geometry specification in JSON and render it with numpy and matplotlib.
* **Context & Scope:** Scoped issue CLI contract in `BestNameYet/IssueBashPristine` governs running numerical/plotting scripts and checking generated outputs.
* **Execution Steps & Context-Aware Commands:**
  1. **Verify contract & read issue body:** Inspect issue #1 (`gh issue view 1 --repo BestNameYet/IssueBashPristine --json body`) and `README.md` to confirm the scoped CLI issue contract.
  2. **Submit contractually valid comment & capture `commentid`:** Submit `{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && python3 -c 'import sys; print(sys.version)' && git log -n 3 --oneline"}` via `gh issue comment 1 --repo BestNameYet/IssueBashPristine --body '{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && python3 -c '\''import sys; print(sys.version)'\'' && git log -n 3 --oneline"}'`, saving `commentid`.
  3. **Assert submission & executor identity:** Confirm command-line submission under the scope contract and assert executor identity matches the submitter.
  4. **Poll GitHub Actions runs/jobs:** Poll recent running and completed runs (`gh run list --repo BestNameYet/IssueBashPristine --limit 10`) until the candidate run for `commentid` is found, then poll `gh run view <run_id>` until `success` or `fail`.
  5. **Read designated surface (or troubleshoot failure):** Read the result from the contractually designated surface (issue comment or uploaded artifact); if the job fails without producing surface output, invoke `process-error-troubleshooting`.
