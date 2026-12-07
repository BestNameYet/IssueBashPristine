import os
from pathlib import Path
import shutil
import subprocess
import sys
import traceback

SAFE_ROOT = Path("/home/runner/work/IssueBashPristine/IssueBashPristine")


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


def run_worker_child() -> int:
    def run_cmd(cmd: list[str], cwd: str | None = None) -> subprocess.CompletedProcess[str]:
        target_dir = cwd or os.getcwd()
        out(f"Exec ({target_dir}): {' '.join(cmd)}")
        proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
        for line in proc.stdout.splitlines():
            out(line)
        for line in proc.stderr.splitlines():
            err(line)
        if proc.returncode != 0:
            err(f"Command failed (exit={proc.returncode}): {' '.join(cmd)}")
        return proc

    # Configure git to use gh credentials non-interactively before pushing
    gh_setup = run_cmd(["gh", "auth", "setup-git"])
    if gh_setup.returncode != 0:
        err("gh auth setup-git returned non-zero; continuing to check remote push auth.")

    src_repo = "/tmp/worker_safe"
    dst_repo = "/tmp/standalone_safe"

    for p in (src_repo, dst_repo):
        if os.path.exists(p):
            out(f"Removing stale path: {p}")
            shutil.rmtree(p, ignore_errors=True)

    c1 = run_cmd(["gh", "repo", "clone", "BestNameYet/simple-mcp-worker", src_repo])
    c2 = run_cmd(["gh", "repo", "clone", "BestNameYet/simple-mcp-worker-standalone", dst_repo])
    if c1.returncode != 0 or c2.returncode != 0:
        err("Clone failed in child worker.")
        return 2

    candidates = [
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

    copied, skipped, missing = [], [], []
    for rel in candidates:
        s = os.path.join(src_repo, rel)
        d = os.path.join(dst_repo, rel)
        if not os.path.isfile(s):
            err(f"Missing source file: {rel}")
            missing.append(rel)
        elif os.path.exists(d):
            out(f"Exists in destination, skipping: {rel}")
            skipped.append(rel)
        else:
            os.makedirs(os.path.dirname(d), exist_ok=True)
            shutil.copy2(s, d)
            out(f"Copied {rel} -> {d}")
            copied.append(rel)

    out(f"Transfer summary: copied={len(copied)}, skipped={len(skipped)}, missing={len(missing)}")
    run_cmd(["git", "add", "-A"], cwd=dst_repo)
    st = run_cmd(["git", "status", "--porcelain"], cwd=dst_repo)
    if st.stdout.strip():
        run_cmd(["git", "config", "user.name", "BestNameYet"], cwd=dst_repo)
        run_cmd(["git", "config", "user.email", "20367930+BestNameYet@users.noreply.github.com"], cwd=dst_repo)
        cm = run_cmd(
            ["git", "commit", "-m", "Transfer missing runtime, config, tunnel, and startup files from simple-mcp-worker"],
            cwd=dst_repo,
        )
        if cm.returncode == 0:
            push_proc = run_cmd(["git", "push", "origin", "HEAD"], cwd=dst_repo)
            if push_proc.returncode != 0:
                return push_proc.returncode
        else:
            return cm.returncode
    else:
        out("No changes to commit.")

    run_cmd(["git", "log", "-n", "2", "--oneline"], cwd=dst_repo)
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
