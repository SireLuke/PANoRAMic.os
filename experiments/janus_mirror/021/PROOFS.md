# How many rounds protect the response?

[Main report](README.md) · [Nine rounds](nine.py) · [Ten rounds](ten.py) · [General construction](extension.py) · [Decoder](decode.py)

## Model and claim

There are 24 devices, 24 readout routes and 24 sites, indexed from 0. In each scheduled round t, permutations p and q assign one route and one site to every device. All devices share a controlled sign s in {−1,+1}. The ideal reading of device i is

    yᵢ = bₜ + Dᵢ + Lₚ₍ᵢ₎ + s S_q(i) + 1{i=0 and q(i)=0} (H + s X).

Here D and L are stable additive device and route terms. S is an ordinary site effect that reverses with the source. H is a persistent contact effect specific to device 0 at site 0. X is the extra reversing effect specific to that pairing. Each round has an arbitrary baseline bₜ. All coefficients are unrestricted real numbers. On every good round each raw reading has absolute error at most ε. Up to f entire rounds may contain arbitrary readings. The schedule and sign log remain correct. All choices are fixed before seeing outcomes.

The loss is absolute error in X. A radius R means there is a decoder whose error never exceeds R over the declared worlds. It does not mean every individual observation has that much ambiguity.

For 0≤f≤7, among these fixed schedules, the worst-case optimal radius is

| Total rounds | Best guaranteed radius |
|---:|---:|
| Below 6f+3 | Unbounded |
| Exactly 6f+3 | 5ε |
| At least 6f+4 | 4ε |

The finite distinction between 5ε and 4ε assumes ε>0. With exact good readings both vanish. The lower bounds and the 5ε design hold for all nonnegative f. The 4ε construction below uses 2f+2 distinct away layouts and up to 16 moving devices for this panel. The claim concerns X. The [rank results](README.md) for all 71 relative effects apply separately to the filed f=1 schedules.

## Two possible worlds

Any two explanations each using at most f bad rounds have at least T−2f common good rounds when T≥2f. Conversely, take two ideal data arrays that differ by at most 2ε per coordinate outside at most 2f exceptional rounds. Put the midpoint in every common good coordinate. Split the exceptions into two groups of at most f, showing the first world's readings on one group and the second's on the other. Each world can declare the opposite group bad. Thus no estimator can guarantee error below half their X difference. This comparison permits different bad-round locations in each explanation.

There are three visit types.

- P visits site 0 with device 0 and positive sign.
- J visits site 0 with device 0 and negative sign.
- A sends device 0 elsewhere. Either sign is allowed.

If one type occurs at most 2f times, remove those rounds in the two-world comparison. Without P, increase H and X together by the same amount. Without J, increase X and decrease H equally. Without A, increase X and decrease S₀ equally. Each change is invisible on all retained rounds. Thus each type needs at least 2f+1 visits, requiring at least 6f+3 total.

## Two sharp lower bounds

Use ε=1 and scale the coefficients for general ε. Unmentioned coefficients are zero. Negating the entire ideal world, including its baselines, produces its twin.

**Every schedule has radius at least 4.** Set S₀=−2 and X=4. In a round, the only nonzero contribution before the baseline is ±2 on the device at site 0. Set the baseline to minus half that contribution. Every reading has magnitude one. Both this world and its negative can report all zeros, even with no corrupted rounds.

**At minimum length the radius is at least 5.** A schedule with any finite guarantee at 6f+3 has exactly 2f+1 visits of each type. Remove all except one away visit, using the 2f exceptional rounds allowed in the comparison. In the retained away visit let k≠0 be the device at site 0 and let s be its round sign. Set

    X=5,  S₀=−4,  H=s,  Dₖ=2s.

For a joint visit of sign t, set the baseline to −s. The readings of devices 0 and k are t and s, and all the others read −s. For the retained away visit use baseline s. Device k reads −s, all others s. Thus both signs of this entire world can produce the same observations. If k is the conventionally zero device in software, subtract a constant from all D and absorb it in the baselines. [Checks for all 46 choices](nine.txt).

## Minimum length, radius 5

Use 2f+1 disjoint three-round groups. Within each, hold the readout route of every participating device fixed. Pick distinct devices 0,k,m and corresponding sites. In P and J assign them sites 0,k,m respectively. In the positive A visit assign sites m,0,k. The other assignments can be arbitrary permutations of the remaining sites. Evaluate

    2 X̂ = (P₀ − Pₘ) + (−J₀ + 2Jₖ − Jₘ) + (−2Aₖ + 2Aₘ).

Subscripts denote devices. Every round's weights sum to zero. Summed over rounds, the weights on each device and its fixed route also vanish. Opposite signs cancel the static contact H. Substitution cancels the ordinary site terms, leaving 2X. The absolute weight sum is 10 before dividing by two. Every intact group estimates X within 5ε. At least f+1 groups are intact. Take the median. Combined with the preceding lower bound this proves optimality at 6f+3.

## One more round, radius 4

Use 2f+1 joint reversal pairs and 2f+2 positive away visits. Each joint pair holds all assignments fixed while reversing the sign. In all away visits keep the route of each device fixed. For f=1 the four away layouts assign sites as follows.

| Away visit | Device 0 | Device 1 | Device 2 | Device 3 | Device 4 |
|---|---:|---:|---:|---:|---:|
| 0 | 4 | 0 | 1 | 2 | 3 |
| 1 | 4 | 1 | 0 | 3 | 2 |
| 2 | 4 | 2 | 3 | 0 | 1 |
| 3 | 4 | 3 | 2 | 1 | 0 |

Every pair of rows swaps site 0 with some other site h between the same two devices. For the general construction use 16 moving devices numbered 1 through 16. In away layout a give device 1+j the site whose four bits are the coordinatewise sums modulo two of j and a. Give device 0 site 16. The remaining devices stay at their own sites. In layouts a,b the devices 1+a and 1+b exchange site 0 and h equal to the bitwise exclusive-or of a and b. This uses at most 16 away visits for f≤7. [All 120 pairs checked](extension.txt).

Within each round let C mean the reading at site 0 minus the reading at site h, regardless of device. For a joint pair and two different away layouts,

    (C_P − C_J)/2 = S₀ − Sₕ + X,
    (C_A₁ + C_A₂)/2 = S₀ − Sₕ.

The first difference removes fixed device, route and contact effects. In the second sum the exchanged devices and their routes cancel. Subtraction estimates X using eight raw readings with coefficients ±1/2, giving error at most 4ε. Removing any 2f rounds leaves at least one joint pair and two away visits. The same four-round contrast therefore works on the common good rounds of any two explanations.

**Decoder.** For each candidate set of f omitted rounds, intersect all intervals estimate ±4ε from these four-round contrasts that avoid the set. Discard empty intersections. Each compatible truth lies in a surviving interval. Any two surviving intervals are contained in some common contrast interval because the union of their omissions has size at most 2f. Their combined span is thus at most 8ε. The midpoint of the extremes of all surviving intervals has error at most 4ε. For more rounds one may ignore extras. No surviving interval means the data violate at least one assumption. A surviving interval is an outer bound and need not give a full fit to every reading.

A plain vote over the 18 contrasts for f=1 is unsafe. One bad away visit contaminates nine of them. The [decoder](decode.py) retains the alternatives over omitted rounds instead. The bound can be attained on the all-zero record. Conditional on this model, no number of additional rounds reduces the worst case below 4ε without changing the measurement or error assumptions.
