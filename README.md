# BDD Graph Reachability

A Python program that uses **Binary Decision Diagrams (BDDs)** to determine whether every prime-numbered node in a 32-node directed graph can reach an even-numbered node in a positive even number of steps.

---

## Background

### What is a BDD?

A Binary Decision Diagram is a data structure for efficiently representing and manipulating Boolean functions. Instead of enumerating all elements of a set explicitly, a BDD encodes the set as a Boolean function over bit variables. For example, a 32-node graph only needs 5 Boolean variables per node (since 2⁵ = 32), so a relation like a set of edges can be represented as a Boolean function over 10 variables.

BDDs support efficient operations like AND, OR, NOT, composition, and existential quantification (smoothing) — making them well suited for symbolic graph algorithms that would be expensive or impossible to do explicitly on large graphs.

### Why BDDs for graph reachability?

Traditional graph search (DFS, BFS) visits nodes one at a time. BDDs let you reason about entire sets of nodes and edges simultaneously using Boolean algebra. Operations like computing the set of all nodes reachable in two steps, or checking a universally quantified statement over all nodes, reduce to BDD manipulations rather than explicit traversal.

---

## The Graph

The graph **G** has 32 nodes (0–31). There is a directed edge from node `i` to node `j` if:

```
(i + 3) % 32 == j   or   (i + 8) % 32 == j
```

Every node has exactly two outgoing edges.

### Special Node Sets

- **[even]** — `{0, 2, 4, 6, ..., 30}`
- **[prime]** — `{3, 5, 7, 11, 13, 17, 19, 23, 29, 31}`

---

## The Question (StatementA)

> For each node `u` in [prime], is there a node `v` in [even] such that `u` can reach `v` in a positive even number of steps?

Formally:

```
∀u. (PRIME(u) → ∃v. (EVEN(v) ∧ RR2star(u, v)))
```

**Answer: True**

---

## Algorithm

### Step 1 — Variable Encoding
Each node is encoded using 5 Boolean variables (`x[0]..x[4]` for source, `y[0]..y[4]` for destination, `z[0]..z[4]` for intermediate nodes during composition).

### Step 2 — Build Base BDDs
- **R** — encodes all edges as a Boolean function over x and y variables
- **EVEN** — encodes all even nodes as a Boolean function over x variables
- **PRIME** — encodes all prime nodes as a Boolean function over x variables

### Step 3 — Compute R∘R (two-step reachability)
The composition R∘R is computed by:
1. Substituting `y → z` in R to get R(x, z)
2. Substituting `x → z` in R to get R(z, y)
3. ANDing them: R(x,z) ∧ R(z,y)
4. Existentially quantifying out z using `smoothing()` — giving all pairs reachable in exactly 2 steps

### Step 4 — Transitive Closure of R∘R
Repeatedly compose R∘R with itself and OR in new paths until a fixed point is reached. The result `RR2star` encodes all pairs reachable in any positive even number of steps.

### Step 5 — Evaluate StatementA
Using BDD operations:
- `∃v` is implemented via `smoothing()` over y variables
- `∀u` is rewritten as `¬∃u.¬(...)` — smooth over x then negate
- The result is a BDD with no free variables, evaluating to True or False

---

## Installation

```bash
git clone https://github.com/iykeodum/BDD-Graph-Reachability.git
cd BDD-Graph-Reachability
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Expected output:

```
Test Statements:


RR(27,3): True
RR(16,20): False
EVEN(14): True
EVEN(13): False
PRIME(7): True
PRIME(2): False
RR2(27,6): True
RR2(27,9): False
StatementA: True
```

---

## Dependencies

- Python 3.x
- [pyEDA](https://pyeda.readthedocs.io/en/latest/) — Python Electronic Design Automation library providing BDD support