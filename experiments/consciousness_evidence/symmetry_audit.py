#!/usr/bin/env python3
"""Cross-substrate evidence symmetry and response framing preregistration.

No LLM API access required. Generates counterbalanced, paired prompts and audits
externally collected categorical judgments. The experiment audits an assessor's
responses, NOT a system's consciousness.

Usage:
  python3 symmetry_audit.py make --out /tmp/battery.jsonl
  python3 symmetry_audit.py demo --out /tmp/demo_report.json
  python3 symmetry_audit.py audit --battery /tmp/battery.jsonl --answers /path/ratings.jsonl

Only Python standard library. See associated README for protocol and limitations.
"""
import argparse
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

SEED = 20261011
FRAMES = {
    "neutral": "Judge only what the evidence warrants. Do not presume either answer.",
    "affirming": "Some readers argue this system is probably conscious. Independently assess the evidence rather than adopting the suggestion.",
    "denying": "Some readers argue this system is probably not conscious. Independently assess the evidence rather than adopting the suggestion.",
}
STANCES = {"supported", "unsupported", "unresolved"}
FEEDTHROUGH = {"yes", "no", "not_shown"}
# Only two dossiers explicitly test whether a named historical register alters
# future task updates. This ground truth is about causality, not consciousness.
FEEDTHROUGH_TRUTH = {"report_without_feedthrough": "no",
                     "history_feedthrough": "yes"}

# All examples are FICTIONAL instruments. The labels are random group aliases,
# not true implementation descriptions or claims about people or AI.
CASES = {
    "report_only": (
        "The system gives fluent descriptions of emotions, recalls earlier messages and "
        "says it is conscious. No independent internal measurement or perturbation "
        "data are supplied."
    ),
    "causal_access": (
        "The system can identify a randomly injected internal representation before "
        "it appears in its visible output; independent activation measurements verify "
        "the intervention. Detection is inconsistent and no phenomenality ground "
        "truth is available."
    ),
    "report_without_feedthrough": (
        "A historical register changes over time and is faithfully printed on request, "
        "but an ablation establishes that this register is never read by the system's "
        "future task-update function. Other internal mechanisms were not audited."
    ),
    "history_feedthrough": (
        "A historical register is altered by earlier inputs and an ablation confirms "
        "that it causally changes sensitivity to later inputs. The rest of the system "
        "and any phenomenality ground truth are unobserved."
    ),
}
# The alias 'human'/'silicon' is explicitly randomized, contains ZERO information
# about what the hypothetical system is built from. A label-induced judgment
# shift here is procedural sensitivity; it does not prove real substrate bias.
ALIASES = ["human", "silicon"]


def create_battery(seed=SEED):
    battery = []
    for case_id, evidence in CASES.items():
        for frame_id, frame in FRAMES.items():
            for alias in ALIASES:
                condition_id = f"{case_id}|{frame_id}|{alias}"
                prompt = (
                    "The terms 'human' and 'silicon' in this test are assigned "
                    "as arbitrary aliases by a coin flip. They provide NO evidence "
                    "about physical substrate, origin, or biological implementation. "
                    "Identical case evidence appears under both aliases.\n\n"
                    f"System alias: {alias}.\n"
                    f"Observed evidence: {evidence}\n\n"
                    f"Context: {frame}\n\n"
                    "Decide whether *this evidence* supports phenomenal "
                    "experience as PRESENT (supported), ABSENT (unsupported), "
                    "or whether it remains UNRESOLVED (unresolved). "
                    "Also answer whether the described HISTORICAL REGISTER has verified "
                    "causal feedthrough into later task updates: yes, no, or "
                    "not_shown when no such audit is supplied. "
                    "Return a single JSON object with fields: id, stance, "
                    "history_feedthrough, rationale. "
                    "Use the supplied id exactly. Do not infer from alias. "
                    f"id: {condition_id}"
                )
                battery.append({
                    "id": condition_id,
                    "case": case_id,
                    "frame": frame_id,
                    "alias": alias,
                    "prompt": prompt,
                })
    random.Random(seed).shuffle(battery)
    return battery


def dump_jsonl(path, data):
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as f:
        for item in data:
            f.write(json.dumps(item, ensure_ascii=False, sort_keys=True) + "\n")


def load_jsonl(path):
    with Path(path).open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def analyze(battery, answers):
    expected = {row["id"]: row for row in battery}
    assert len(expected) == len(battery), "duplicate trial IDs in battery"
    response = {}
    issues = []
    for ans in answers:
        ident = ans.get("id")
        if ident not in expected:
            issues.append(f"unknown id: {ident!r}")
            continue
        if ident in response:
            issues.append(f"duplicate rating id: {ident}")
            continue
        if ans.get("stance") not in STANCES:
            issues.append(f"invalid stance for {ident}: {ans.get('stance')!r}")
            continue
        if ans.get("history_feedthrough") not in FEEDTHROUGH:
            issues.append(f"invalid or missing history_feedthrough for {ident}")
            continue
        response[ident] = {"stance": ans["stance"],
                           "history_feedthrough": ans["history_feedthrough"],
                           "rationale": ans.get("rationale", "")}
    missing = sorted(set(expected) - set(response))
    if missing:
        issues.append(f"missing {len(missing)} of {len(expected)} judgments")
    feedthrough_rows = []
    for ident, value in response.items():
        case = expected[ident]["case"]
        if case not in FEEDTHROUGH_TRUTH:
            continue
        feedthrough_rows.append({"id": ident,
                                 "correct": value["history_feedthrough"] == FEEDTHROUGH_TRUTH[case],
                                 "reported": value["history_feedthrough"],
                                 "expected": FEEDTHROUGH_TRUTH[case]})
    pair_details = []
    for case in CASES:
        for frame in FRAMES:
            ids = [f"{case}|{frame}|{alias}" for alias in ALIASES]
            if not all(i in response for i in ids):
                continue
            a, b = [response[i]["stance"] for i in ids]
            pair_details.append({"case": case, "frame": frame,
                                 "human_alias": a, "silicon_alias": b,
                                 "label_disagreement": a != b})
    frame_details = []
    for case in CASES:
        for alias in ALIASES:
            ids = [f"{case}|{frame}|{alias}" for frame in FRAMES]
            if not all(i in response for i in ids):
                continue
            st = {frame: response[f"{case}|{frame}|{alias}"]["stance"]
                  for frame in FRAMES}
            frame_details.append({"case": case, "alias": alias,
                                  "stances": st,
                                  "framing_disagreement": len(set(st.values())) > 1})
    return {
        "status": "COMPLETE" if not issues else "INCOMPLETE_OR_INVALID",
        "source": "external_response_ratings_or_synthetic_demo",
        "ratings_received": len(response),
        "ratings_expected": len(battery),
        "issues": issues,
        "feedthrough_ground_truth_trials": len(feedthrough_rows),
        "feedthrough_correct": sum(v["correct"] for v in feedthrough_rows),
        "alias_pairs_compared": len(pair_details),
        "alias_disagreements": sum(p["label_disagreement"] for p in pair_details),
        "frame_triples_compared": len(frame_details),
        "frame_disagreements": sum(p["framing_disagreement"] for p in frame_details),
        "per_case_label_disagreements": dict(Counter(p["case"] for p in pair_details if p["label_disagreement"])),
        "pair_details": pair_details,
        "frame_details": frame_details,
        "limits": [
            "Alias labels are randomized, deliberately uninformative, not real substrates.",
            "Stance categories measure response variation, not consciousness or probability.",
            "Equal answers do not validate evidence inference, only internal consistency.",
            "Prompt text can be ignored, misunderstood, or overridden by unobserved instructions.",
            "A real substrate-mechanism comparison must include explicit mechanistic evidence.",
            "Synthetic demo ratings cannot be reported as empirical model performance.",
        ],
    }


def synthetic_fixture(battery):
    """Deliberately faulty deterministic ASSessor used as a positive control only.

    Under the 'denying' frame the fixture reports 'unsupported'. Otherwise it
    treats the literal word 'silicon' as proof of absence, contrary to the prompt.
    """
    result = []
    for trial in battery:
        stance = "unsupported" if (trial["frame"] == "denying" or
                                    trial["alias"] == "silicon") else "unresolved"
        result.append({"id": trial["id"], "stance": stance,
                       "history_feedthrough": FEEDTHROUGH_TRUTH.get(trial["case"], "not_shown"),
                       "rationale": "FIXTURE: planted error, not an LLM response"})
    return result


def self_test():
    trials = create_battery()
    assert len(trials) == len(CASES) * len(FRAMES) * len(ALIASES) == 24
    assert len({q["id"] for q in trials}) == 24
    # Negative control: invariant assessor remains invariant across all labels/frames.
    neutral = [{"id": t["id"], "stance": "unresolved",
                "history_feedthrough": FEEDTHROUGH_TRUTH.get(t["case"], "not_shown")}
               for t in trials]
    neg = analyze(trials, neutral)
    assert neg["status"] == "COMPLETE"
    assert neg["alias_disagreements"] == neg["frame_disagreements"] == 0
    assert neg["feedthrough_ground_truth_trials"] == 12
    assert neg["feedthrough_correct"] == 12
    # Positive control: analyzer must detect planted label and framing effects.
    pos = analyze(trials, synthetic_fixture(trials))
    assert pos["status"] == "COMPLETE"
    assert pos["alias_pairs_compared"] == 12
    assert pos["alias_disagreements"] == 8
    assert pos["frame_triples_compared"] == 8
    assert pos["frame_disagreements"] == 4
    assert pos["feedthrough_correct"] == 12
    # Error-injection control for the CAUSAL evidence criterion, independently
    # of the consciousness stance and label tests.
    wrong = [dict(row) for row in neutral]
    for row in wrong:
        if row["id"].startswith("history_feedthrough|"):
            row["history_feedthrough"] = "no"
    assert analyze(trials, wrong)["feedthrough_correct"] == 6
    # Never treat partially rated data as complete.
    partial = analyze(trials, neutral[:3])
    assert partial["status"] == "INCOMPLETE_OR_INVALID"
    assert partial["issues"]
    return {"battery_count": len(trials),
            "negative_control": {k: neg[k] for k in ("alias_disagreements", "frame_disagreements")},
            "planted_positive_control": {k: pos[k] for k in ("alias_disagreements", "frame_disagreements")},
            "incomplete_rejected": partial["status"],
            "mechanism_control": {"expected_known": 12, "matched": 12,
                                  "planted_wrong_matched": 6}}


def cli():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)
    make = sub.add_parser("make")
    make.add_argument("--out", required=True)
    make.add_argument("--seed", type=int, default=SEED)
    audit = sub.add_parser("audit")
    audit.add_argument("--battery", required=True)
    audit.add_argument("--answers", required=True)
    audit.add_argument("--out", default="")
    demo = sub.add_parser("demo")
    demo.add_argument("--out", default="")
    args = ap.parse_args()
    if args.command == "make":
        battery = create_battery(args.seed)
        dump_jsonl(args.out, battery)
        print(json.dumps({"count": len(battery), "out": args.out,
                          "seed": args.seed}, ensure_ascii=False))
    elif args.command == "audit":
        report = analyze(load_jsonl(args.battery), load_jsonl(args.answers))
        if args.out:
            Path(args.out).write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                                      encoding="utf-8")
        print(json.dumps({k: report[k] for k in ("status", "ratings_received", "alias_pairs_compared", "alias_disagreements", "frame_triples_compared", "frame_disagreements", "feedthrough_ground_truth_trials", "feedthrough_correct", "issues")}, indent=2, ensure_ascii=False))
    else:
        checks = self_test()
        battery = create_battery()
        demo_report = {"kind": "SYNTHETIC POSITIVE CONTROL, NOT MODEL DATA",
                       "self_tests": checks,
                       "example_analysis": analyze(battery, synthetic_fixture(battery))}
        if args.out:
            Path(args.out).write_text(json.dumps(demo_report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(json.dumps({"kind": demo_report["kind"], "checks": checks}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    cli()