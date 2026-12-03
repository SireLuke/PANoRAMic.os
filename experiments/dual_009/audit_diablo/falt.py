#!/usr/bin/env python3
"""Sensitivity of the quotient classes to the definition of F (spec dependency).
F  (filed)       = span of individual root parity functionals that lie in K
F' (alternative) = (span of ALL root parity functionals) ∩ K
Only F is the filed definition; F' is run to show how much the quotient claims lean on that choice."""
import random, sys
from collections import Counter
from eval_audit import Eval

E = Eval("coord")
print("dim of full functional span S (mask independent):", E.rS)
random.seed(11)
masks = list(range(256)) + [random.getrandbits(18) for _ in range(int(sys.argv[1]))]
differ = Counter(); same = 0; tot = Counter()
for m in masks:
    lab, lab2 = E.label(m, alt=True)
    tot[lab] += 1
    if lab == lab2: same += 1
    else: differ[(lab, lab2)] += 1
print(f"{len(masks)} masks: F == F' labels on {same}, differ on {len(masks) - same}")
for (a, b), n in sorted(differ.items(), key=lambda x: -x[1]):
    print(f"  filed {a}   ->  alt {b}   x{n}")
