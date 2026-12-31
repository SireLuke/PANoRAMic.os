# Exterior timing · copies versus different paths

The source is a hypothetical exterior flash at r = 4 horizon radii in direction (1,2,3)/√14. Observers are static at r = 50 in the 24 × 3 directions from 011. We trace one angular sense for each of 72 endpoints at separations θ + 2πk for k = 0,1,2,3. These are 288 synthetic rays. They include no emission from the interior pulse. We omit other paths, brightness, plasma, absorption, spin and instrument response.

For a Schwarzschild null ray let b be the impact parameter and u = 1/r. In horizon units

    (du/dφ)² = 1/b² − u² + u³
    |dt/dφ| = 1/[b u²(1−u)].

Here t is exterior Schwarzschild coordinate time. It differs from the infall chart by a radius-dependent shift that cancels in arrival differences at fixed endpoints. A static observer converts differences to proper time by multiplying by √(1−1/50).

[paths.py](paths.py) solves the angular integral for b on the monotone branch or the turning point p in reciprocal radius on the scattered branch. The substitution u = p−s² removes the turning singularity. Gauss–Legendre orders 128 and 256 agree to about 6.4e−10 time units for these cases. The circular null orbit has u = 2/3 and critical b = 3√3/2. Each extra full winding approaches a delay of 2πb_crit ≈ 16.3242. At winding three, the increment spans 16.324197–16.324251. Winding here counts full turns along one family, not all photon subrings.

Assume a nominal measured b equal to the modeled central value and a half-width 0.001. The exact critical b lies outside this interval for all 72 first-winding rays and inside it for every second- and third-winding ray. This is an illustrative geometric tolerance. It is neither an EHT detection threshold nor a bound on visibility. See [paths.txt](paths.txt).

## Which observations add information?

For one endpoint, take nominal arrival readings yᵢ = tᵢ. Fit yᵢ = a + s tᵢ + eᵢ with unknown epoch a and positive time scale s. Assume geometry and winding labels known and allow each error independently in [−0.01,0.01]. One reading, even relayed 100 times, leaves s unbounded. Two distinct arrivals give rank two. Later paths add redundancy and extend the time span.

For the nominal data the feasible values of s satisfy |s−1| ≤ 0.02/(max tᵢ−min tᵢ). Indeed the intervals allowed for a overlap iff their centers span at most 0.02. [timing.py](timing.py) checks the endpoints and a violation just outside the interval. With two paths the worst half-width over 72 endpoints is 0.001153. With four it is 0.000400. See [timing.txt](timing.txt). These conditional bounds presume detectable and correctly matched arrivals. The calculation does not identify an actual black hole mass.

## Published scale comparison only

The [EHT 2019 M87* analysis](https://arxiv.org/abs/1906.11243) reports an angular gravitational radius of 3.8 ± 0.4 microarcseconds and a crescent diameter of 42 ± 3 microarcseconds. Multiplying the former central value by 6√3 gives a Schwarzschild critical-curve diameter of 39.49 microarcseconds. These are different observables and the inputs are related. This comparison checks scale only. We did not refit public visibilities, resolve actual subrings or independently validate the mass.

See [Gralla, Holz and Wald](https://arxiv.org/abs/1906.00873) on shadow and ring distinctions, [Johnson et al.](https://arxiv.org/abs/1907.04329) on subrings and [Hadar et al.](https://doi.org/10.1103/PhysRevD.103.104038) on correlated arrivals.
