# COV-001 localized kernel transport

This audit uses the collective flip of representatives 2 through 45 in
the v2 zero-based order. The original packed basis of record is identified
in [#243](https://github.com/SireLuke/PANoRAMic.os/pull/243). The original
nullity 24 is taken from the filed rank work in
[#208](https://github.com/SireLuke/PANoRAMic.os/pull/208) and
[#210](https://github.com/SireLuke/PANoRAMic.os/pull/210). The flipped
nullity 24 is taken from the full PLUQ rank in
[#251](https://github.com/SireLuke/PANoRAMic.os/pull/251). This run verified
the rank and every direct residual of the 24 wave lanes filed in
[#252](https://github.com/SireLuke/PANoRAMic.os/pull/252). The two previously
filed nullity bounds supply completeness. This run did no ambient elimination.

## Regions and exact results

Let F be 2 through 45, in that order, and O its ascending complement.
M[i,j] is 1 iff the absolute unflipped dot product on F[i],O[j] is 16.
The only nonzero blocks of E are M and its transpose in the F,O ordering.
M is 44 by 98,236, has 200,552 ones and GF(2) rank 44. The row support
of E is all 44 of F and the 63,804 indices of O with a nonzero column
of M. Its size is 63,848, leaving 34,432 coordinates to test.

| S | Size | Restricted X rank | Restricted Y rank | Concatenation rank |
| --- | ---: | ---: | ---: | ---: |
| Flipped rows F | 44 | 24 | 24 | 48 |
| Full coordinate-0 star, indices 0 through 45 | 46 | 22 | 24 | 46 |
| Actual nonzero rows of E | 63,848 | ≤22 | 22 | ≥22 |

Neither small region admits invertible transport. In both cases the
projected column spans intersect trivially. The full-star case includes
two original directions that project to zero. The rank excess of the
concatenation over each individual rank measures unmatched projected
dimensions, with no implied count of additional sites. The actual-E
case remains unresolved. Both checked original columns are supported
inside actual E, giving the upper bound of 22. An all-coordinate region
would give rank 0 and an arbitrary invertible map, a vacuous localization result.

The small-region certificate does not require the original 24 columns.
Write W = B[:,S] and q = rank([W | EY]) - rank(W). Direct verification
of B'Y = 0 gives BY = EY. A wave vector has a matching original
restriction iff its B image lies in im(W), since the difference must
be supported on S. Thus the intersection dimension is
rank(Y restricted to the complement) - q. Rank-nullity on W gives
rank(X restricted to the complement) = 24 - |S| + rank(W).
In both small regions rank(W) = 44 and rank([W | EY]) = 68.
The B columns in W come directly from the original dot rule.

For equal column counts, an invertible A exists exactly when the
restricted column spaces agree. Equivalently, the two individual
ranks and the concatenation rank agree. This includes common rank
below 24. The small solver extends the forced isomorphism on the
paired row spans of Y and X to a map on all coefficient rows and
checks A and its correction explicitly.

## Incidence and P15

The report gives every outside-column weight by family. For the 2,048
family-C representatives with special coordinate 0, projecting
the incidence column to the negative partner in each of the 22 flip
pairs gives exactly the punctured Golay word. Partitioning these words
by bit 1 gives two 1,024-word cosets with the same 10-dimensional
direction code, the Golay code shortened at coordinates 0 and 1.
Both set equalities and both affine translations were checked against
a polynomial enumeration. The report records this incidence check
without claiming full reconciliation to Cosmo's P13/P14 artifacts.

Symmetry predicts rank zero for H = Y^T E X. Cosmo reported 0/576
nonzero via the full cut route. This run reconstructed original
columns 0 and 1 (e_1 and the star minus e_1), and directly checked B
annihilates both in the pinned order. For these two columns, the cut
and direct flipped-dot routes agree at all 196,560 syndrome bits
and each gives 0/48 nonzero pairings. The full original basis bytes
and the completed full independent direct-route result were unavailable.
The full P15 closeout and the actual-E transport witness therefore
remain open.

## Rerun and artifact conventions

From the repository root, using NumPy:

```sh
python experiments/leech24_cov_001/localized_transport.py /path/to/leech_T.npz \
  experiments/leech24_cov_001/wave.lanes.b64 --direct --out /new/audit-directory
python -m unittest discover -s experiments/leech24_cov_001 -p 'test_localized_transport.py'
```

Use the v2 generator in an isolated copy of its directory to regenerate
the ordered transversal. Supply the untouched `--original /path/to/kernel_basis.npz`
to check the full original hash and run all 24 columns. Expected packed
basis SHA-256 `f48534eebd2eaeeeabb314c8bc849d5bbc54c4e18d789bb943b799713cb079ab`.
The published NPZ-container hash is
`4f9dc94a4896c146a3eedfb6c3c164409c3b55717ce354b170bf023c591f9754`.
Members of S are ascending little-endian uint32 indices. M is packed
little bit first across columns with padding at each row end.
Syndromes and corrections are little-endian uint32 lanes in ambient
order. Pairings are 24 little-endian uint32 lanes indexed by wave
column. When the full X input yields a witness, the report includes
A by rows, the per-column correction weights and the correction hash.
With direct products enabled the runner separately computes B' times
the correction and B' times the corrected representative.

The attached snapshot gives the hashes in the above conventions.
The original streamed matrix hash uses big-bit-first rows with no
padding. The flipped streamed matrix hash uses little-bit-first rows
with no padding and matches the matrix of record in #251/#252.
