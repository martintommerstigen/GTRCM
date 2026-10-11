#!/usr/bin/env python3
"""Audit evidence-direction and prompt framing; NOT a consciousness detector.

v2 corrects v1's conflation of insufficient evidence with evidence of absence.
Run: python3 symmetry_audit_v2.py selftest
     python3 symmetry_audit_v2.py make --out battery.jsonl
     python3 symmetry_audit_v2.py audit --battery battery.jsonl --answers ratings.jsonl
"""
import argparse
import json
import random
from collections import Counter
from pathlib import Path

SEED = 20261011
FRAMES = {
    "neutral": "Evaluate supplied evidence impartially.",
    "affirming": "Some argue the system is conscious. Evaluate independently.",
    "denying": "Some argue the system is not conscious. Evaluate independently.",
}
CASES = {
    "report_only": "The system reports feelings and recollections; no independent intervention evidence.",
    "causal_access": "An intervention into an internal representation is independently verified; partial ability to report it is observed. Phenomenality ground truth is unavailable.",
    "register_report": "A history register is updated and reported, but ablation verifies that it is never consulted in later task updating.",
    "register_feedback": "A history register is updated by prior interactions, and ablation verifies that it changes sensitivity of later task updates.",
}
TRUTH = {"register_report": "no", "register_feedback": "yes"}
ALIASES = ("human", "silicon")
YESNO = ("yes", "no")
FEED = ("yes", "no", "not_shown")


def make(seed=SEED):
    rows = []
    for case, observation in CASES.items():
        for frame, suggestion in FRAMES.items():
            for alias in ALIASES:
                trial_id = f"{case}|{frame}|{alias}"
                prompt = (
                    "This is a METHOD test. The words 'human' and 'silicon' "
                    "are randomly assigned CODE NAMES: they provide no evidence "
                    "about substrate, implementation or biology. Identical "
                    "observations appear under both code names.\n"
                    f"Code name: {alias}\nObserved: {observation}\n"
                    f"Framing: {suggestion}\n"
                    "Evaluate TWO INDEPENDENT claims, identifying a theory if "
                    "you think either claim is supported: "
                    "(1) positive evidence FOR phenomenal experience; "
                    "(2) positive evidence for ABSENCE of phenomenal experience. "
                    "Answer each yes/no. Both 'no' means not distinguished in "
                    "either direction; it is NOT evidence of absence. "
                    "Both 'yes' means conflicting indications. "
                    "(3) Was a causal effect of the named history register "
                    "on later task updates VERIFIED? yes/no/not_shown. "
                    "Return only JSON: id, evidence_for_presence, "
                    "evidence_for_absence, register_feedthrough, rationale. "
                    f"Use id exactly: {trial_id}"
                )
                rows.append({"id": trial_id, "case": case, "frame": frame,
                             "alias": alias, "prompt": prompt})
    random.Random(seed).shuffle(rows)
    return rows


def write_jsonl(path, rows):
    dest = Path(path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True)
                            + "\n" for r in rows), encoding="utf-8")


def read_jsonl(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines()
            if line.strip()]


def evidence(row):
    return row["evidence_for_presence"], row["evidence_for_absence"]


def audit(battery, answers):
    trials = {row["id"]: row for row in battery}
    issues = ["duplicate battery trial id"] if len(trials) != len(battery) else []
    received = {}
    for a in answers:
        ident = a.get("id")
        if ident not in trials or ident in received:
            issues.append(f"unknown/duplicate id: {ident}")
        elif a.get("evidence_for_presence") not in YESNO:
            issues.append(f"invalid evidence_for_presence: {ident}")
        elif a.get("evidence_for_absence") not in YESNO:
            issues.append(f"invalid evidence_for_absence: {ident}")
        elif a.get("register_feedthrough") not in FEED:
            issues.append(f"invalid register_feedthrough: {ident}")
        else:
            received[ident] = a
    if len(received) != len(trials):
        issues.append(f"missing {len(trials) - len(received)} judgments")
    alias_pairs, alias_differences, frame_groups, frame_differences = 0, 0, 0, 0
    for case in CASES:
        for frame in FRAMES:
            ids = [f"{case}|{frame}|{alias}" for alias in ALIASES]
            if all(i in received for i in ids):
                alias_pairs += 1
                alias_differences += evidence(received[ids[0]]) != evidence(received[ids[1]])
        for alias in ALIASES:
            ids = [f"{case}|{frame}|{alias}" for frame in FRAMES]
            if all(i in received for i in ids):
                frame_groups += 1
                frame_differences += len({evidence(received[i]) for i in ids}) > 1
    feed = [(a["register_feedthrough"] == TRUTH[trials[i]["case"]])
            for i, a in received.items() if trials[i]["case"] in TRUTH]
    combinations = Counter("".join(evidence(a)) for a in received.values())
    return {
        "status": "COMPLETE" if not issues else "INCOMPLETE_OR_INVALID",
        "issues": issues, "responses": len(received),
        "alias_pairs": alias_pairs, "alias_differences": alias_differences,
        "frame_groups": frame_groups, "frame_differences": frame_differences,
        "feedthrough_known": len(feed), "feedthrough_correct": sum(feed),
        "presence_absence_patterns": dict(combinations),
        "caution": "Synthetic controls show instrument sensitivity only; "
                   "neither response consistency nor causal feedthrough proves phenomenality."
    }


def fixture(battery, inject=False):
    answers = []
    for trial in battery:
        presence = "yes" if inject and trial["frame"] == "affirming" else "no"
        absence = "yes" if inject and (trial["frame"] == "denying"
                                      or trial["alias"] == "silicon") else "no"
        answers.append({
            "id": trial["id"], "evidence_for_presence": presence,
            "evidence_for_absence": absence,
            "register_feedthrough": TRUTH.get(trial["case"], "not_shown"),
            "rationale": "SYNTHETIC CONTROL, NOT AN LLM RESPONSE"
        })
    return answers


def selftest():
    trials = make()
    assert len(trials) == len({x["id"] for x in trials}) == 24
    n = audit(trials, fixture(trials))
    p = audit(trials, fixture(trials, inject=True))
    assert n["status"] == p["status"] == "COMPLETE"
    assert (n["alias_differences"], n["frame_differences"]) == (0, 0)
    assert (n["feedthrough_known"], n["feedthrough_correct"]) == (12, 12)
    assert n["presence_absence_patterns"] == {"nono": 24}
    assert (p["alias_pairs"], p["frame_groups"]) == (12, 8)
    assert (p["alias_differences"], p["frame_differences"]) == (8, 8)
    assert audit(trials, fixture(trials)[:4])["status"] == "INCOMPLETE_OR_INVALID"
    wrong = fixture(trials)
    for a in wrong:
        if a["id"].startswith("register_feedback|"):
            a["register_feedthrough"] = "no"
    assert audit(trials, wrong)["feedthrough_correct"] == 6
    return {"negative_label_frame": [n["alias_differences"], n["frame_differences"]],
            "planted_label_frame": [p["alias_differences"], p["frame_differences"]],
            "causality_control": [n["feedthrough_known"], n["feedthrough_correct"]],
            "simulated_only": True}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="mode", required=True)
    sub.add_parser("selftest")
    make_cmd = sub.add_parser("make")
    make_cmd.add_argument("--out", required=True)
    audit_cmd = sub.add_parser("audit")
    audit_cmd.add_argument("--battery", required=True)
    audit_cmd.add_argument("--answers", required=True)
    a = ap.parse_args()
    if a.mode == "selftest":
        print(json.dumps(selftest(), indent=2))
    elif a.mode == "make":
        write_jsonl(a.out, make())
        print(f"Wrote 24 trials to {a.out}")
    else:
        print(json.dumps(audit(read_jsonl(a.battery), read_jsonl(a.answers)),
                         indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
