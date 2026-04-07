from pyeda.inter import * 
from pyeda.boolalg.bdd import BDDONE, BDDZERO # BDD constants one/zero

# Step 0 - 
x = [bddvar('x', i) for i in range(5)]
y = [bddvar('y', i) for i in range(5)]
z = [bddvar("z", i) for i in range(5)]
    
# returns the minterm in a node
def get_minterm(n, variables):
    term = BDDONE
    
    for i in range(5):
        if (n >> i) & 1:
            term = term & variables[i]
        else:
            term = term & ~variables[i]
        
    return term

# builds the one step reachability set
def build_R():
    R = BDDZERO
    
    for i in range(32):
        j1 = (i + 3) % 32
        j2 = (i + 8) % 32
        
        R = R | (get_minterm(i, x) & get_minterm(j1, y))
        R = R | (get_minterm(i, x) & get_minterm(j2, y))
        
    return R

RR = build_R()

# checks the reachability set 
def check_R(i, j):
    point = {x[k]: (i >> k) & 1 for k in range(5)}
    point.update({y[k]: (j >> k) & 1 for k in range(5)})
    return RR.restrict(point) is BDDONE

print(check_R(27, 3))   # expect True  -> (27+8)%32 = 3 ✓
print(check_R(16, 20))  # expect False

def build_Even():
    Even = BDDZERO
    
    for even in range(0, 32, 2):
        Even =  Even | get_minterm(even, x)
    
    return Even

Even = build_Even()

def build_Prime():
    Prime = BDDZERO
    
    primes = {3, 5, 7, 11, 13, 17, 19, 23, 29, 31}
    
    for prime in primes:
         Prime = Prime | get_minterm(prime, x)
    
    return Prime


Prime = build_Prime()

def node_check(bdd, i):
    point = {x[k] : (i >> k) & 1 for k in range(5)}
    return bdd.restrict(point) is BDDONE


print(check_R(27, 3))    # True
print(check_R(16, 20))   # False
print(node_check(Even, 14))  # True
print(node_check(Even, 13))  # False
print(node_check(Prime, 7))  # True
print(node_check(Prime, 2))  # False

# Step 3.2 - build the 2 step reachability set
def build_RR2():
    
    R_xz = RR.compose({y[k] : z[k] for k in range(5)})
    R_yz = RR.compose({x[k] : z[k] for k in range(5)})
    
    R_union =  R_xz & R_yz
    
    RR2 = R_union.smoothing(frozenset(z))
    
    return RR2

RR2 = build_RR2()

def edge_check(bdd, i, j):
    point = {x[k]: (i >> k) & 1 for k in range(5)}
    point.update({y[k]: (j >> k) & 1 for k in range(5)})
    return bdd.restrict(point) is BDDONE

# Verify test cases
print(edge_check(RR2, 27, 6))   # True
print(edge_check(RR2, 27, 9))   # False

def build_RR2_star():
    RR2_star = RR2
    
    while True:
        R_xz = RR2_star.compose({y[k]: z[k] for k in range(5)})
        R_zy = RR2.compose({x[k]: z[k] for k in range(5)})
        
        new_paths = R_xz & R_zy
        new_paths = new_paths.smoothing(frozenset(z))
        
        next_RR2_star = RR2_star | new_paths
        
        if next_RR2_star.equivalent(RR2_star):
            break
        
        RR2_star = next_RR2_star
        
        return RR2_star
    
RR2star = build_RR2_star()


def statement_A():
    Even_y = BDDZERO
    
    for i in range(0, 32, 2):
        Even_y = Even_y | get_minterm(i, y)
        
        inner = (Even_y & RR2star).smoothing(frozenset(y))
    
   
    implication = ~Prime | inner
    
    
    statement_A = (~implication).smoothing(frozenset(x))
    statement_A = ~statement_A
    
    return statement_A is BDDONE

print("StatementA:", statement_A())