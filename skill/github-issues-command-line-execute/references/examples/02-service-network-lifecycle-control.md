# Category 2: Service & Network Lifecycle Control Execution Example

* **Scenario Utterance:** Route tunnel traffic through vpc-tunnel.internal on port 8765 instead of the public subdomain.
* **Context & Scope:** Scoped issue CLI in `BestNameYet/IssueBashPristine` governs tunnel and daemon lifecycle operations on port `8765` targeting `vpc-tunnel.internal`.
* **Execution Steps & Context-Aware Commands:**
  1. **Verify contract & read issue body:** Inspect the scoped issue body (`gh issue view 1 --repo BestNameYet/IssueBashPristine --json body`) and `README.md` to verify comment-triggered CLI execution rules.
  2. **Submit contractually valid comment & capture `commentid`:** Submit `{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && ss -tulpn | grep 8765 || true"}` via `gh issue comment 1 --repo BestNameYet/IssueBashPristine --body '{"$": "cd /mnt/c/Users/samue/Documents/GitHub/IssueBashPristine && ss -tulpn | grep 8765 || true"}'`, saving the created `commentid`.
  3. **Assert submission & executor identity:** Verify the command line was submitted under the issue contract and executed under the submitter's identity.
  4. **Poll GitHub Actions runs/jobs:** Search running and completed runs (`gh run list --repo BestNameYet/IssueBashPristine --limit 10`) until the candidate run for `commentid` appears, then poll `gh run view <run_id>` until completion (`success` or `fail`).
  5. **Read designated surface (or troubleshoot failure):** Read the bot response comment on issue #1 (`gh issue view 1 --repo BestNameYet/IssueBashPristine --comments`) for the port/tunnel output; if the job fails without surface output, execute `process-error-troubleshooting`.
