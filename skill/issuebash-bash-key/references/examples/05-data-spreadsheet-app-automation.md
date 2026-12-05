# Category 5: Data, Spreadsheet & External App Automation Execution Example

* **Scenario Utterance:** Schedule an automated script to log API call metrics into a local database.
* **Context & Scope:** Scoped issue CLI contract in `BestNameYet/IssueBashPristine` governs running metric-logging and data-pipeline scripts in the execution environment.
* **Execution Steps & Context-Aware Commands:**
  1. **Verify contract & read issue body:** Fetch issue #1 (`gh issue view 1 --repo BestNameYet/IssueBashPristine --json body`) and verify the `README.md` / issue-body CLI contract.
  2. **Submit contractually valid comment & capture `commentid`:** Post `{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && python3 --version && ls -la"}` via `gh issue comment 1 --repo BestNameYet/IssueBashPristine --body '{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && python3 --version && ls -la"}'`, recording `commentid`.
  3. **Assert submission & executor identity:** Assert that a contractually valid command line was submitted and that the submitter is the executor.
  4. **Poll GitHub Actions runs/jobs:** Poll `gh run list --repo BestNameYet/IssueBashPristine --limit 10` until the candidate run for `commentid` appears, then poll `gh run view <run_id>` until completion (`success` or `fail`).
  5. **Read designated surface (or troubleshoot failure):** Read the output from the designated issue comment surface; if the job fails without surface output, troubleshoot with `process-error-troubleshooting`.
