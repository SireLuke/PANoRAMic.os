# Observer's Anchor · Test design

Lucas and Cosmo's proposals motivate the comparison. Val recorded these exploratory choices before running the 018 census and channel comparisons. This is not an independent preregistration.

- Select the first two upward returns after t=0.300 of each of three 017 fields, ω=0.90,0.94,0.98. Use the 2,000 grid for the main experiment. Test all three initial radii and check refinements separately. Each event has a known identity. The decoder is not given the source timestamps.
- Compare global affine alignment to recursively relaying pairwise calibrations. Enumerate losses of six timestamps on three clocks. Add four clocks, one shared event per pair, comparing equally spaced, perturbed and field schedules.
- Vary relative rates over epochs, inject loss, extra path lags and common timing errors. Test a varying transit time and a silent control. Distinguish the clock at emission from receiver time.
- Extra experiment. Test whether two uncalibrated paths receiving the same events can measure each other's nonlinear distortion when one path alone cannot. Require a counterexample with shared drift and test noise sensitivity. Synthetic communication only. The fixed spacetime does not generate any outward reports.
