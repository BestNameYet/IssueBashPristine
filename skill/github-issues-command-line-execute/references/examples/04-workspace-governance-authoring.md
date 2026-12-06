# Category 4: Workspace & Governance Artifact Authoring Execution Example

* **Scenario Utterance:** Create a new workspace in local-machine for the Windows-native server with context artifacts enabled.
* **Context & Scope:** Scoped issue CLI contract in `BestNameYet/IssueBashPristine` governs creating workspace directories and governance files across repositories (`local-machine` / `IssueBashPristine`).
* **Execution Steps & Context-Aware Commands:**
  1. **Verify contract & read issue body:** Read the scoped issue body (`gh issue view 1 --repo BestNameYet/IssueBashPristine --json body`) and `README.md` to confirm CLI comment-triggered execution.
  2. **Submit contractually valid comment & capture `commentid`:** Submit `{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && pwd && ls -la skill/github-issues-command-line-execute"}` via `gh issue comment 1 --repo BestNameYet/IssueBashPristine --body '{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && pwd && ls -la skill/github-issues-command-line-execute"}'`, recording `commentid`.
  3. **Assert submission & executor identity:** Confirm the command line was submitted under the scope contract by the submitter acting as executor.
  4. **Poll GitHub Actions runs/jobs:** Check recent running and completed runs (`gh run list --repo BestNameYet/IssueBashPristine --limit 10`) until a candidate run for `commentid` is found, then poll `gh run view <run_id>` until `success` or `fail`.
  5. **Read designated surface (or troubleshoot failure):** Check issue #1 comments or artifact outputs for the result; if the job fails without surface output, apply `process-error-troubleshooting`.
