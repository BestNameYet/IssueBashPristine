#!/usr/bin/env python3
"""Safe subprocess runner for executing Python scripts with path and stream guards."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import subprocess
import sys
import time
import traceback

DEFAULT_SAFE_ROOT = Path(__file__).resolve().parent.parent


def log_out(message: str) -> None:
    print(f"[STDOUT] {message}", file=sys.stdout, flush=True)


def log_err(message: str) -> None:
    print(f"[STDERR] {message}", file=sys.stderr, flush=True)


def ensure_safe_cwd(safe_root: Path, reason: str) -> None:
    try:
        os.chdir(safe_root)
        log_out(f"cwd={os.getcwd()} ({reason})")
    except Exception as exc:
        log_err(f"failed chdir to {safe_root} ({reason}): {exc}")


def build_child_env(extra_env: dict[str, str] | None = None) -> dict[str, str]:
    env = os.environ.copy()
    env["PYTHONUNBUFFERED"] = "1"
    env.pop("PYTHONPATH", None)
    if extra_env:
        env.update(extra_env)
    return env


def resolve_target_script(script_arg: str, safe_root: Path) -> Path:
    raw_path = Path(script_arg)
    candidate = raw_path if raw_path.is_absolute() else (safe_root / raw_path)
    resolved = candidate.resolve()
    if resolved.suffix != ".py":
        raise ValueError(f"Target must be a .py file: {resolved}")
    if not resolved.is_file():
        raise FileNotFoundError(f"Target Python file not found: {resolved}")
    return resolved


def run_guarded_script(
    script_path: Path,
    script_args: list[str],
    safe_root: Path,
    work_dir: Path | None,
    timeout: float | None,
    extra_env: dict[str, str] | None = None,
) -> int:
    effective_cwd = (work_dir or safe_root).resolve()
    if not effective_cwd.exists():
        effective_cwd.mkdir(parents=True, exist_ok=True)
        log_out(f"created work_dir={effective_cwd}")

    ensure_safe_cwd(safe_root, "before child launch")
    cmd = [sys.executable, "-I", str(script_path), *script_args]
    log_out(f"launch cmd={' '.join(cmd)} cwd={effective_cwd} timeout={timeout}")

    started = time.monotonic()
    exit_code = 1
    try:
        proc = subprocess.run(
            cmd,
            cwd=effective_cwd,
            env=build_child_env(extra_env),
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        for line in proc.stdout.splitlines():
            log_out(line)
        for line in proc.stderr.splitlines():
            log_err(line)
        exit_code = proc.returncode
        log_out(f"child exit_code={exit_code} elapsed={time.monotonic() - started:.2f}s")
    except subprocess.TimeoutExpired as exc:
        log_err(f"child timed out after {timeout}s: {exc}")
        if exc.stdout:
            out_text = exc.stdout.decode("utf-8", errors="replace") if isinstance(exc.stdout, bytes) else exc.stdout
            for line in out_text.splitlines():
                log_out(line)
        if exc.stderr:
            err_text = exc.stderr.decode("utf-8", errors="replace") if isinstance(exc.stderr, bytes) else exc.stderr
            for line in err_text.splitlines():
                log_err(line)
        exit_code = 124
    except Exception as exc:
        log_err(f"runner caught {type(exc).__name__}: {exc}")
        for line in traceback.format_exc().splitlines():
            log_err(line)
        exit_code = 1
    finally:
        ensure_safe_cwd(safe_root, f"after child exit_code={exit_code}")

    return exit_code


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Safely execute a Python script in an isolated subprocess."
    )
    parser.add_argument(
        "script",
        help="Path to the target Python script (.py), relative to safe-root or absolute.",
    )
    parser.add_argument(
        "--safe-root",
        default=str(DEFAULT_SAFE_ROOT),
        help="Safe parent directory to restore in runner process (default: repo root).",
    )
    parser.add_argument(
        "--cwd",
        default=None,
        help="Working directory for the child script (default: safe-root).",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=300.0,
        help="Subprocess timeout in seconds (default: 300).",
    )
    parser.add_argument(
        "--env",
        action="append",
        default=[],
        metavar="KEY=VAL",
        help="Optional environment override for child process (repeatable).",
    )
    parser.add_argument(
        "script_args",
        nargs=argparse.REMAINDER,
        help="Arguments passed through to target Python script (prefix with --).",
    )
    return parser.parse_args(argv)


def parse_env_overrides(entries: list[str]) -> dict[str, str]:
    parsed: dict[str, str] = {}
    for entry in entries:
        if "=" not in entry:
            raise ValueError(f"Invalid --env entry (expected KEY=VALUE): {entry}")
        key, val = entry.split("=", 1)
        if not key:
            raise ValueError(f"Empty environment key in --env entry: {entry}")
        parsed[key] = val
    return parsed


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    safe_root = Path(args.safe_root).resolve()
    ensure_safe_cwd(safe_root, "runner startup")

    forwarded_args = list(args.script_args)
    if forwarded_args and forwarded_args[0] == "--":
        forwarded_args = forwarded_args[1:]

    try:
        target_script = resolve_target_script(args.script, safe_root)
        env_overrides = parse_env_overrides(args.env)
    except Exception as exc:
        log_err(f"validation error: {exc}")
        ensure_safe_cwd(safe_root, "validation failure")
        return 2

    work_dir = Path(args.cwd) if args.cwd else None
    return run_guarded_script(
        script_path=target_script,
        script_args=forwarded_args,
        safe_root=safe_root,
        work_dir=work_dir,
        timeout=args.timeout,
        extra_env=env_overrides,
    )


if __name__ == "__main__":
    sys.exit(main())
