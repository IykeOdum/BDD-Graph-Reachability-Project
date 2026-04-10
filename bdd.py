from pyeda.inter import *
from pyeda.boolalg.bdd import BDDONE, BDDZERO

# 5 Boolean variables per node (2^5 = 32 nodes)
# x = source node, y = destination node, z = intermediate node
x = [bddvar('x', i) for i in range(5)]
y = [bddvar('y', i) for i in range(5)]
z = [bddvar('z', i) for i in range(5)]

def get_minterm(n, variables):
    """Encodes a node number as a minterm over the given variables."""
    term = BDDONE
    for i in range(5):
        if (n >> i) & 1:
            term = term & variables[i]
        else:
            term = term & ~variables[i]
    return term

def build_R():
    """Builds BDD for the set of all edges R in the graph.
    Edge from i to j exists if (i+3)%32 == j or (i+8)%32 == j."""
    R = BDDZERO
    for i in range(32):
        j1 = (i + 3) % 32
        j2 = (i + 8) % 32
        R = R | (get_minterm(i, x) & get_minterm(j1, y))
        R = R | (get_minterm(i, x) & get_minterm(j2, y))
    return R

def build_Even():
    """Builds BDD for the set of all even nodes {0, 2, 4, ..., 30}."""
    Even = BDDZERO
    for i in range(0, 32, 2):
        Even = Even | get_minterm(i, x)
    return Even

def build_Prime():
    """Builds BDD for the set of all prime nodes {3, 5, 7, 11, 13, 17, 19, 23, 29, 31}."""
    Prime = BDDZERO
    primes = {3, 5, 7, 11, 13, 17, 19, 23, 29, 31}
    for prime in primes:
        Prime = Prime | get_minterm(prime, x)
    return Prime

def build_RR2(RR):
    """Builds BDD for R∘R — all pairs reachable in exactly 2 steps.
    Uses compose() to substitute variables and smoothing() to existentially quantify out z."""
    R_xz = RR.compose({y[k]: z[k] for k in range(5)})
    R_zy = RR.compose({x[k]: z[k] for k in range(5)})
    R_combined = R_xz & R_zy
    return R_combined.smoothing(frozenset(z))

def build_RR2_star(RR2):
    """Computes transitive closure of RR2 via fixed-point iteration.
    RR2star(u,v) is true if v is reachable from u in a positive even number of steps."""
    RR2_star = RR2
    while True:
        R_xz = RR2_star.compose({y[k]: z[k] for k in range(5)})
        R_zy = RR2.compose({x[k]: z[k] for k in range(5)})
        new_paths = (R_xz & R_zy).smoothing(frozenset(z))
        next_RR2_star = RR2_star | new_paths
        if next_RR2_star.equivalent(RR2_star):
            break
        RR2_star = next_RR2_star
    return RR2_star

def check_edge(bdd, i, j):
    """Returns True if edge (i, j) exists in the given BDD relation."""
    point = {x[k]: (i >> k) & 1 for k in range(5)}
    point.update({y[k]: (j >> k) & 1 for k in range(5)})
    return bdd.restrict(point) is BDDONE

def node_check(bdd, i):
    """Returns True if node i is in the given BDD set."""
    point = {x[k]: (i >> k) & 1 for k in range(5)}
    return bdd.restrict(point) is BDDONE

def statement_A(Prime, Even, RR2_star):
    """Evaluates StatementA: ∀u. (PRIME(u) → ∃v. (EVEN(v) ∧ RR2star(u, v)))
    Returns True if every prime node can reach an even node in a positive even number of steps."""
    Even_y = BDDZERO
    for i in range(0, 32, 2):
        Even_y = Even_y | get_minterm(i, y)
    inner = (Even_y & RR2_star).smoothing(frozenset(y))
    implication = ~Prime | inner
    result = ~((~implication).smoothing(frozenset(x)))
    return result is BDDONE

# Build all BDDs
RR = build_R()
Even = build_Even()
Prime = build_Prime()
RR2 = build_RR2(RR)
RR2_star = build_RR2_star(RR2)