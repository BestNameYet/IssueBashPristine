#!/usr/bin/env python3
import json
import os
import sys


def validate_comment_payload(raw_body: str) -> str:
    """Validate that raw_body is a JSON object with a single string key '$'."""
    if not isinstance(raw_body, str) or not raw_body.strip():
        raise ValueError("Comment body is empty.")

    try:
        data = json.loads(raw_body)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON payload: {exc}") from exc

    if not isinstance(data, dict):
        raise ValueError(f"Payload must be a JSON object, got {type(data).__name__}.")

    keys = list(data.keys())
    if keys != ["$"]:
        raise ValueError(f"Payload must contain only key '$', got keys: {keys}.")

    command = data["$"]
    if not isinstance(command, str):
        raise ValueError(f"Value for '$' must be a string, got {type(command).__name__}.")

    if not command.strip():
        raise ValueError("Command string in '$' cannot be empty or whitespace-only.")

    return command


def emit_command_output(command: str, github_output_path: str | None) -> None:
    """Write validated command to $GITHUB_OUTPUT using a multiline-safe delimiter."""
    if not github_output_path:
        return

    delimiter = "EOF_VALIDATED_COMMAND"
    while delimiter in command:
        delimiter += "_X"

    with open(github_output_path, "a", encoding="utf-8") as fh:
        fh.write(f"command<<{delimiter}\n{command}\n{delimiter}\n")


def main() -> int:
    raw_body = os.environ.get("COMMENT_BODY", "")
    github_output_path = os.environ.get("GITHUB_OUTPUT")

    try:
        command = validate_comment_payload(raw_body)
        emit_command_output(command, github_output_path)
    except ValueError as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1

    print("Payload valid: single string key '$' verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
