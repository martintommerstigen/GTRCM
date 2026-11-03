from itertools import product

def one_hop(a, g):
    return (a & g), (0, 0)

def two_hop(a, g_ab, g_bc):
    b = a & g_ab
    c = b & g_bc
    return (b, c), (0, 0, 0)

for g, a in product((0, 1), repeat=2):
    print("one", g, a, one_hop(a, g))

assert one_hop(0, 1)[0] != one_hop(1, 1)[0]
assert one_hop(0, 1)[1] == one_hop(1, 1)[1]
assert one_hop(0, 0)[0] == one_hop(1, 0)[0]

for a, g_ab, g_bc in product((0, 1), repeat=3):
    print("two", a, g_ab, g_bc, two_hop(a, g_ab, g_bc))

assert two_hop(0, 1, 1)[0][1] != two_hop(1, 1, 1)[0][1]
assert two_hop(0, 0, 1)[0][1] == two_hop(1, 0, 1)[0][1]
assert two_hop(0, 1, 0)[0][1] == two_hop(1, 1, 0)[0][1]
assert two_hop(0, 1, 1)[1] == two_hop(1, 1, 1)[1]

print("PASS")
