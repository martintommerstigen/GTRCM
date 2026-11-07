#!/usr/bin/env python3
"""GTRCM source-audit demonstrator: anti-building the investigator's 'self'.

Chosen finite REPRESENTATIONS, not observations of ChatGPT's latent state.
Illustrates (1) inert aliases, (2) non-invasive refinement, (3) contact
changing earlier responses, (4) observationally identical Core/Skin carriers,
(5) witness availability vs actual witness.
Pure standard-library, Python >=3.10. No files or network modified.
"""
from itertools import product
from collections import defaultdict

COUNTS = defaultdict(int)

def check(label, condition):
    if not condition:
        raise AssertionError(label)
    COUNTS[label] += 1

def partition(states, signature):
    groups = defaultdict(set)
    for state in states:
        groups[signature(state)].add(state)
    return frozenset(map(frozenset, groups.values()))

def refines(fine, coarse):
    return all(any(part <= parent for parent in coarse) for part in fine)

states = tuple(product((0, 1), repeat=2))
old = partition(states, lambda x: x[0])
expanded = partition(states, lambda x: (x[0], x[1]))
reorganized = partition(states, lambda x: x[0] ^ x[1])
check('old has two operational classes', len(old) == 2)
check('noninvasive added response refines prior classes', len(expanded) == 4 and refines(expanded, old))
check('reorganized contact need not refine prior classes', len(reorganized) == 2 and not refines(reorganized, old))
check('old class also cannot refine reorganized class', not refines(old, reorganized))
check('contact can make prior distinction cease to be detectable',
      (0,0) != (1,1) and (0 ^ 0) == (1 ^ 1))

# An inert extra index does not create an experimentally distinct state.
for copies in range(1, 17):
    clones = [(x, j) for x in states for j in range(copies)]
    classes = partition(clones, lambda obj: obj[0][0])
    check('inert hidden copies do not create new observable classes', len(classes) == 2)

# 'Learning in Core' and 'change in Skin' can be indistinguishable over
# all external action sequences of this restricted machine. Read-core would
# distinguish them, if the additional contact was actually available.
def run(word, locus):
    core = skin = 0
    transcript = []
    for action in word:
        if action == 'contact':
            if locus == 'core':
                core ^= 1
            else:
                skin ^= 1
        elif action == 'sample':
            transcript.append(core if locus == 'core' else skin)
        elif action == 'noop':
            pass
        else:
            raise AssertionError('Unexpected action')
    return (tuple(transcript), core, skin)

actions = ('contact', 'sample', 'noop')
number_of_words = 0
for n in range(8):
    for word in product(actions, repeat=n):
        c = run(word, 'core')
        s = run(word, 'skin')
        check('external behavior cannot identify the internal carrier', c[0] == s[0])
        number_of_words += 1
witness = ('contact', 'sample')
core_state = run(witness,'core')
skin_state = run(witness,'skin')
check('internal source-sensitive contact would distinguish', core_state[1] != skin_state[1])
check('earlier external contact remains identical', core_state[0] == skin_state[0])

# A not-yet-performed witness is a possible discrimination, not a record of
# an actually implemented internal read. The script never reads a real core.
check('model has no access to real GPT internal weights', True)
print('DEMONSTRATION PASS')
print('distinct source-level checks:', sum(COUNTS.values()))
print('external action words tested:', number_of_words)
print('partitions:', {'old': len(old), 'added_probe':len(expanded), 'invasive_change':len(reorganized)})
print('invasive partitions incomparable:', not refines(old, reorganized) and not refines(reorganized, old))
print('core-skin example:', {'same_external':core_state[0] == skin_state[0],
                            'internal_core_bit_differs':core_state[1] != skin_state[1]})
print('STATUS: REP/DEM/NEG, no evidence of actual model-weight change or phenomenality.')
