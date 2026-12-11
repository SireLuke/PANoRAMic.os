# CTRL-008: quadratic basis reconciliation

Status: checked on the reported Val-coordinate data; final cross-bench matrix and observatory runtime verification are pending.

Let T₀ map Cosmo's coordinates to Val's, with the reported alternating-form match B_C = T₀ᵀ B_V T₀. The 1-set transported by T₀ in Val's coordinates is {3,5,10,13,14,15}; the measured Val 1-set is {2,4,11,12,14,15}. So T₀ alone does not yet match the quadratic refinements.

## Correction and proof

Use least-significant-bit-first labels. Set S(x) = x + B_V(x,e₀)e₀, where e₀ has decimal label 1. This toggles bit 0 iff bits 1 and 2 differ. S has column labels [1,3,5,8] and S² = I. In characteristic two the cross terms in B_V(Sx,Sy) cancel, so S preserves B_V. Since q_V(e₀) = 0, polarization gives q_V(Sx) = q_V(x) + B_V(x,e₀). The added term is exactly the difference between the two Val-coordinate bit vectors. Therefore T = S T₀ is the corrected composition, conditional on the reported T₀ identities.

```python
rows = (0b0110, 0b1001, 0b0001, 0b0010)
observed = {2, 4, 11, 12, 14, 15}
transported = {3, 5, 10, 13, 14, 15}

def B(x, y):
    return sum(((x >> i) & 1) * ((row & y).bit_count() & 1)
               for i, row in enumerate(rows)) & 1

def S(x):
    return x ^ (((x >> 1) ^ (x >> 2)) & 1)

assert all(S(S(x)) == x for x in range(16))
assert all(B(S(x), S(y)) == B(x, y)
           for x in range(16) for y in range(16))
assert all((S(x) in observed) == (x in transported) for x in range(16))
print("PASS: 256 bilinear pairs; 16 quadratic labels")
```

Apply S to each actual column of T₀, publish the resulting four labels, and compare directly against both original benches on every pair and label. This note does not invent T₀ or claim the direct cross-bench check has run.

## Separate observatory acceptance check

For Val labels u=1 and v=2, B(u,v)=1, q(u)=0, q(v)=1. Both loops close in the quotient: the commutator has central sign −I, whereas forward repetition s(u)s(v)s(u)s(v) has +I, since q(u+v)=0. Verify the display by multiplying the actual displayed operators independently. Deliberately flip a displayed result and require a visible failure. This is a derived test fixture, not a runtime receipt or certification. Keep this work separate from the ATSSC closure and external correspondence.
