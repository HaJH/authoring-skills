"""Compare direct Git submodule checkouts with the parent index offline."""

import argparse
import os
from pathlib import Path
import subprocess
import sys


def git(root, *args):
    return subprocess.check_output(
        ["git", "--no-optional-locks", "-C", str(root), *args],
        stderr=subprocess.PIPE,
    )


def inspect_checkout(path, expected):
    if not (path / ".git").exists():
        return ["미초기화"]
    try:
        top = Path(os.fsdecode(git(path, "rev-parse", "--show-toplevel").rstrip(b"\n")))
        if not top.samefile(path):
            return ["잘못된 작업 트리"]
        issues = []
        if git(path, "rev-parse", "HEAD").strip() != expected:
            issues.append("커밋 불일치")
        if git(path, "status", "--porcelain", "--untracked-files=normal",
               "--ignore-submodules=none"):
            issues.append("작업 변경")
        return issues
    except (OSError, subprocess.CalledProcessError):
        return ["조회 실패"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", nargs="?", type=Path, default=Path.cwd())
    parser.add_argument("--path", default=".", help="Path relative to the repository root")
    args = parser.parse_args()
    try:
        root = Path(os.fsdecode(git(args.repository, "rev-parse", "--show-toplevel").rstrip(b"\n")))
        records = git(root, "--literal-pathspecs", "ls-files", "--stage", "-z", "--", args.path)
    except (OSError, subprocess.CalledProcessError):
        parser.error("저장소와 검사 경로를 확인하세요.")
    found = False
    failed = False
    for record in records.split(b"\0"):
        if not record.startswith(b"160000 "):
            continue
        found = True
        meta, raw = record.split(b"\t", 1)
        _, expected, stage = meta.split()
        name = os.fsdecode(raw)
        issues = inspect_checkout(root / name, expected) if stage == b"0" else ["병합 충돌"]
        print(f"{name}  {', '.join(issues) if issues else 'OK'}")
        failed = failed or bool(issues)
    if not found:
        print("검사할 서브모듈이 없습니다.", file=sys.stderr)
        return 1
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
