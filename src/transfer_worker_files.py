#!/usr/bin/env python3
"""Guarded file transfer script from simple-mcp-worker to simple-mcp-worker-standalone."""

from pathlib import Path
import shutil
import subprocess
import sys
import traceback

SAFE_ROOT = Path(__file__).resolve().parent.parent

CANDIDATE_FILES = [
    "src/utils.ts",
    "src/server.py",
    "src/workers-oauth-utils.ts",
    "src/github-handler.ts",
    "wrangler.jsonc",
    "cutover_vpc_bridge.sh",
    "runner.sh",
    "run.sh.txt",
    "start_server_8765.bat",
    "start_stack.sh",
    "package-lock.json",
]


def log_out(message: str) -> None:
    print(f"[STDOUT] {message}", file=sys.stdout, flush=True)


def log_err(message: str) -> None:
    print(f"[STDERR] {message}", file=sys.stderr, flush=True)


def return_to_safe_parent(reason: str) -> None:
    try:
        import os

        os.chdir(SAFE_ROOT)
        log_out(f"Returned to safe parent {SAFE_ROOT} ({reason})")
    except Exception as exc:
        log_err(f"Failed returning to safe parent {SAFE_ROOT}: {exc}")


def run_cmd(cmd: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    target = cwd if cwd is not None else SAFE_ROOT
    log_out(f"Exec ({target}): {' '.join(cmd)}")
    proc = subprocess.run(cmd, cwd=target, capture_output=True, text=True)
    for line in proc.stdout.splitlines():
        log_out(line)
    for line in proc.stderr.splitlines():
        log_err(line)
    if proc.returncode != 0:
        log_err(f"Command failed (exit={proc.returncode}): {' '.join(cmd)}")
    return proc


def run_worker_child() -> int:
    src_repo = Path("/tmp/worker_safe")
    dst_repo = Path("/tmp/standalone_safe")

    for path in (src_repo, dst_repo):
        if path.exists():
            log_out(f"Removing existing path: {path}")
            shutil.rmtree(path, ignore_errors=True)

    clone_src = run_cmd(["gh", "repo", "clone", "BestNameYet/simple-mcp-worker", str(src_repo)])
    clone_dst = run_cmd(
        ["gh", "repo", "clone", "BestNameYet/simple-mcp-worker-standalone", str(dst_repo)]
    )
    if clone_src.returncode != 0 or clone_dst.returncode != 0:
        log_err("Repository clone failed in child process.")
        return 2

    copied: list[str] = []
    skipped: list[str] = []
    missing: list[str] = []

    for rel in CANDIDATE_FILES:
        src_file = src_repo / rel
        dst_file = dst_repo / rel
        if not src_file.is_file():
            log_err(f"Missing in source repo: {rel}")
            missing.append(rel)
        elif dst_file.exists():
            log_out(f"Exists in destination, skipping: {rel}")
            skipped.append(rel)
        else:
            dst_file.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_file, dst_file)
            log_out(f"Copied {rel} -> {dst_file}")
            copied.append(rel)

    log_out(
        f"Transfer summary: copied={len(copied)}, skipped={len(skipped)}, missing={len(missing)}"
    )

    run_cmd(["git", "add", "-A"], cwd=dst_repo)
    status = run_cmd(["git", "status", "--porcelain"], cwd=dst_repo)
    if status.stdout.strip():
        run_cmd(["git", "config", "user.name", "BestNameYet"], cwd=dst_repo)
        run_cmd(
            ["git", "config", "user.email", "20367930+BestNameYet@users.noreply.github.com"],
            cwd=dst_repo,
        )
        commit_proc = run_cmd(
            [
                "git",
                "commit",
                "-m",
                "Transfer missing runtime, config, tunnel, and startup files from simple-mcp-worker",
            ],
            cwd=dst_repo,
        )
        if commit_proc.returncode == 0:
            run_cmd(["git", "push", "origin", "HEAD"], cwd=dst_repo)
    else:
        log_out("No changes staged in destination repository.")

    run_cmd(["git", "log", "-n", "2", "--oneline"], cwd=dst_repo)
    return 0


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "--child":
        try:
            return run_worker_child()
        except BaseException as exc:
            log_err(f"Child crashed with {type(exc).__name__}: {exc}")
            for line in traceback.format_exc().splitlines():
                log_err(line)
            return 1

    return_to_safe_parent("parent startup")
    log_out("Spawning guarded child subprocess...")
    child_code = 1
    try:
        proc = subprocess.run(
            [sys.executable, str(Path(__file__).resolve()), "--child"],
            cwd=SAFE_ROOT,
            capture_output=True,
            text=True,
        )
        for line in proc.stdout.splitlines():
            log_out(line)
        for line in proc.stderr.splitlines():
            log_err(line)
        child_code = proc.returncode
        log_out(f"Child exited with code {child_code}")
        return child_code
    except Exception as exc:
        log_err(f"Parent caught exception running child: {type(exc).__name__}: {exc}")
        for line in traceback.format_exc().splitlines():
            log_err(line)
        return child_code
    finally:
        return_to_safe_parent(f"after child exit={child_code}")


if __name__ == "__main__":
    sys.exit(main())
