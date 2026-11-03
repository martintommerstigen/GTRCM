PARTITIONS = [((0, 1),), ((0,), (1,))]

def q0(x):
    return (0, "reset")

def q1(x):
    return (x, "reset")

def congruent(partition, repertoire):
    for block in partition:
        for x in block:
            for y in block:
                for probe in repertoire:
                    if probe(x) != probe(y):
                        return False
    return True

no_probe = [q0]
with_probe = [q0, q1]

print("no_probe", [(p, congruent(p, no_probe)) for p in PARTITIONS])
print("with_probe", [(p, congruent(p, with_probe)) for p in PARTITIONS])

assert congruent(PARTITIONS[0], no_probe)
assert not congruent(PARTITIONS[0], with_probe)
assert congruent(PARTITIONS[1], with_probe)

print("PASS")
