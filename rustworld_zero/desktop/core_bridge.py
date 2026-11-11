"""Constrained local bridge to RustWorld Zero's existing Core CLI.

Only the Core binary can change the journal. This adapter does not import
RustWorld internals or claim that its JSON projection is physical causality.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import subprocess

PROTOCOL = "rustworld-zero-observer-v1"
MAX_OUTPUT = 2_000_000
LABEL = re.compile(r"[a-z][a-z0-9_]{0,63}\Z")
HEAD = re.compile(r"[0-9a-f]{64}\\Z")


class BridgeError(RuntimeError):
    pass


def no_symlink_components(path: Path) -> None:
    """Reject known symlinks at every existing component, not only the leaf."""
    if not path.is_absolute() or ".." in path.parts:
        raise BridgeError("Absolute, traversal-free path required")
    cursor = Path(path.anchor)
    for part in path.parts[1:]:
        cursor = cursor / part
        if cursor.is_symlink():
            raise BridgeError("Symlink component refused: " + str(cursor))


class CoreBridge:
    def __init__(self, core: Path, world: Path):
        self.core = Path(core).expanduser()
        self.world = Path(world).expanduser()
        home = Path.home()
        if not self.core.is_absolute() or not self.world.is_absolute():
            raise BridgeError("Core and world paths must be absolute")
        if ".." in self.core.parts or ".." in self.world.parts:
            raise BridgeError("Traversal refused")
        try:
            self.world.relative_to(home)
        except ValueError as exc:
            raise BridgeError("World must be inside the current user's home") from exc
        no_symlink_components(self.core)
        no_symlink_components(self.world)

    def _invoke(self, action: str, *args: str) -> str:
        if action not in {"init-v3", "json", "show", "verify", "step", "probe", "step-if-head", "probe-if-head"}:
            raise BridgeError("Unsupported Core action")
        no_symlink_components(self.core)
        no_symlink_components(self.world)
        if not self.core.is_file() or not os.access(self.core, os.X_OK):
            raise BridgeError("RustWorld Zero binary missing or not executable")
        try:
            result = subprocess.run(
                [str(self.core), action, str(self.world), *args],
                shell=False, text=True, capture_output=True, timeout=20,
                check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise BridgeError("Core process failed: " + str(exc)) from exc
        if len(result.stdout) + len(result.stderr) > MAX_OUTPUT:
            raise BridgeError("Core output exceeded limit")
        if result.returncode:
            raise BridgeError((result.stderr or result.stdout or "Core refused")[:3000])
        return result.stdout

    def initialize(self) -> str:
        if self.world.exists() or self.world.is_symlink():
            raise BridgeError("Existing world refused: never reset a journal")
        no_symlink_components(self.world.parent)
        self.world.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        no_symlink_components(self.world.parent)
        return self._invoke("init-v3")

    def snapshot(self) -> dict:
        raw = self._invoke("json")
        try:
            obj = json.loads(raw)
        except (ValueError, TypeError) as exc:
            raise BridgeError("Invalid Core JSON projection") from exc
        if not isinstance(obj, dict) or obj.get("protocol") != PROTOCOL:
            raise BridgeError("Unexpected Core observer protocol")
        if not isinstance(obj.get("nodes"), list) or not isinstance(obj.get("regions"), list):
            raise BridgeError("Malformed Core observer projection")
        # A matching protocol tag alone is insufficient: the GUI iterates
        # node dictionaries and region-resource lists after a Core mutation.
        # Reject incompatible projections as loss of O, not as a successful
        # readback that can authorize another automatic Core step.
        if (
            any(not isinstance(region, str) or not region for region in obj["regions"])
            or any(
                not isinstance(node, dict)
                or not isinstance(node.get("label"), str)
                or not isinstance(node.get("region"), str)
                for node in obj["nodes"]
            )
            or not isinstance(obj.get("region_resources"), list)
        ):
            raise BridgeError("Malformed Core observer projection fields")
        # An apparently successful readback must contain the counters used
        # to authorize the next automatic mutation. A protocol tag alone is
        # not proof that the projection is complete or internally coherent.
        if (
            type(obj.get("policy_version")) is not int
            or obj["policy_version"] not in (1, 2, 3)
            or any(
                type(obj.get(key)) is not int or obj[key] < 0
                for key in ("event_count", "local_cycles", "probes")
            )
            or not obj["regions"]
            or len(obj["region_resources"]) != len(obj["regions"])
            or any(type(value) is not int or value < 0 for value in obj["region_resources"])
            or any(node["region"] not in obj["regions"] for node in obj["nodes"])
        ):
            raise BridgeError("Malformed Core observer counters or region mapping")
        return obj

    def step(self, count: int = 1) -> str:
        if type(count) is not int or not 1 <= count <= 250:
            raise BridgeError("Step count must be 1..250")
        return self._invoke("step", str(count))

    def probe(self, target: str, strength: str = "gentle") -> str:
        if not LABEL.fullmatch(target) or strength not in {"gentle", "strong"}:
            raise BridgeError("Invalid probe request")
        return self._invoke("probe", target, strength)

    def step_if_head(self, expected_head: str) -> str:
        """One T only if the verified predecessor is still current under Core lock."""
        if not isinstance(expected_head, str) or not HEAD.fullmatch(expected_head):
            raise BridgeError("Invalid expected journal head")
        return self._invoke("step-if-head", expected_head)

    def probe_if_head(self, target: str, strength: str, expected_head: str) -> str:
        if not LABEL.fullmatch(target) or strength not in {"gentle", "strong"}:
            raise BridgeError("Invalid probe request")
        if not isinstance(expected_head, str) or not HEAD.fullmatch(expected_head):
            raise BridgeError("Invalid expected journal head")
        return self._invoke("probe-if-head", target, strength, expected_head)

    def verify(self) -> str:
        return self._invoke("verify")

    def require_replay_count(self, snapshot: dict) -> str:
        """Cross-check O against a separate, fully replayed Core journal read.

        This is same-Core software consistency, NOT independent source
        attestation. Concurrent writers may cause a safe false rejection.
        """
        receipt = self.verify().strip()
        match = re.fullmatch(
            r"PASS event_replay=([0-9]+) head=([0-9a-f]{64}) learners=([0-9]+)",
            receipt,
        )
        if match is None:
            raise BridgeError("Unparseable Core replay receipt; observation unverified")
        if int(match.group(1)) != snapshot.get("event_count"):
            raise BridgeError("Observer count disagrees with replayed Core journal")
        # A matching count does not authenticate the reported state. Make a
        # separate Core JSON read and require the *entire* projection to match.
        # The read is not atomic with replay; concurrent writers fail closed.
        try:
            second = json.loads(self._invoke("json"))
        except (ValueError, TypeError) as exc:
            raise BridgeError("Second Core observation unreadable") from exc
        if second != snapshot:
            raise BridgeError("Observer projection disagrees with second Core read")
        return match.group(2)

    def show(self) -> str:
        return self._invoke("show")
