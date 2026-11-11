"""RustWorld Zero desktop observatory: projections, not an ontological model.

Launch: python3 rustworld_zero/desktop/app.py --core /absolute/path/to/rustworld_zero
The only mutable operations are explicit Core CLI calls (init, step, probe).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import tkinter as tk
from tkinter import messagebox, ttk

sys.path.insert(0, str(Path(__file__).parent))
from core_bridge import BridgeError, CoreBridge


def default_core() -> Path:
    return Path(__file__).resolve().parents[1] / "target/release/rustworld_zero"


def default_world() -> Path:
    return Path.home() / ".local/share/rustworld-zero/worlds/default"


class Observatory(tk.Tk):
    def __init__(self, bridge: CoreBridge):
        super().__init__()
        self.bridge = bridge
        self.title("RustWorld Zero — Hugin observatorium")
        self.geometry("1100x730")
        self.minsize(760, 520)
        self.auto = False
        self.timer = None
        self.last_snapshot = None
        self.munin_baseline = None
        self.status = tk.StringVar(value="Ingen Core-data lest ennå")
        self._build()
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.refresh()

    def _build(self):
        toolbar = ttk.Frame(self, padding=8)
        toolbar.pack(fill="x")
        for label, command in [
            ("Opprett G3-verden", self.initialize),
            ("Les / O", self.refresh),
            ("Ett Core-steg", self.step),
            ("Start", self.start),
            ("Stopp", self.stop),
            ("Verifiser journal", self.verify),
            ("Mål / K", self.probe),
            ("Munin: behold bilde", self.capture),
        ]:
            ttk.Button(toolbar, text=label, command=command).pack(side="left", padx=3)
        ttk.Label(self, textvariable=self.status, padding=(10, 3)).pack(fill="x")
        tabs = ttk.Notebook(self)
        tabs.pack(fill="both", expand=True, padx=8, pady=6)
        self.hugin = tk.Canvas(tabs, background="#121923", highlightthickness=0)
        tabs.add(self.hugin, text="Hugin · projeksjon")
        self.regions_text = tk.Text(tabs, wrap="word", font=("DejaVu Sans Mono", 11))
        tabs.add(self.regions_text, text="Yggdrasil · regioner")
        nodes_frame = ttk.Frame(tabs)
        self.nodes = ttk.Treeview(
            nodes_frame,
            columns=("label", "region", "energy", "coherence", "trust", "senses"),
            show="headings",
        )
        for key in self.nodes["columns"]:
            self.nodes.heading(key, text=key)
            self.nodes.column(key, width=130 if key in ("label", "region") else 85)
        self.nodes.pack(fill="both", expand=True)
        tabs.add(nodes_frame, text="Sefirot · nodeverdier")
        self.munin_text = tk.Text(tabs, wrap="word", font=("DejaVu Sans Mono", 11))
        tabs.add(self.munin_text, text="Munin · historisk sammenligning")
        self.diagnostics = tk.Text(tabs, wrap="word", font=("DejaVu Sans Mono", 10))
        tabs.add(self.diagnostics, text="Instrumenter / rå JSON")
        ttk.Label(
            self,
            text="O = ny tilgang. K = eksplisitt probe. I = mulig vedvarende responsforskjell, IKKE bevist individuasjon. "
                 "Core endres bare gjennom Core-kommandoer.",
            padding=8, wraplength=1050,
        ).pack(fill="x")

    def _error(self, exc):
        self.status.set("NEI: " + str(exc)[:250])

    def initialize(self):
        # A modal confirmation can run nested Tk timers. Suspend existing
        # automatic Core steps before asking to initialize another world.
        was_auto = self.auto
        self.stop()
        if not messagebox.askyesno(
            "Ny verden", "Opprette en NY G3-journal? Eksisterende journaler blir aldri nullstilt."
        ):
            if was_auto:
                self.status.set("Ny verden avbrutt; automatisk kjøring forblir stoppet")
            return
        try:
            self.bridge.initialize()
            self.refresh()
        except BridgeError as exc:
            # A failed initialization is not proof that no journal was created.
            self.last_snapshot = None
            self._error(exc)

    def refresh(self):
        try:
            snapshot = self.bridge.snapshot()
        except BridgeError as exc:
            # A stale projection must not authorize further automatic Core steps.
            self.last_snapshot = None
            # Every loss of O/readback invalidates automatic permission to K.
            # This also covers a manual Les/O during a pending auto timer.
            self.stop()
            self._error(exc)
            return False
        self.last_snapshot = snapshot
        self.status.set(
            f"Core-verden: {self.bridge.world}  ·  policy={snapshot.get('policy_version')}  "
            f"hendelser={snapshot.get('event_count')}  sykluser={snapshot.get('local_cycles')}  "
            f"noder={len(snapshot['nodes'])}"
        )
        self._render(snapshot)
        return True

    def _render(self, snapshot):
        self.hugin.delete("all")
        regions = [str(x).strip() for x in snapshot["regions"]]
        width = max(self.hugin.winfo_width(), 920)
        gap = width / max(len(regions), 1)
        for i, region in enumerate(regions):
            x = int((i + 0.5) * gap)
            self.hugin.create_text(x, 36, text=region, fill="#d7e5ff", font=("Sans", 12, "bold"))
            self.hugin.create_line(x, 65, x, 620, fill="#28364a", dash=(3, 6))
        per_region = {}
        for node in snapshot["nodes"]:
            region = str(node.get("region", "")).strip()
            idx = regions.index(region) if region in regions else 0
            slot = per_region.get(idx, 0)
            per_region[idx] = slot + 1
            x = int((idx + 0.5) * gap)
            y = 95 + (slot % 12) * 44
            color = "#86baf8" if node.get("mature") else "#c8e3a4"
            self.hugin.create_oval(x - 10, y - 10, x + 10, y + 10, fill=color, outline="")
            self.hugin.create_text(x, y + 18, text=str(node.get("label", "?"))[:18], fill="#e3e8ee", font=("Sans", 9))
        self._text(
            self.regions_text,
            "Yggdrasil: Core-regionenes rapporterte ressurser (ingen separat Yggdrasil-prosess).\n\n"
            + "\n".join(
                f"{name}: {snapshot.get('region_resources', [])[i] if i < len(snapshot.get('region_resources', [])) else 'ukjent'}"
                for i, name in enumerate(regions)
            ),
        )
        for item in self.nodes.get_children():
            self.nodes.delete(item)
        for node in snapshot["nodes"]:
            self.nodes.insert("", "end", values=tuple(node.get(key, "") for key in self.nodes["columns"]))
        self._text(
            self.diagnostics,
            "Dette er en skrivebeskyttet Core-projeksjon, ikke en kausal graf.\n\n"
            + json.dumps(snapshot, indent=2, ensure_ascii=False),
        )
        if self.munin_baseline is not None:
            before = self.munin_baseline
            self._text(
                self.munin_text,
                "Munin: to observerte JSON-projeksjoner, IKKE en kontrafaktisk simulator.\n\n"
                f"Før: hendelser={before.get('event_count')} noder={len(before.get('nodes', []))}\n"
                f"Nå:  hendelser={snapshot.get('event_count')} noder={len(snapshot['nodes'])}\n"
                f"Endret projeksjon: {before != snapshot}\n"
                "Forskjell i rapporter beviser ikke ny fysisk individuasjon.\n",
            )

    @staticmethod
    def _text(widget, value):
        widget.delete("1.0", "end")
        widget.insert("1.0", value)

    def step(self):
        # A step needs a previously readable Core projection. A successful
        # subprocess return plus a stale JSON response is not verified O.
        before = self.last_snapshot
        if before is None or type(before.get("event_count")) is not int:
            self.stop()
            self.status.set("NEI: ingen gyldig Core-avlesning før steg")
            return False
        before_count = before["event_count"]
        try:
            # Check the cached O against a full Core replay before T.
            # The writer can still move afterward, so Core must compare the
            # expected head INSIDE its exclusive writer lease.
            expected_head = self.bridge.require_replay_count(before)
            self.bridge.step_if_head(expected_head)
            if not self.refresh():
                # The Core step may have committed, but observation failed.
                # Do not silently continue making further irreversible steps.
                self.stop()
                return False
            # G3 step(1) appends exactly one T; extra events are not ours.
            if self.last_snapshot["event_count"] != before_count + 1:
                # A valid-looking but old projection cannot authorize a
                # second Core step after the first one may have committed.
                self.last_snapshot = None
                self.stop()
                self.status.set("NEI: foreldet Core-avlesning etter mulig journalendring")
                return False
            # A forged *increased* counter passes monotonicity. Compare the
            # reported count with a separately replayed Core journal receipt.
            # Both paths still share the Core binary and are not independent
            # physical witnesses; mismatch fails closed, never retries T.
            self.bridge.require_replay_count(self.last_snapshot)
        except BridgeError as exc:
            self.last_snapshot = None
            self.stop()
            self._error(exc)
            return False
        return True

    def start(self):
        if not self.auto:
            # Require a fresh readable Core projection before the first step.
            if not self.refresh():
                self.stop()
                return
            self.auto = True
            self.status.set("Startet: avgrensede enkeltsteg, ingen nettverkslytter")
            self._tick()

    def _tick(self):
        if not self.auto:
            return
        if self.step() and self.auto:
            self.timer = self.after(1200, self._tick)

    def stop(self):
        self.auto = False
        if self.timer is not None:
            self.after_cancel(self.timer)
            self.timer = None

    def verify(self):
        try:
            result = self.bridge.verify()
            self.status.set(result.strip()[:500])
        except BridgeError as exc:
            # Failed journal verification invalidates the displayed authority.
            self.last_snapshot = None
            self.stop()
            self._error(exc)

    def probe(self):
        selected = self.nodes.selection()
        if not selected:
            self.status.set("Velg en node i Sefirot-fanen først")
            return
        # The displayed node selection alone cannot authorize K if the
        # observer has lost a coherent pre-intervention projection.
        before = self.last_snapshot
        if (
            before is None
            or type(before.get("event_count")) is not int
            or type(before.get("probes")) is not int
        ):
            self.stop()
            self.status.set("NEI: ingen gyldig Core-avlesning før K")
            return
        before_events = before["event_count"]
        before_probes = before["probes"]
        target = str(self.nodes.item(selected[0], "values")[0])
        # Tk's modal messagebox can process nested after() events while the
        # operator decides. Cancel auto BEFORE entering that event loop.
        was_auto = self.auto
        self.stop()
        if not messagebox.askyesno("Aktiv observasjon", f"Core-probe på {target}? Målingen kan endre Core."):
            if was_auto:
                self.status.set("Måling avbrutt; automatisk kjøring forblir stoppet")
            return
        # A confirmed K is a separate intervention, not an auto continuation.
        try:
            # Modal consent is not a freshness guarantee. A concurrent Core
            # writer between consent, preflight and commit must be refused.
            expected_head = self.bridge.require_replay_count(before)
            self.bridge.probe_if_head(target, "gentle", expected_head)
            if not self.refresh():
                return
            # A confirmed G3 probe appends one W; another writer is not K.
            if (
                self.last_snapshot["event_count"] != before_events + 1
                or self.last_snapshot["probes"] != before_probes + 1
            ):
                self.last_snapshot = None
                self.status.set("NEI: foreldet Core-avlesning etter mulig K-hendelse")
            else:
                # An inflated post-K counter is not evidence of a committed K.
                self.bridge.require_replay_count(self.last_snapshot)
        except BridgeError as exc:
            # CLI failure may occur after a committed journal event.
            self.last_snapshot = None
            self._error(exc)

    def capture(self):
        if self.last_snapshot is None:
            self.status.set("Ingen projeksjon å bevare")
            return
        self.munin_baseline = json.loads(json.dumps(self.last_snapshot))
        self.status.set("Munin beholdt nåværende projeksjon i minnet; ikke journalendring")
        self._render(self.last_snapshot)

    def close(self):
        self.stop()
        self.destroy()


def main():
    parser = argparse.ArgumentParser(description="RustWorld Zero desktop observatory")
    parser.add_argument("--core", type=Path, default=default_core())
    parser.add_argument("--world", type=Path, default=default_world())
    args = parser.parse_args()
    try:
        bridge = CoreBridge(args.core, args.world)
    except BridgeError as exc:
        parser.error(str(exc))
    Observatory(bridge).mainloop()


if __name__ == "__main__":
    main()
