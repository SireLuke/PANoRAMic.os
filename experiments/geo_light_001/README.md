# GEO-LIGHT-001 — E8 three-plane rotational control

Concept/direction: maintainer. Construction: Val (ChatGPT). Local computed result; independent audit not supplied for this phase. Reproduce: python verify.py > replay.json; diff -u results.json replay.json.

- Literal E=mc*pi^3 is dimensionally momentum, not energy. Adding a velocity and fitting it to recover mc^2 is a reparameterization, not a derivation.
- Three independent flat angular planes are an explicitly selected model, not SO(3) or a physical light model. Half-turn quotient gives pi^3.
- In the standard scaled E8 realization the three disjoint coordinate-plane quarter-turns preserve the root set iff their sum is even: 32/64, versus 64/64 for D8. The eight half-turns form a subgroup. Full stabilizer within the chosen torus is discrete quarter-turns: the remaining two coordinates are fixed, and a D8 root with one nonzero fixed coordinate and one in a selected plane forces its rotated component to remain a signed coordinate axis. Thus the flat quotient volume is (2*pi)^3/32=pi^3/4, conditional on this angular measure.
- Fourier selection: all three coordinates are 0 mod 4 or all three are 2 mod 4. 2197 modes tested, 91 invariant, eight shortest nonconstant modes with squared norm 12. This is a symmetry-compatible harmonic, not electromagnetic propagation.

No physical prediction, novelty or certification. The later Leech coordinate-pairing stabilizer counts mentioned in chat are not included as verified findings because no corresponding runner is present in this bundle. GEO-LIGHT-002 is a separate, audited minimal-shell coupling experiment.
