#!/usr/bin/env python3
"""Check curated RustWorld Git blob identities against a fetched read-only ref.

Scope: source identity only. No build, execution, deployment or full-history claim.
"""
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

REF = "refs/remotes/origin/RustWorld"
PREFIX = "/martintommerstigen/GTRCM/blob/RustWorld/"
ROW = re.compile(r"^\\| [^|]+ \\| \\[source\\]\\(([^)]+)\\) \\| \\x60([0-9a-f]{40})\\x60 \\| [^|]* \\|$")


def check_map(document, resolve, expected_count=12):
    errors = []
    rows = [line for line in document.splitlines() if "[source](" in line]
    if len(rows) != expected_count:
        errors.append(f"expected {expected_count} source rows, got {len(rows)}")
    seen = set()
    for number, line in enumerate(rows, 1):
        match = ROW.fullmatch(line)
        if not match:
            errors.append(f"row {number}: malformed source row")
            continue
        url, expected = match.groups()
        parsed = urlsplit(url)
        if (parsed.scheme != "https" or parsed.netloc != "github.com"
                or not parsed.path.startswith(PREFIX)
                or parsed.query or parsed.fragment):
            errors.append(f"row {number}: wrong repo/ref or URL")
            continue
        path = unquote(parsed.path[len(PREFIX):])
        parts = path.split("/")
        if (not path or any(p in ("", ".", "..") for p in parts)
                or "\\\\" in path or any(ord(c) < 32 for c in path)):
            errors.append(f"row {number}: unsafe path")
            continue
        if path in seen:
            errors.append(f"row {number}: duplicate path {path}")
            continue
        seen.add(path)
        observed = resolve(path)
        if observed is None:
            errors.append(f"row {number}: missing source {path}")
        elif observed != expected:
            errors.append(f"row {number}: Git blob SHA drift for {path}: {expected} != {observed}")
    return errors


def git_blob(repo, path):
    proc = subprocess.run(
        ["git", "rev-parse", "--verify", f"{REF}:{path}"],
        cwd=repo, capture_output=True, text=True, check=False,
    )
    value = proc.stdout.strip()
    return value if proc.returncode == 0 and re.fullmatch(r"[0-9a-f]{40}", value) else None


def main():
    repo = Path(__file__).resolve().parents[2]
    document = (Path(__file__).with_name("2026-11-12_RUSTWORLD_CODE_FIRST.md")
                .read_text(encoding="utf-8"))
    errors = check_map(document, lambda p: git_blob(repo, p))
    for error in errors:
        print("FAIL:", error)
    if errors:
        return 1
    print("PASS: 12 exact archived RustWorld paths match fetched Git blob SHA-1s.")
    print("Scope: code identity, not compiled or installed software.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
