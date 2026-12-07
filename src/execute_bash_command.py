#!/usr/bin/env python3
from collections import deque
import json
import os
from pathlib import Path
import subprocess
import sys
import threading
import time


STDOUT_PREFIX = "STDOUT: "
STDERR_PREFIX = "STDERR: "
ERROR_PREFIX = "ERROR: "

GITHUB_COMMENT_MAX_CHARS = 65536
PUBLISH_THRESHOLD_RATIO = 0.90
MAX_COMMENT_CHARS = int(GITHUB_COMMENT_MAX_CHARS * PUBLISH_THRESHOLD_RATIO)  # 58982
DEFAULT_SAVE_DIR = Path(".github/out")


def unixseconds() -> int:
    """Return current UTC epoch time in whole Unix seconds."""
    return int(time.time())


def resolve_gh_token() -> str:
    """Resolve and explicitly set GH_TOKEN from available environment sources."""
    token = (
        os.environ.get("GH_TOKEN", "").strip()
        or os.environ.get("LOCAL_BASH_KEY", "").strip()
        or os.environ.get("BASH_KEY", "").strip()
        or os.environ.get("GITHUB_TOKEN", "").strip()
    )
    if token:
        os.environ["GH_TOKEN"] = token
    return token


def build_subprocess_env(gh_token: str | None = None) -> dict[str, str]:
    """Build an explicit environment mapping for child bash/script processes."""
    env = dict(os.environ)
    resolved_token = gh_token if gh_token is not None else resolve_gh_token()
    if resolved_token:
        env["GH_TOKEN"] = resolved_token
    elif "GH_TOKEN" in env and not env["GH_TOKEN"].strip():
        env.pop("GH_TOKEN", None)
    return env


class QueueRenderer:
    """Collects tagged output lines into a FIFO queue for structured rendering."""

    def __init__(self) -> None:
        self._items: deque[str] = deque()
        self._lock = threading.Lock()

    def push_stream_line(self, stream_name: str, line: str) -> None:
        prefix = STDOUT_PREFIX if stream_name == "stdout" else STDERR_PREFIX
        cleaned = line.rstrip("\r\n")
        with self._lock:
            self._items.append(f"{prefix}{cleaned}")

    def push_error(self, message: str) -> None:
        cleaned = message.rstrip("\r\n")
        with self._lock:
            self._items.append(f"{ERROR_PREFIX}{cleaned}")

    def render(self) -> list[str]:
        with self._lock:
            return list(self._items)


def write_full_payload_to_save_file(payload: dict, save_path: Path | None = None) -> Path:
    """Persist the complete untruncated payload JSON to disk."""
    if save_path is None:
        env_path = os.environ.get("SAVE_FILE_PATH", "").strip()
        if env_path:
            save_path = Path(env_path)
        else:
            DEFAULT_SAVE_DIR.mkdir(parents=True, exist_ok=True)
            source_id = payload.get("sourceCommentID", "unknown")
            ts = payload.get("datetime", unixseconds())
            save_path = DEFAULT_SAVE_DIR / f"comment_{source_id}_{ts}.json"

    save_path.parent.mkdir(parents=True, exist_ok=True)
    save_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return save_path


def fit_payload_to_budget(
    payload: dict,
    max_chars: int = MAX_COMMENT_CHARS,
) -> tuple[dict, Path | None]:
    """If serialized JSON exceeds max_chars, save full payload and drop final lines."""
    full_serialized = json.dumps(payload, ensure_ascii=False)
    if len(full_serialized) <= max_chars:
        return dict(payload), None

    saved_path = write_full_payload_to_save_file(payload)

    fitted = dict(payload)
    lines = list(payload.get("result", []))
    fitted["result"] = lines

    while lines and len(json.dumps(fitted, ensure_ascii=False)) > max_chars:
        lines.pop()
        fitted["result"] = lines

    return fitted, saved_path


def _drain_pipe(pipe, stream_name: str, renderer: QueueRenderer) -> None:
    try:
        for line in pipe:
            renderer.push_stream_line(stream_name, line)
    finally:
        pipe.close()


def execute_on_bash(
    command: str,
    renderer: QueueRenderer,
    timeout_sec: int = 300,
    child_env: dict[str, str] | None = None,
) -> int:
    """Run command via bash with separate stdout and stderr streams and explicit env."""
    env = child_env if child_env is not None else build_subprocess_env()
    proc = subprocess.Popen(
        ["bash", "-c", command],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1,
    )

    assert proc.stdout is not None
    assert proc.stderr is not None

    out_thread = threading.Thread(
        target=_drain_pipe,
        args=(proc.stdout, "stdout", renderer),
        daemon=True,
    )
    err_thread = threading.Thread(
        target=_drain_pipe,
        args=(proc.stderr, "stderr", renderer),
        daemon=True,
    )

    out_thread.start()
    err_thread.start()

    try:
        exit_code = proc.wait(timeout=timeout_sec)
        out_thread.join()
        err_thread.join()
        return exit_code
    except Exception:
        proc.kill()
        proc.wait()
        out_thread.join(timeout=2)
        err_thread.join(timeout=2)
        raise


def run_with_try_catch(command: str, source_comment_id: int) -> dict:
    """Execute command in try/except, demarcating stdout/stderr and saving on overflow."""
    renderer = QueueRenderer()
    success = False
    gh_token = resolve_gh_token()
    child_env = build_subprocess_env(gh_token=gh_token)

    try:
        exit_code = execute_on_bash(command, renderer, child_env=child_env)
        if exit_code == 0:
            success = True
        else:
            renderer.push_error(f"Command failed with exit code {exit_code}")
    except subprocess.TimeoutExpired as exc:
        renderer.push_error(f"Command timed out: {exc}")
    except OSError as exc:
        renderer.push_error(f"OS/process error running bash command: {exc}")
    except Exception as exc:
        renderer.push_error(f"Unexpected execution error: {type(exc).__name__}: {exc}")

    rendered = renderer.render()
    result_lines = (
        rendered
        if success
        else [
            line if line.startswith((STDOUT_PREFIX, STDERR_PREFIX, ERROR_PREFIX)) else f"{ERROR_PREFIX}{line}"
            for line in rendered
        ]
    )

    payload = {
        "sourceCommentID": source_comment_id,
        "executed": {"$": command},
        "datetime": unixseconds(),
        "result": result_lines,
    }

    fitted_payload, saved_path = fit_payload_to_budget(payload, max_chars=MAX_COMMENT_CHARS)
    if saved_path is not None:
        rel_path = saved_path.as_posix()
        fitted_payload["savedFile"] = rel_path
        github_output = os.environ.get("GITHUB_OUTPUT")
        if github_output:
            with open(github_output, "a", encoding="utf-8") as fh:
                fh.write(f"saved_file={rel_path}\n")

    return fitted_payload


def main() -> int:
    source_comment_id = int(os.environ["SOURCE_COMMENT_ID"])
    command = os.environ["EXECUTED_COMMAND"]
    resolve_gh_token()

    payload = run_with_try_catch(command, source_comment_id)
    print(json.dumps(payload, ensure_ascii=False))

    has_error = any(line.startswith(ERROR_PREFIX) for line in payload["result"])
    return 1 if has_error else 0


if __name__ == "__main__":
    sys.exit(main())
