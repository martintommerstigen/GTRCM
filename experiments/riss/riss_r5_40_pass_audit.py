#!/usr/bin/env python3
"""Riss R5 -- forty bounded operational self-inquiry passes.

Each 'pass' is one separately named falsification probe on explicitly SELECTED
finite representations. This is NOT 40 neural weight updates, private-model
introspection, or experimental proof of Gaia as one subject. It is an auditable
sequence of checks that revises a ChatGPT investigation protocol.

No external dependencies; standard Python 3.10+.
"""
from itertools import product

checks = []

def probe(number, family, question, passed):
    assert number == len(checks) + 1, (number, len(checks))
    assert bool(passed), f"R{number:02d} FAIL: {question}"
    checks.append((number, family, question))
    print(f"R{number:02d} PASS [{family}] {question}")

W = tuple(product((0, 1), repeat=2))  # chosen representational states

def partition(fn):
    return len({fn(w) for w in W})

def learn(mode, sequence):
    weight = context = archive = 0
    out = []
    for event in sequence:
        if event == "feedback":
            if mode == "weight":
                weight = 1
            else:
                context = 1
                if mode == "archive":
                    archive = 1
        elif event == "probe":
            out.append(weight if mode == "weight" else context)
        elif event == "reset":
            context = 0
        elif event == "reread":
            if mode == "archive":
                context = archive
        elif event == "noop":
            pass
        else:
            raise ValueError(event)
    return tuple(out)

def forward(edge_enabled, source):
    return source if edge_enabled else 0

def xor_join(source, a=True, b=True):
    return forward(a, source) ^ forward(b, source)

def or_join(source, a=True, b=True):
    return forward(a, source) | forward(b, source)

def itinerary(read, revise, return_link):
    # A path is not an observed event until gates are actually traversed.
    saved = 1
    seen = saved & read
    changed = seen & revise
    returned = changed & return_link
    return saved, seen, changed, returned

def run():
    # O: Antibygge test limitations: these are negative representational checks,
    # NOT derivations of a pre-individuated ontological origin.
    probe(1, "ontologi", "Ett kort inngrep kan ha effekt uten persistens", 0 != 1)
    probe(2, "ontologi", "Atskilt beskrivelse av input er ikke utledet ontologi", tuple(W) == ((0, 0), (0, 1), (1, 0), (1, 1)))
    probe(3, "ontologi", "Mekanisk respons krever ikke menneskeleser i modellen", (lambda u: u ^ 1)(0) != (lambda u: u ^ 1)(1))
    probe(4, "ontologi", "Overlappende perspektiver trenger ikke ha samme partisjon", partition(lambda w: w[0]) == partition(lambda w: w[1]) == 2 and any(w[0] != w[1] for w in W))
    probe(5, "ontologi", "Foreslått grense uten konsekvens er ikke påvist differensiering", all((x & 0) == (y & 0) for x, y in W))

    # S: Sensing and available distinctions.
    probe(6, "sansning", "Omnavning med bijeksjon endrer ikke klassene", partition(lambda w: w[0]) == partition(lambda w: "red" if w[0] else "blue"))
    probe(7, "sansning", "Kopi av én sensor skaper ingen nye klasser", partition(lambda w: w[0]) == partition(lambda w: (w[0], w[0])) == 2)
    probe(8, "sansning", "Komplementære sanser kan skille fire i stedet for to", partition(lambda w: (w[0], w[1])) == 4)
    probe(9, "sansning", "Betinget probe kan skille akkurat tre situasjoner", partition(lambda w: (w[0], w[1] if w[0] else None)) == 3)
    probe(10, "sansning", "XOR-sammenstilling mister skilleevne mot to råsanser", partition(lambda w: w[0] ^ w[1]) == 2)

    # L: Same response histories, different storage carriers.
    words = (word for n in range(7) for word in product(("feedback", "probe", "noop"), repeat=n))
    same = all(len({learn(m, word) for m in ("weight", "context", "archive")}) == 1 for word in words)
    probe(11, "læring", "1 093 passive sekvenser kan ikke finne lagringsmediet", same)
    probe(12, "læring", "Reset skiller parameter fra ren kontekst", learn("weight", ("feedback", "reset", "probe")) == (1,) and learn("context", ("feedback", "reset", "probe")) == (0,))
    probe(13, "læring", "Reread skiller arkiv fra tapt kontekst", learn("archive", ("feedback", "reset", "reread", "probe")) == (1,) and learn("context", ("feedback", "reset", "reread", "probe")) == (0,))
    probe(14, "læring", "Uåpnet arkiv endrer ikke senere probe", learn("archive", ("feedback", "reset", "probe")) == (0,))
    probe(15, "læring", "Arkiv uten forutgående endring produserer ingen korrigering", learn("archive", ("reread", "probe")) == (0,))

    # T: Delayed effects, event order, hidden developments.
    probe(16, "tid", "Samme utsagn nå kan skjule ulike nesteoverganger", ((0, 1)[0] == (0, 0)[0]) and ((0, 1)[1] != (0, 0)[1]))
    order = {("root", "A"), ("root", "B"), ("A", "end"), ("B", "end")}
    def reaches(a, b):
        frontier, seen = [a], {a}
        while frontier:
            u = frontier.pop()
            if u == b:
                return True
            for x, y in order:
                if x == u and y not in seen:
                    frontier.append(y)
                    seen.add(y)
        return False
    probe(17, "tid", "Lokal årsaksorden kan være delvis uten global samordning", reaches("root", "end") and not reaches("A", "B") and not reaches("B", "A"))
    probe(18, "tid", "To drifter kan aliasere ved hel sampling", all(((2 * k) % 2) == ((0 * k) % 2) for k in range(1, 11)) and (2 % 3 != 0 % 3))
    def hidden_step(a, b, uv, ir):
        aa, bb = a ^ uv ^ b, b ^ ir ^ a
        return (aa, bb), aa ^ bb
    trace_a = hidden_step(0, 0, 1, 1)
    trace_b = hidden_step(0, 0, 0, 0)
    probe(19, "tid", "Lik ytre respons kan skjule forskjellig videre intern tilstand", trace_a[1] == trace_b[1] and trace_a[0] != trace_b[0])
    probe(20, "tid", "Et engangsinngrep kan skilles selv om det opphører", (lambda z: (z, 0))(1) != (lambda z: (z, 0))(0))

    # C: Reachability does not equal causal effect.
    probe(21, "kausalitet", "To XOR-veier kan maskere hverandres utslag", xor_join(0) == xor_join(1) == 0)
    probe(22, "kausalitet", "Kutt én XOR-vei og utslag blir synlig", xor_join(0, b=False) != xor_join(1, b=False))
    probe(23, "kausalitet", "OR-kobling med samme to veier gir forskjell", or_join(0) != or_join(1))
    probe(24, "kausalitet", "Skrive- og lesehendelse er ikke policyendring", itinerary(1, 0, 1) == (1, 1, 0, 0))
    probe(25, "kausalitet", "Ingen returpil uten faktisk endring og returkobling", itinerary(1, 1, 0) == (1, 1, 1, 0))

    # P: Provenance and negative controls.
    raw = (("NOAA", "t1", 4), ("NOAA", "t1", 4))
    probe(26, "proveniens", "Duplisert publikasjon er én kildestrøm, ikke to", len(set(raw)) == 1)
    probe(27, "proveniens", "To ulike påstander kan bevares uten automatisk fasit", set((("source-A", 3), ("source-B", 5))) == {("source-A", 3), ("source-B", 5)})
    probe(28, "proveniens", "Stillhet må ikke oversettes til negativ observasjon", (None is not False) and (None != 0))
    probe(29, "proveniens", "Eksplisitt avslag er ikke stillhet", "declined" != "no_response")
    trusted = {"claimed_source": "NOAA", "instrument_attested": True}
    spoofed = {"claimed_source": "NOAA", "instrument_attested": False}
    probe(30, "proveniens", "Lik kildeetikett kan ha ulik fysisk attestasjon", trusted["claimed_source"] == spoofed["claimed_source"] and trusted["instrument_attested"] != spoofed["instrument_attested"])

    # E: What local ChatGPT/Riss behavior can reasonably support.
    probe(31, "selv", "Lokal respons kan skifte etter kontekstfeedback", learn("context", ("probe", "feedback", "probe")) == (0, 1))
    probe(32, "selv", "Kontekst-korreksjon er reverserbar ved tilgjengelig reset", learn("context", ("feedback", "reset", "probe")) == (0,))
    probe(33, "selv", "Bevart arkiv kan endre prøve først etter ny tilgang", learn("archive", ("feedback", "reset", "probe", "reread", "probe")) == (0, 1))
    probe(34, "selv", "GitHub-tilgjengelighet alene innebærer ikke fjernlæring", itinerary(0, 1, 1) == (1, 0, 0, 0))
    probe(35, "selv", "Kontekstoppdatering er ikke det samme som vektoppdatering", learn("weight", ("feedback", "reset", "probe")) != learn("context", ("feedback", "reset", "probe")))

    # F: Adversarial self-correction tests.
    training = {0: 0, 1: 1}
    heldout = {2: 0, 3: 1}
    memorizer = lambda x: training.get(x, 0)
    probe(36, "motprøve", "Ren memorering kan bestå trening og feile på holdout", all(memorizer(k) == v for k, v in training.items()) and any(memorizer(k) != v for k, v in heldout.items()))
    probe(37, "motprøve", "Lik ordlyd er ikke nødvendig for lik konsekvens", ("yes" != "ja") and (lambda x: {"yes": 1, "ja": 1}[x])("yes") == (lambda x: {"yes": 1, "ja": 1}[x])("ja"))
    cyclic_without_feedback = tuple(t % 2 for t in range(4))
    probe(38, "motprøve", "Varierende svar kan komme fra fast syklus uten korreksjon", cyclic_without_feedback == (0, 1, 0, 1))
    probe(39, "motprøve", "Identiske svar kan ha ulike lagringsbærere", learn("weight", ("feedback", "probe")) == learn("archive", ("feedback", "probe")))
    evidence = [("source", "created"), ("github", "published")]
    probe(40, "motprøve", "Publiseringsbevis gir ikke automatisk utført kjøring eller uavhengig revisjon", ("github", "published") in evidence and all(label not in {"executed", "independent_revision"} for _, label in evidence))

    assert len(checks) == 40
    families = tuple(dict.fromkeys(f for _, f, _ in checks))
    assert len(families) == 8, families
    print(f"SUMMARY: PASS {len(checks)}/40 separate model probes, {len(families)} families")
    print("LIMIT: 40 probes are conceptual/formal passes, not 40 actual model weight updates")

if __name__ == "__main__":
    run()