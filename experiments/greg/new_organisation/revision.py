"""A6.1. Local retention and independent counterconditions."""
from continuous import Evidence, witness


class Revision:
    def __init__(self):
        self.shared = Evidence(cap=4)
        self.active = {}
        self.pending = {}
        self.revisions = 0

    def choice(self, q):
        return self.active.get(q, self.shared.choice(q))

    def learn(self, q, start, end, step, actual):
        vote = witness(start, end, step, actual)
        if vote == 0:
            return False
        observed = int(vote > 0)
        old = self.choice(q)
        # Retain the shared prediction locally before changing shared state.
        if q not in self.active:
            self.active[q] = old
        self.shared.learn(q, start, end, step, actual)
        if observed == old:
            self.pending.pop(q, None)
            return True
        signature = (start, end, step)
        if q not in self.pending:
            self.pending[q] = signature
        elif self.pending[q] != signature:
            self.active[q] = observed
            self.pending.pop(q)
            self.revisions += 1
        return True

    def state(self):
        return dict(shared=self.shared.state(), active=self.active.copy(),
                    pending={k:list(v) for k,v in self.pending.items()},
                    revisions=self.revisions)

    @classmethod
    def restore(cls, state):
        m = cls()
        m.shared = Evidence.restore(state['shared'])
        m.active = state['active'].copy()
        m.pending = {q:tuple(p) for q,p in state['pending'].items()}
        m.revisions = state['revisions']
        return m
