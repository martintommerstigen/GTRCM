"""Offline, read-only Hugin v2 file consumer. No Core, network or journal writes.

A loaded snapshot is pinned to its bytes; it is not a live physical witness.
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
from pathlib import Path
import stat
import sys
import re

from core_bridge import BridgeError, no_symlink_components
from observer_export_v2 import validate_export

MAX_FILE_BYTES = 2_000_000
HEX_SHA256 = re.compile(r"[0-9a-f]{64}\\Z")


def _unique_pairs(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise BridgeError("Duplicate JSON key: " + key)
        value[key] = item
    return value


def _invalid_constant(value):
    raise BridgeError("Non-finite JSON constant: " + value)


def load_pinned(path: Path, expected_sha256: str | None = None) -> tuple[dict, str]:
    """Read pinned file bytes. An independent expected digest binds those bytes.

    Without an externally obtained digest, this is an untrusted, self-consistent
    file, NOT an authenticated Core observation. A digest alone is not authorship.
    """
    if expected_sha256 is not None and (
        type(expected_sha256) is not str or
        HEX_SHA256.fullmatch(expected_sha256) is None
    ):
        raise BridgeError("Invalid independent SHA-256 pin")
    path = Path(path).expanduser()
    if not path.is_absolute() or ".." in path.parts:
        raise BridgeError("Absolute traversal-free snapshot path required")
    no_symlink_components(path)
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC
    try:
        fd = os.open(path, flags)
        try:
            before = os.fstat(fd)
            if not stat.S_ISREG(before.st_mode) or before.st_size > MAX_FILE_BYTES:
                raise BridgeError("Refusing nonregular or oversized snapshot")
            with os.fdopen(fd, "rb", closefd=False) as handle:
                raw = handle.read(MAX_FILE_BYTES + 1)
            after = os.fstat(fd)
            if (len(raw) > MAX_FILE_BYTES or before.st_size != len(raw) or
                (before.st_dev, before.st_ino, before.st_mtime_ns, before.st_ctime_ns) !=
                (after.st_dev, after.st_ino, after.st_mtime_ns, after.st_ctime_ns)):
                raise BridgeError("Snapshot changed during read")
        finally:
            os.close(fd)
    except OSError as exc:
        raise BridgeError("Cannot read pinned snapshot: " + str(exc)) from exc
    digest = hashlib.sha256(raw).hexdigest()
    if expected_sha256 is not None and not hmac.compare_digest(
        digest, expected_sha256
    ):
        raise BridgeError("Snapshot differs from independent SHA-256 pin")
    try:
        obj = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_pairs,
                         parse_constant=_invalid_constant)
    except (UnicodeError, ValueError, TypeError, OverflowError) as exc:
        raise BridgeError("Invalid snapshot JSON") from exc
    validate_export(obj)
    return obj, digest


def build_window(value: dict, raw_sha256: str, pinned: bool = False):
    """Render exactly reported fields; labels and circles are not causal edges."""
    import tkinter as tk
    from tkinter import ttk

    observation = validate_export(value)
    root = tk.Tk()
    root.title("Hugin · RustWorld Zero v2 (frakoblet fil, kun lesing)")
    root.geometry("1050x690")
    trust_note = (
        "EKSTERN SHA-256 PIN MATCHET: bare filbytes er bundet; ingen Core-/forfatterattest. "
        if pinned else
        "UBEKREFTET KILDE: filens egen hash og Core-head kan være selvkonsistent forfalsket. "
    )
    ttk.Label(
        root, text=trust_note + "O: frakoblet skrivebeskyttet projeksjon. "
                   "Ingen observerte kausale lenker. K/I og fysisk q er IKKE bevist.",
        padding=8, wraplength=1000,
    ).pack(fill="x")
    source = value["source"]
    ttk.Label(
        root,
        text="Core head: " + source["journal_head"] +
             "\nExport SHA256: " + raw_sha256 +
             "\nCore-policy: " + str(observation["policy_version"]) +
             " · journalhendelser: " + str(observation["event_count"]) +
             " · ingen automatisk oppdatering",
        padding=8, wraplength=1000,
    ).pack(fill="x")
    canvas = tk.Canvas(root, background="#121923", height=370, highlightthickness=0)
    canvas.pack(fill="both", expand=True, padx=8, pady=5)
    regions = observation["regions"]
    nodes = observation["nodes"]

    def draw(event=None):
        canvas.delete("all")
        width = max(canvas.winfo_width(), 700)
        gap = width / len(regions)
        for i, name in enumerate(regions):
            x = (i + 0.5) * gap
            canvas.create_text(x, 26, text=name, fill="#e5edff")
            canvas.create_line(x, 48, x, 350, fill="#33435c", dash=(3, 6))
        counts = {}
        for node in nodes:
            i = regions.index(node["region"])
            slot = counts.get(i, 0)
            counts[i] = slot + 1
            x = (i + 0.5) * gap
            y = 76 + 42 * (slot % 6)
            color = "#86baf8" if node["mature"] else "#c8e3a4"
            canvas.create_oval(x-9, y-9, x+9, y+9, fill=color, outline="")
            canvas.create_text(x, y+16, text=node["label"][:22], fill="#e3e8ee")
    canvas.bind("<Configure>", draw)

    table = ttk.Treeview(
        root, columns=("id", "label", "region", "energy", "trust", "senses"),
        show="headings", height=6,
    )
    for name, width in (("id", 300), ("label", 130), ("region", 120),
                        ("energy", 80), ("trust", 80), ("senses", 80)):
        table.heading(name, text=name)
        table.column(name, width=width, stretch=name == "id")
    for node in nodes:
        table.insert("", "end", values=(
            node["node_id"], node["label"], node["region"],
            node["energy"], node["trust"], node["senses"],
        ))
    table.pack(fill="x", padx=8, pady=5)
    root.hugin_node_table = table  # test-only inspection of the visible projection
    return root


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Read-only offline Hugin v2 snapshot viewer")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument(
        "--expected-sha256",
        help="Digest obtained independently of the snapshot file; binds bytes only",
    )
    args = parser.parse_args(argv)
    try:
        value, digest = load_pinned(args.input, args.expected_sha256)
    except BridgeError as exc:
        print("NEI: " + str(exc), file=sys.stderr)
        return 2
    root = build_window(value, digest, pinned=args.expected_sha256 is not None)
    root.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
