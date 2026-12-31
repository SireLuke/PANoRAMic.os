# Which combinations lose information?

This note gives lower bounds on missing dimensions. The numerical censuses test whether those bounds account for all failures of the specified designs. We developed the rule using the 011 exceptions. The cubic test then exposed six additional cases.

## A · The count behind the mirror

Use the real scalar field on the unit sphere through harmonic degree L, modulo constants. This is the space of polynomial restrictions through degree L modulo constants. A station measures three values with a free shared offset. Only their two contrasts are usable. Reordering the three rays changes the coordinates of the contrasts but preserves their information.

For any plane reflection through the origin, choose w normal to the plane and u,v in it. Replace w² by 1−u²−v². Every field has a representative P(u,v)+wQ(u,v) with degrees at most L and L−1. Uniqueness follows by comparing the two signs of w over the open disk. Hence the dimensions even and odd under reflection are

    E = (L+1)(L+2)/2 − 1 = L(L+3)/2
    O = L(L+1)/2.

For m disjoint pairs of reflected stations, including their ray sets, two contrasts on one side determine those of its partner on the even subspace. On the odd subspace they also determine them, with a sign change. The kernel thus contains even and odd subspaces of dimensions at least max(0,E−2m) and max(0,O−2m). They add directly. This is a necessary obstruction. Absence of this obstruction alone does not prove uniqueness.

At degree four, six pairs give at most 12 constraints on 14 even unknowns. At degree three, four pairs give at most 8 on 9. The paired layouts lose at least two and one dimensions respectively, even before any signal values are known.

## B · Applying it to the actual triplets

Use the exact numbering in [011](../011/Janus-011-24POV.py). Site 3i+j has octant i written in three bits x,y,z, with 1 meaning positive, and dominant axis j = 0,1,2. Initial roll is 60° times the parity of the **site number**. Each triplet has azimuths separated by 120° in the local east/north frame.

Reflect by swapping x and y, optionally negating both after the swap. These two maps preserve vertical coordinates, reverse east and preserve north in the transported frame. Hence a ray angle φ maps to 180°−φ. Modulo 120° this exchanges the two allowed rolls. The octant z bit stays fixed and the dominant X/Y index flips, so the station parity flips too. Z-dominant stations keep their parity and fail this ray test.

Each mirror gives eight disjoint pairs covering all 16 lateral sites. Choose six pairs under either mirror. Each gives 28 choices. The overlap consists of sets closed under both maps. Their composition flips both x and y, partitioning the eight X centers into four two-element sets. Choose three such sets, giving four duplicates. Thus 28 + 28 − 4 = **52**. At degree three with four pairs the same count gives 70 + 70 − 6 = **134**.

Within the 48 signed coordinate permutations, four preserve the complete 24-station triplet layout. They divide the 52 exceptions into 14 orbits (twelve size 4 and two size 2). Sixteen preserve the exception list as a set, giving nine orbits (five size 4 and four size 8). A permutation of failure labels need not preserve the apparatus. A reflection need only preserve the selected subset for the counting argument.

### Census and falsification

The 52 predicted sets equal the 011 numerical exception list from 2,704,156 twelve-station sets. This is a retrospective explanation. For a separate degree-three check, the rule flagged 134 of 735,471 eight-station sets. Each had rank 14 of 15. The scan found **140** rank-14 sets and 735,331 rank-15 sets at absolute threshold 1e−9. The smallest passing last singular value was about 8.44e−5. The original rule missed six cases. This test used a different degree on the same geometry and was exploratory.

## Six further cubic witnesses found after the scan

**Four coordinate slices.** Pick a coordinate t equal to x or y. Select all eight non-t-dominant stations with one fixed sign of t, so the centers have the same coordinate c. For ring radius r define

    q = (t − c cos r)/(sin r √(1−c²)).

On one station's rays, q equals the cosine of an angle progressing in steps of 120°. Therefore 4q³−3q is constant within that station by the triple-angle identity. This nonconstant cubic is invisible to every contrast on the slice. It can have different values at different stations.

**Two crossed planes.** For X-dominant centers require a fixed sign of xy, and for Y-dominant centers require the opposite sign. The two choices give two eight-site sets. Horizontal projections lie on perpendicular lines since the X-center projection is proportional to (1+√2,±1) and the Y-center projection to (1,∓(1+√2)). Choose horizontal coordinates u,v along those lines. The three independent functions z, z³, uv have a nonzero linear combination with zero contrasts on one triplet, by dimension alone.

To see why this combination works at all eight sites, rotate by 90° around z and reverse z. This swaps the dominant axis and flips the z bit, preserving site parity. It sends east to east and north to minus north in the new frame, preserving each allowed roll modulo 120°. A half-turn about the u axis preserves the dominant axis on this set and flips the z bit. It reverses both local basis directions, adding 180° and switching rolls as required. Together these operations act transitively on the eight sites. Each operation negates all three functions, so within-triplet constancy propagates to the whole set.

The six constructions are disjoint from the 134 previous cases. [witnesses.py](witnesses.py) checks them also at 10° and 20° radii. Completeness of the list at 15° relies on the numerical census. No rank claim is made for arbitrary point clouds, continuous sensors or other harmonics.
