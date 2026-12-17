# GRENINGER-001 — historical back-reflection geometry reconstruction

2026-12-17. Original method: Alden B. Greninger (1935), *A Back-Reflection Laue Method for determining Crystal Orientation*, Zeitschrift für Kristallographie 91, 424, DOI 10.1524/zkri.1935.91.1.424. Maintainer supplied a D=30 chart; computational reconstruction by Val. No priority claim over historical crystallography. Independent audit pending.

## Sources and provenance

- https://doi.org/10.1524/zkri.1935.91.1.424 — bibliographic identification; full primary text inaccessible in this run.
- https://www.eng.uc.edu/~beaucag/Classes/XRD/Labs/Lab4html/TextLaue.pdf — chapter 16, equations 16-1 to 16-3, figures 16-2 and 16-3; textual extraction inspected, web screenshot retrieval failed.
- https://www.xray.cz/xray/csca/kol2010/abst/hybler.htm — Jiří Hybler, *Laboratory for orienting single crystals*, figure 5, 30 mm calibration and discussion of practical ambiguity.
- Supplied one-page chart greninger.pdf, SHA-256 805fabb42de748cf708a60dd6a25c25e848142ab87e19e14b2ac8d3376818b0c, visibly D=30. PDF metadata credits Jiri Hybler, creation date 2000-04-05; consistent with later chart source, not proof of identical file or 1935 original. Raw PDF not republished (rights not established). Pixel registration and printed scale not validated.

## Derivation

Choose film coordinates x,y and incident unit direction +z; film lies at z=-D. Define signed chart angles gamma,delta with principal values in (-90,90) degrees, and p=tan(delta)/cos(gamma), q=tan(gamma). Then normal n=(p,q,-1)/sqrt(1+p²+q²). This is consistent with the textbook's tangent relations for the chart (signs explicit in our convention). Reflection u=k-2(k·n)n gives u=(2p,2q,p²+q²-1)/(1+p²+q²). The back-reflection domain is p²+q²<1; grazing rays do not intersect a finite film. Therefore x=2Dp/(1-p²-q²), y=2Dq/(1-p²-q²). Inversion p=x/(D+sqrt(D²+x²+y²)), q=y/(D+sqrt(D²+x²+y²)); gamma=atan(q), delta=atan(p cos(gamma)). The positive square root selects the back-facing normal convention, not a unique oriented physical plane. A film-view reversal requires explicit coordinate transformation.

The inverse is injective for finite film coordinates at known D within this domain, not full crystal orientation from one spot. Does not identify Miller indices, wavelengths, intensity, lattice constants or 8D/24D structure. Those need additional constraints. The code rejects a small numerical margin around grazing; this is a computational guard, not a physical exclusion.

## Evidence

Run node experiments/greninger_001/verify.cjs. Author-side deterministic synthetic tests: 25852 assertions; 6020 angle fixtures, four distances, angle and film roundtrip, independent vector reflection, scale, signed symmetry, axis and invalid-domain controls. Max angular residual 1.0658141036401503e-14 degrees; max film roundtrip 6.029155041345697e-14 mm; max reflection discrepancy 1.2587961951491169e-11 mm. These are numerical self-consistency tests, not experimental instrument accuracy. CI and independent audit pending.

Next: reconstruct grid lines at 2° intervals, register supplied chart with explicit pixel-to-mm calibration, test held-out intersections and protractor separately; verify with public indexed Laue examples and realistic noise. Geometry Observatory integration only after the calibration gate. Keep historical method, contemporary computational implementation and speculative PAN applications separate.
