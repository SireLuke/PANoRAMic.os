# GEO-LIGHT-003-R1 — repaired signed-coordinate census and rank-four closure

Direction: maintainer (Lucas). Construction/repair: Val. Griess transitivity and exact rank-four route: Gobiru. Independent audit and original defect discovery: Cosmo (Ciel), relayed by maintainer 2026-12-15. No human certification or sign-off asserted.

**Original extended census: FAIL, preserved in historical/. R1: independent reported PASS, zero defects.** The original code used a residue-only shortcut for signed odd-coordinate shifts, with no explicit norm check of the represented vector. Correct population counts did not certify correct vector sets. R1 generates disjoint absolute magnitude masks and actual signs, computing squared norm and membership before assigning a shell. For odd vectors with magnitude-3 mask M3 and Golay word w, the negative mask is w XOR M3. Magnitude-5 mask M5 is disjoint. Five accepted families (|M3|, |M5|): (1,0),(3,0),(5,0),(0,1),(2,1). Baseline scaled norm 24; each 3 costs 8, each 5 costs 24. Even patterns exhaust the cap 64 using Golay support and magnitude upgrades. Duplicate magnitude patterns rejected; Gray-code signs and odd XOR assignment injective. Every candidate compares coordinate membership to packed basis membership; 6,693 samples expand full integer coordinates and products. Actual norm selects shell. Assertions required.

Reproduce from this directory (x86-64 BMI2/POPCNT, C++17, Python 3, SymPy):
```sh
g++ -O3 -mbmi2 -mpopcnt -std=c++17 census_fixed.cpp -o census_fixed
./census_fixed > replay.json
cmp results.json replay.json
python crosscheck.py > crosscheck_replay.json
cmp crosscheck.json crosscheck_replay.json
sha256sum -c SHA256SUMS
```

669,317,904 candidates; 254,314,224 rejected; 415,003,680 accepted. Norms 4,6,8: 196560, 16773120, 398034000. All 2^24 binary residues classified with populations 1, 98280, 8386560, 8292375 and short-shell multiplicities 1,2,2,48. Origin handled separately. See AUDIT.md for independent scope, PROOF.md for the all-shell theorem and rank certificate. The theorem does not depend on the repaired census.

The five R1 executable/data files and two historical files are exact Git-blob matches to the local evidence. The historical runner is retained as a failed certificate, not a supported executable; its basis is the identical ../basis.h. The complete original local archive (including original README and manifest) remains separate, SHA-256 30e466497d0d53c44a69a95454c6a843808196ff07e0991478d4bf7c05c16b03; full repair bundle SHA-256 85665f7e4029116f4bb1baeb7e2a3b005b7d2259e4af760398ff75eb809b1ded. This filing does not include the ZIP binaries. See ORIGINAL-MANIFEST.txt for original R1 provenance. No full theta numerical evaluation, new physics, novelty or quantum speedup. Independent Siegel comparison and VERA-KIWIX-FOLD-001 separate.
