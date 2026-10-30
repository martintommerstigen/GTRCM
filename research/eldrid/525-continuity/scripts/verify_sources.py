#!/usr/bin/env python3
"""Verify the canonical SHA-256 source inventory for 525-Continuity."""
import hashlib
import json
import sys
from pathlib import Path


def verify(root: Path) -> int:
    expected = json.loads((root / "source-manifest.json").read_text(encoding="utf-8"))["files"]
    failures = []
    for relative, digest in expected.items():
        item = Path(relative)
        if item.is_absolute() or ".." in item.parts:
            failures.append(f"Unsafe manifest path: {relative}")
            continue
        path = root / item
        if not path.is_file() or path.is_symlink():
            failures.append(f"Missing/nonregular source: {relative}")
        else:
            current = hashlib.sha256(path.read_bytes()).hexdigest()
            if current != digest:
                failures.append(f"Changed: {relative}: {current[:12]} != {digest[:12]}")
    actual = {
        str(p.relative_to(root))
        for stem in ("ResearchCore", "iOS", "LegacySources", "scripts", "Receiver", "Hugin", "Experiments")
        for p in (root / stem).rglob("*")
        if p.is_file() and not p.is_symlink()
        and not any(a in p.parts for a in
                    (".build", "Build", "xcuserdata", ".git", "__pycache__", ".swiftpm"))
        and p.name != ".DS_Store" and not p.name.endswith(".xcuserstate")
    } | {"README.md", "VERIFICATION.md"}
    failures.extend(f"Unlisted source: {p}" for p in sorted(actual - set(expected)))
    if failures:
        print("FAIL:", *failures, sep="\n - ")
        return 1
    print(f"PASS: {len(expected)} SHA-256 source files, no missing or unlisted sources")
    return 0


if __name__ == "__main__":
    root = Path(sys.argv[1] if len(sys.argv) > 1 else
                Path(__file__).resolve().parents[1])
    raise SystemExit(verify(root))
