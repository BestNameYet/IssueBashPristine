import os
from pathlib import Path
import shutil
import subprocess
import sys
import traceback

SAFE_ROOT = Path("/home/runner/work/IssueBashPristine/IssueBashPristine")

CANDIDATES = [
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


def out(msg: str) -> None:
    print(f"[STDOUT] {msg}", file=sys.stdout, flush=True)


def err(msg: str) -> None:
    print(f"[STDERR] {msg}", file=sys.stderr, flush=True)


def return_to_safe_parent(reason: str) -> None:
    try:
        os.chdir(SAFE_ROOT)
        out(f"Returned to safe parent {SAFE_ROOT} ({reason})")
    except Exception as e:
        err(f"Failed returning to safe parent {SAFE_ROOT}: {e}")


def copy_file_via_memory(src_file: Path, dst_file: Path) -> bytes:
    """Read raw bytes from source file into memory and write to destination file."""
    data: bytes = src_file.read_bytes()
    dst_file.parent.mkdir(parents=True, exist_ok=True)
    dst_file.write_bytes(data)
    return data


def _run_guarded_command_step(
    cmd: list[str],
    cwd: str | None = None,
) -> tuple[subprocess.CompletedProcess[str] | None, int]:
    """Execute a single command inside a guarded try/except block and return (proc, exit_code)."""
    target_dir = cwd or os.getcwd()
    out(f"Exec ({target_dir}): {' '.join(cmd)}")
    try:
        proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    except Exception as exc:
        err(f"Exception executing ({target_dir}): {' '.join(cmd)} -> {type(exc).__name__}: {exc}")
        for tb_line in traceback.format_exc().splitlines():
            err(tb_line)
        return None, 1

    for line in proc.stdout.splitlines():
        out(line)
    for line in proc.stderr.splitlines():
        err(line)
    if proc.returncode != 0:
        err(f"Command failed (exit={proc.returncode}): {' '.join(cmd)}")
    return proc, proc.returncode


def run_worker_child() -> int:
    def run_cmd(cmd: list[str], cwd: str | None = None) -> tuple[subprocess.CompletedProcess[str] | None, int]:
        return _run_guarded_command_step(cmd, cwd=cwd)

    _, setup_rc = run_cmd(["gh", "auth", "setup-git"])
    if setup_rc != 0:
        err("gh auth setup-git returned non-zero; continuing to check remote auth.")

    src_repo = Path("/tmp/worker_safe")
    dst_repo = Path("/tmp/standalone_safe")

    for p in (src_repo, dst_repo):
        if p.exists():
            try:
                out(f"Removing stale path: {p}")
                shutil.rmtree(p, ignore_errors=True)
            except Exception as exc:
                err(f"Failed removing stale path {p}: {type(exc).__name__}: {exc}")

    _, c1_rc = run_cmd(["gh", "repo", "clone", "BestNameYet/simple-mcp-worker", str(src_repo)])
    _, c2_rc = run_cmd(["gh", "repo", "clone", "BestNameYet/simple-mcp-worker-standalone", str(dst_repo)])
    if c1_rc != 0 or c2_rc != 0:
        err("Clone failed in child worker.")
        return 2

    copied, skipped, missing = [], [], []
    for rel in CANDIDATES:
        s = src_repo / rel
        d = dst_repo / rel
        try:
            if not s.is_file():
                err(f"Missing source file: {rel}")
                missing.append(rel)
            elif d.exists():
                out(f"Exists in destination, skipping: {rel}")
                skipped.append(rel)
            else:
                buf = copy_file_via_memory(s, d)
                out(f"Buffered {len(buf)} bytes and wrote {rel} -> {d}")
                copied.append(rel)
        except Exception as exc:
            err(f"Error transferring {rel}: {type(exc).__name__}: {exc}")
            for tb_line in traceback.format_exc().splitlines():
                err(tb_line)
            return 1

    out(f"Transfer summary: copied={len(copied)}, skipped={len(skipped)}, missing={len(missing)}")
    _, add_rc = run_cmd(["git", "add", "-A"], cwd=str(dst_repo))
    if add_rc != 0:
        return add_rc

    st_proc, st_rc = run_cmd(["git", "status", "--porcelain"], cwd=str(dst_repo))
    if st_rc != 0 or st_proc is None:
        return st_rc or 1

    if st_proc.stdout.strip():
        _, name_rc = run_cmd(["git", "config", "user.name", "BestNameYet"], cwd=str(dst_repo))
        if name_rc != 0:
            return name_rc
        _, email_rc = run_cmd(
            ["git", "config", "user.email", "20367930+BestNameYet@users.noreply.github.com"],
            cwd=str(dst_repo),
        )
        if email_rc != 0:
            return email_rc
        _, cm_rc = run_cmd(
            ["git", "commit", "-m", "Transfer missing runtime, config, tunnel, and startup files from simple-mcp-worker"],
            cwd=str(dst_repo),
        )
        if cm_rc != 0:
            return cm_rc
        _, push_rc = run_cmd(["git", "push", "origin", "HEAD"], cwd=str(dst_repo))
        if push_rc != 0:
            return push_rc
    else:
        out("No changes to commit.")

    run_cmd(["git", "log", "-n", "2", "--oneline"], cwd=str(dst_repo))
    return 0


def main() -> int:
    return_to_safe_parent("parent startup")
    out("Spawning guarded child subprocess...")
    child_code = 1
    try:
        child_proc = subprocess.run(
            [sys.executable, __file__, "--child"],
            cwd=SAFE_ROOT,
            capture_output=True,
            text=True,
        )
        for line in child_proc.stdout.splitlines():
            out(line)
        for line in child_proc.stderr.splitlines():
            err(line)
        child_code = child_proc.returncode
        out(f"Child exited with code {child_code}")
    except Exception as exc:
        err(f"Parent caught exception while running child: {type(exc).__name__}: {exc}")
        for tb_line in traceback.format_exc().splitlines():
            err(tb_line)
    finally:
        return_to_safe_parent(f"after child exit={child_code}")
    return child_code


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--child":
        try:
            sys.exit(run_worker_child())
        except BaseException as exc:
            err(f"Child crashed with {type(exc).__name__}: {exc}")
            for tb_line in traceback.format_exc().splitlines():
                err(tb_line)
            sys.exit(1)
    sys.exit(main())
