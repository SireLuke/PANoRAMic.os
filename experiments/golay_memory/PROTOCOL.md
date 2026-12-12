# Step 4 · Protected verification

Frozen before Step 4 execution. Synthetic retrieval only. Step 3 results are known.
The supplied bundle SHA-256 is a8c31a83f543a8e57e872a4017dd3d2577625b5035e913ba4ae73d32c4bb5925.
The two Step 3 Python sources are byte exact. The results omit the host's first
service invocation line. A local replay reproduced the remaining stdout exactly.
The checked decoder's "exact" means within radius three of some codeword.

Use the same systematic generator, synthetic fact pattern, first 64 SHA-256
bits, requested-address independent checksum and fetched-record traveling
checksum. Reject missing records, decode failures, invalid padding, or any
required digest mismatch. Recompute the digest over the actual fetched bytes.
Score success only for correct address AND original bytes. Record failures by
reason and silent wrong returns as integer counts. Preserve B's high-copy tie rule.

| Method | Address | Independent | Traveling | Total metadata bits |
|---|---|---|---|---|
| A | raw 12 | 64 | 0 | 76 |
| B | duplicate 24 | 64 | 0 | 88 |
| C | G24 | 0 | 64 | 88 |
| D | G24 | 64 | 0 | 88 |
| E | G24 | 64 | 64 | 152 |
| F | G24 | 144 | 0 | 168 |
| G | G24 | 144 | 64 | 232 |

F/G encode six 12-bit slices of the little-endian checksum with eight zero
padding bits in the last slice. Charge every stored bit including padding.
Payload bytes, implementation tables, and infrastructure are outside metadata.

## Design

Keep Step 3's 256-address prefix and add a full 4096-address store. For
each size, use 1000 seeded trials per cell, k=0..7, seed 20261211. Pair
requests and applicable masks across methods. Report A both in the shared
24-bit window (high 12 ignored) and with flips confined to its 12 stored bits.
Report these two exposures separately. Random flips use distinct positions.
Bursts wrap. Keep the original Step 3 run separately as a replay control.

Test address random and burst, independent checksum alone (uniform over
all stored verification bits, and a burst within one 24-bit block for F/G),
traveling checksum alone, payload alone, address plus independent (the
historical verify-path pattern), address plus payload plus independent, and
a correlated burst across all available paths with a shared start. Use k
flips per affected field. Absent fields take no damage. Include a separate
coherent substitution of the address and its expected tag by another valid
record to expose the limit of the independence premise.

## Checks

Enumerate all address error masks through weight seven via linear syndromes.
Check distance eight, unique radius-three leaders, radius-four rejection,
and cross-check the optimized decoder with the supplied reference. For a
correct address and intact payload, recovery of the protected expected tag
under uniform errors has probability [x^k](1+24x+276x²+2024x³)^6 / C(144,k)
with padding enforced. Compare to observations. Four flips in one block must
reject. No empirical zero establishes general immunity. Preserve seeds,
scripts, counts, checksums and deviations. Lean covers the coding guarantee
separately from end-to-end system assumptions.
