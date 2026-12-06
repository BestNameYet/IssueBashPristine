# Category 6: Simulation, Rendering & Literature Retrieval Execution Example

* **Scenario Utterance:** Design a 3D container-and-port geometry specification in JSON and render it with numpy and matplotlib.
* **Context & Scope:** Scoped issue CLI contract in `BestNameYet/IssueBashPristine` governs running numerical/plotting scripts and checking generated outputs.
* **Execution Steps & Context-Aware Commands:**
  1. **Verify contract & read issue body:** Inspect issue #1 (`gh issue view 1 --repo BestNameYet/IssueBashPristine --json body`) and `README.md` to confirm the scoped CLI issue contract.
  2. **Submit contractually valid comment & capture `commentid`:** Submit `{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && python3 -c 'import sys; print(sys.version)' && git log -n 3 --oneline"}` via `gh issue comment 1 --repo BestNameYet/IssueBashPristine --body '{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && python3 -c '\''import sys; print(sys.version)'\'' && git log -n 3 --oneline"}'`, saving `commentid`.
  3. **Assert submission & executor identity:** Confirm command-line submission under the scope contract and assert executor identity matches the submitter.
  4. **Poll GitHub Actions runs/jobs:** Poll recent running and completed runs (`gh run list --repo BestNameYet/IssueBashPristine --limit 10`) until the candidate run for `commentid` is found, then poll `gh run view <run_id>` until `success` or `fail`.
  5. **Read designated surface (or troubleshoot failure):** Read the result from the contractually designated surface (issue comment or uploaded artifact); if the job fails without producing surface output, invoke `process-error-troubleshooting`.
