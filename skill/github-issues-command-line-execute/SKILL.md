---
name: github-issues-command-line-execute
description: Run commands on a scoped GitHub issue designated by its README or body as a CLI or virtual terminal (such as Issue #1 in BestNameYet/IssueBashPristine) triggered by comment creation or editing, using `gh` and single-key `{"$": "..."}` JSON payloads.
---

# GitHub Issues Command Line Execute

Use this skill when an issue in a repository is designated by its `README.md` or issue body as a CLI or virtual terminal triggered by creating or editing a comment, and the user asks to run a command or execute work via that issue.

## References

* [Utterance Mapping Reference](references/utterance-mapping.md): Explains how natural-language utterances map to the skill and its six trigger categories, and routes each category to its canonical just-in-time example file (`references/examples/01-environment-runtime-inspection.md` through `references/examples/06-simulation-rendering-literature-retrieval.md`).

## Execution Steps

1. **Verify contract and read issue body.** Check the target repository's `README.md` and read the issue body (`gh issue view <issue_number> --repo <owner>/<repo> --json body`) to confirm the issue comment surface is designated as a CLI or virtual terminal.
2. **Submit contractually valid comment and capture `commentid`.** Post a comment whose body satisfies the issue contract (for example, `{"$": "<command>"}` with a single `$` key) using `gh issue comment <issue_number> --repo <owner>/<repo> --body '{"$": "<command>"}'`. Record the created comment ID (`commentid`).
3. **Assert submission and executor identity.** Confirm that a contractually valid command line was submitted and that the authenticated submitter is recorded as the command executor.
4. **Poll GitHub Actions runs and jobs.** List recent running and completed workflow runs (`gh run list --repo <owner>/<repo> --limit 10 --json databaseId,status,conclusion,headBranch,displayTitle`) until a candidate run referencing `commentid` is found, then poll (`gh run view <run_id> --repo <owner>/<repo> --json status,conclusion,jobs`) until the run finishes in `success` or `fail`.
5. **Read designated surface or troubleshoot failure.** Read the output from the contractually designated surface (such as issue comments or a workflow artifact). If the job fails without producing surface output, invoke the `process-error-troubleshooting` skill (frame failure, isolate root cause, bound fix, apply cleanly, verify end-to-end).

## Operational Gotchas

* **Strict payload shape:** Reject or avoid multi-key or non-conforming comment payloads when the issue contract requires a single-key `{"$": "<command>"}` JSON object.
* **Polling until terminal state:** Do not stop at `queued` or `in_progress`; continue polling `gh run list` and `gh run view` until the matching run completes (`success` or `fail`).
* **Failure without surface output:** When a workflow fails before writing to the designated issue/artifact surface, switch to `process-error-troubleshooting` rather than guessing from empty comments.
