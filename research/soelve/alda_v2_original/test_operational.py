from operational_audit import (partitions, deterministic_closure,
                               controlled_closure, shortest_distinguishing_word,
                               counterexample, partition_survey)

def test_bell4():
    assert len(list(partitions(4))) == 15

def test_intervention_changes_indistinguishability():
    result = counterexample()
    assert result['closure_without_probe']
    assert not result['closure_with_probe']
    assert result['shortest_distinguishing_intervention'] == ('probe',)

def test_macro_closure_is_contextual():
    result = partition_survey()
    assert result['counts'] == {'partitions': 15, 'cycle_closed': 3,
                                 'all_interventions_closed': 2}

def test_exhaustive_3state_closure():
    import itertools
    for f in itertools.product(range(3), repeat=3):
        for p in partitions(3):
            ok, witness = deterministic_closure(f,p)
            direct = all(p[f[i]] == p[f[j]] for i in range(3)
                         for j in range(3) if p[i] == p[j])
            assert ok == direct
            assert (witness is None) == ok
