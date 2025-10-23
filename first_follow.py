# --------------------------------------------
# FIRST and FOLLOW Set Calculation in Python
# --------------------------------------------

EPS = 'ε'  # Epsilon (empty string)

# Dictionary to store grammar rules
g = {}

# ----------- Input Grammar -----------
print("Enter grammar (blank line to end):")
# Example Input:
# E -> T E'
# E' -> + T E' | ε
# T -> F T'
# T' -> * F T' | ε
# F -> ( E ) | id
# (Press Enter twice to end input)
while True:
    line = input().strip()
    if not line:
        break
    A, rhs = line.split("->")
    g[A.strip()] = [r.strip().split() for r in rhs.split('|')]

# ----------- Initialize Sets -----------
nts = list(g.keys())                     # Non-terminals
FIRST = {nt: set() for nt in nts}        # FIRST sets
FOLLOW = {nt: set() for nt in nts}       # FOLLOW sets
FOLLOW[nts[0]].add('$')                  # $ for start symbol

# ----------- Helper Function: FIRST(Symbol) -----------
def first(sym):
    if sym == EPS:
        return {EPS}
    if sym not in g:
        return {sym}  # Terminal
    return FIRST[sym]

# ----------- FIRST Set Calculation -----------
changed = True
while changed:
    changed = False
    for A in nts:
        for p in g[A]:
            tmp, eps = set(), True
            for x in p:
                tmp |= first(x) - {EPS}
                if EPS not in first(x):
                    eps = False
                    break
            if eps:
                tmp.add(EPS)
            if not tmp.issubset(FIRST[A]):
                FIRST[A] |= tmp
                changed = True

# ----------- Helper Function: FIRST(Sequence) -----------
def first_seq(seq):
    out = set()
    for x in seq:
        f = first(x)
        out |= f - {EPS}
        if EPS not in f:
            break
    else:
        out.add(EPS)
    return out

# ----------- FOLLOW Set Calculation -----------
changed = True
while changed:
    changed = False
    for A in nts:
        for p in g[A]:
            for i, B in enumerate(p):
                if B not in g:
                    continue
                beta = p[i + 1:]
                fb = first_seq(beta)
                before = len(FOLLOW[B])
                FOLLOW[B] |= fb - {EPS}
                if EPS in fb or not beta:
                    FOLLOW[B] |= FOLLOW[A]
                if len(FOLLOW[B]) > before:
                    changed = True

# ----------- Output Result -----------
print("\n---- RESULT ----")
for A in nts:
    print(f"{A} -> {' | '.join(' '.join(x) for x in g[A])}")
    print(f"FIRST({A})  = {{ {', '.join(sorted(FIRST[A]))} }}")
    print(f"FOLLOW({A}) = {{ {', '.join(sorted(FOLLOW[A]))} }}\n")
