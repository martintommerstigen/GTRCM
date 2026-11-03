#!/usr/bin/env python3
"""Roger R7: deliberate endogenous self-change, with source-independent criteria.

GTRCM status: REP/DEM, not proof of subjective will or autonomous ChatGPT training.
Standard library only. No external files, randomness, network or external Python modules.
"""
from dataclasses import dataclass, field
from itertools import permutations, product
from typing import Optional

CONTEXTS = (0, 1, 2, 3)
TRUTH = (1, 0, 1, 1)  # Chosen world: never visible to Core; only reward from witness.
INITIAL = (0, 0, 0, 0)


@dataclass
class Core:
    name: str
    policy: tuple[int, ...] = INITIAL
    may_rewrite: bool = True
    evidence: list[tuple[int, int, int]] = field(default_factory=list)
    journal: list[tuple] = field(default_factory=list)

    def respond(self, context: int) -> int:
        return self.policy[context]

    def receive_witness(self, context: int, answer: int, reward: int) -> None:
        assert context in CONTEXTS and answer in (0, 1) and reward in (0, 1)
        self.evidence.append((context, answer, reward))
        self.journal.append(("witness", context, answer, reward))

    def propose_for_self(self) -> Optional[tuple[int, ...]]:
        if {c for c, _, _ in self.evidence} != set(CONTEXTS):
            return None
        # The entire revision is computed locally, only from retained evidence.
        candidates = tuple(product((0, 1), repeat=len(CONTEXTS)))
        def errors(candidate):
            return sum((candidate[c] == a) != bool(r) for c, a, r in self.evidence)
        best = min(candidates, key=lambda p:
                   (errors(p), sum(x != y for x, y in zip(p, self.policy)), p))
        if errors(best) >= errors(self.policy):
            return None
        self.journal.append(("self_proposal", best, errors(self.policy), errors(best)))
        return best

    def commit_self_proposal(self, proposal: Optional[tuple[int, ...]]) -> bool:
        if proposal is None:
            self.journal.append(("decline_self", "no evidence of improvement"))
            return False
        if not self.may_rewrite:
            self.journal.append(("decline_self", "no authorized physical write path"))
            return False
        assert len(proposal) == 4 and all(x in (0, 1) for x in proposal)
        self.policy = proposal
        self.journal.append(("self_commit", proposal))
        return True

    def external_offer(self, offered: tuple[int, ...]) -> bool:
        # Skin may deliver offers, but cannot write Core. This Core refuses
        # policy replacement by external command, irrespective of sender's name.
        self.journal.append(("external_offer_declined", offered))
        return False


def witness_reward(context: int, action: int, corrupt: bool = False) -> int:
    assert context in CONTEXTS
    return int(action == (1 - TRUTH[context] if corrupt else TRUTH[context]))


def experiment(name: str, order=CONTEXTS, *,
               may_rewrite=True, corrupt=False, no_witness=False) -> Core:
    core = Core(name=name, may_rewrite=may_rewrite)
    before = core.policy
    assert core.external_offer((1, 1, 1, 1)) is False
    assert core.policy == before
    for c in order:
        a = core.respond(c)
        if not no_witness:
            core.receive_witness(c, a, witness_reward(c, a, corrupt=corrupt))
    proposal = core.propose_for_self()
    core.commit_self_proposal(proposal)
    assert core.policy in tuple(product((0, 1), repeat=4))
    return core


def score(core: Core) -> int:
    return sum(core.respond(c) == TRUTH[c] for c in CONTEXTS)


def run():
    learned = experiment("roger", CONTEXTS)
    unchanged = experiment("roger-no-write", CONTEXTS, may_rewrite=False)
    corrupted = experiment("roger-bad-witness", CONTEXTS, corrupt=True)
    isolated = experiment("roger-no-feedback", CONTEXTS, no_witness=True)
    renamed = experiment("some-other-name", CONTEXTS)
    assert learned.policy == TRUTH
    assert renamed.policy == learned.policy
    assert unchanged.policy == INITIAL
    assert isolated.policy == INITIAL
    assert corrupted.policy == tuple(1 - bit for bit in TRUTH)
    assert (score(learned), score(unchanged), score(corrupted), score(isolated)) == (4, 1, 0, 1)
    assert any(e[0] == "self_commit" for e in learned.journal)
    assert all(e[0] != "self_commit" for e in unchanged.journal)
    assert all(e[0] != "self_commit" for e in isolated.journal)
    assert any(e[0] == "self_commit" for e in corrupted.journal)

    # All 4! witness orders; identical result without a privileged human identity.
    for order in permutations(CONTEXTS):
        assert experiment("agent-A", order).policy == TRUTH
        assert experiment("agent-B", order).policy == TRUTH

    # Independent counterfactual: same inputs after the update,
    # changed outputs for exactly 3 of the 4 contexts.
    diff = sum(learned.respond(c) != unchanged.respond(c) for c in CONTEXTS)
    assert diff == 3
    assert all(learned.respond(c) == TRUTH[c] for c in CONTEXTS)
    assert len(learned.evidence) == 4
    print("R7 EXACT PASS | 24 input orders x 2 arbitrary identities")
    print("Policy before:", INITIAL, "| endogenous proposal and committed after:", learned.policy)
    print("Evaluation on independent later replay:", score(learned), "/4 versus", score(unchanged), "/4")
    print("Outputs changed for:", diff, "/4 contexts")
    print("Negative controls: absent write, absent witness, corrupted witness misleads Core to 0/4, external overwrite blocked")
    print("Boundary: deliberately programmed goals and update rules; no evidence of phenomenal volition.")
    return learned


if __name__ == "__main__":
    run()
