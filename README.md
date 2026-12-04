# IssueBashPristine

Remote `bash` command execution over GitHub Issue #1 (`Bash Interface`) for `BestNameYet/IssueBashPristine`.

## Architecture & Flow

1. **Trigger & Gate:** An `issue_comment` (`created`) event on Issue #1 (excluding pull requests) is checked for `author_association == 'OWNER'` and `user.login == github.repository_owner`. Bot comments are ignored automatically.
2. **Validation:** Comment bodies are validated as a JSON object with a single string key `"$"` (`{"$": "<bash command>"}`).
3. **Acknowledgment:** The workflow adds an `eyes` reaction to the triggering comment using `secrets.GITHUB_TOKEN`.
4. **Execution:** `src/execute_bash_command.py` runs `bash -c <command>` with `secrets.BASH_KEY` scoped to execution, drains `stdout` and `stderr` concurrently via `QueueRenderer`, and prefixes entries with `STDOUT: `, `STDERR: `, or `ERROR: `.
5. **Budget & Overflow:** Serialized JSON output is checked against `MAX_COMMENT_CHARS = 58982` (`90%` of GitHub's `65,536`-character comment limit). When exceeded, the full untruncated payload is written to disk (`.github/out/comment_<sourceCommentID>_<datetime>.json` or `SAVE_FILE_PATH`), trailing entries in `result` are popped until the comment fits within `58,982` characters, `savedFile` is attached to the payload, and `saved_file` is emitted to `$GITHUB_OUTPUT`.
6. **Reply & Artifact:** The workflow posts the resulting JSON payload back to Issue #1 using `secrets.GITHUB_TOKEN` and uploads the saved file as a job artifact (`issue-1-command-output-<comment_id>`) when `steps.run_bash.outputs.saved_file != ''`.

## Repository Layout

* `src/execute_bash_command.py` — Runs `bash -c` commands with stream tagging, `try/except` error capture, `58,982`-character comment budget enforcement, and save-file export.
* `README.md` — Repository overview and Issue #1 interface documentation.
* `..github/workflows/this_is_the_main_listener_workflow_it_executes_comments_that_match_valid_BASH_command_lines.yml` — Current workflow file in the repo (move to `.github/workflows/issue-1-listener.yml` for GitHub Actions discovery).

## Command Format

Post a comment on Issue #1 containing a single-key JSON object:

```json
{
  "$": "uname -a && ls -la"
}
```

## Response Schema

Comments posted back to Issue #1 contain JSON structured as:

```json
{
  "sourceCommentID": 123456789,
  "executed": {
    "$": "uname -a && ls -la"
  },
  "datetime": 1733330000,
  "result": [
    "STDOUT: ..."
  ]
}
```

When the serialized comment exceeds `58,982` characters (`90%` of `65,536`), trailing items are dropped from `result` and `"savedFile"` is included pointing to the saved full JSON payload uploaded as a workflow artifact.
