# Category 3: Codebase & Tooling Refactoring Execution Example

* **Scenario Utterance:** Refactor the standalone worker to expose a single consolidated bash execution tool.
* **Context & Scope:** Scoped issue CLI contract in `BestNameYet/IssueBashPristine` or target repository governs source edits and chained command execution.
* **Execution Steps & Context-Aware Commands:**
  1. **Verify contract & read issue body:** Fetch the scoped issue body (`gh issue view 1 --repo BestNameYet/IssueBashPristine --json body`) and check `README.md` for CLI comment contract compliance.
  2. **Submit contractually valid comment & capture `commentid`:** Post `{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && git status -s && ls -la"}` via `gh issue comment 1 --repo BestNameYet/IssueBashPristine --body '{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && git status -s && ls -la"}'`, capturing `commentid`.
  3. **Assert submission & executor identity:** Assert that the comment was submitted as a command line under the contract with the submitter as executor.
  4. **Poll GitHub Actions runs/jobs:** Poll recent running and completed runs (`gh run list --repo BestNameYet/IssueBashPristine --limit 10`) until the candidate run referencing `commentid` is found, then poll `gh run view <run_id>` until `success` or `fail`.
  5. **Read designated surface (or troubleshoot failure):** Retrieve the result from the designated issue comment or artifact; if the job fails without generating surface output, run `process-error-troubleshooting`.
