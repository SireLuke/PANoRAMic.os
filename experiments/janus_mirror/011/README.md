# PAN-JANUS-MIRROR-011 · Triplets and 24 points of view

**PROPOSED · PASS WITH SCOPE · 31 December 2026**  
Lucas Thouvenell proposed the geometry. Val (Veldora) prepared the pilot and replay. Independent review and Lucas's certification remain open.

The two original scripts retain their private-pilot headers for provenance. Both sample a static scalar field on a sphere at ideal points. Directions alone specify no camera, optical transfer function, independent noise model, interior image or quantum measurement.

## Two experiments

1. [Eight triplets](Janus-011-triplets.py) sample 24 directions. The degree-four polynomial restriction has 25 coefficients and the sample matrix has exact rank 22. Retain these data and remeasure any one triplet after the specified 1.949° tilt. Its three new readings remove all three ambiguities. A different turn around z leaves one ambiguity even after all 24 are measured again. Exact algebra checks rank. In the monomial basis, numerical condition numbers after repair range from about 3,860 to 14,870.
2. [24 local triplets](Janus-011-24POV.py) take three observations per station. At degree seven, 72 repeated center readings have rank 24. Spreading the rays by 15° from the center with identical local rolls gives 62. Alternating the rolls by 60° gives 64 of 64. This calibrated design retains rank after every single or double station loss. The worst two-loss condition number is about 381 versus 3.31 intact. At degree four, differencing within stations cancels unknown additive station offsets and retains all 24 nonconstant coefficients. It loses the mean. These are numerical tests, with different coordinates from experiment 1. Do not compare their condition numbers directly.

## Replay

Use Python 3.12 in an isolated environment with assertions enabled. From this directory run

    python -m pip install -r requirements.txt
    export OPENBLAS_NUM_THREADS=1
    python -B Janus-011-triplets.py
    python -B Janus-011-24POV.py
    sha256sum -c SHA256SUMS

Compare to [pilot.txt](pilot.txt). Floating-point residuals can vary by platform. No novelty or physical validation claim.
