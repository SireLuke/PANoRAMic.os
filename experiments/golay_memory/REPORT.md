# Step 4 · Protected verification

**F preserves retrieval through three address flips plus three independent-tag flips at 168 metadata bits.** G does the same at 232 bits when its traveling tag is intact. At each occupancy both returned the original bytes at the requested address in all 3,000 paired address-plus-tag trials for k=1,2,3. D and E flagged all 3,000 because their independent tag is unprotected. The guarantee follows from the per-block distance bound with intact payload and correct binding. It does not extend to coherent substitution.

For the tested fault model I would choose **F**. It protects the address and the independently supplied expected digest. G spends another 64 bits on a traveling digest. That extra comparison identified traveling-tag damage, but it also rejected otherwise correct reads when that tag alone was damaged. Neither method can reconstruct missing evidence of which record was intended. See the [frozen protocol and control table](PROTOCOL.md).

## Results

- **A and B.** On single random address flips, A in the shared 24-bit window succeeded 493/1,000 and 496/1,000 at 256 and 4,096 records. Confined to the stored 12 bits it succeeded zero times. B succeeded 507 and 504 times because it keeps the high copy on ties. A24 and B each have exact uniform success probability C(12,k)/C(24,k). They ignore opposite halves of the same mask.
- **Address protection.** C through G recover every address mask through weight three and reject all 10,626 weight-four masks. At full occupancy C silently returns a different valid record for every weight-five and weight-seven mask and 21,252/134,596 weight-six masks. Its own traveling tag still verifies. At 256 records only 7,280/42,504 weight-five masks do this, as the other 35,224 miss the store. The observed silent counts for random k=5,6,7 were 171,22,175 at 256 and 1,000,149,1,000 at 4,096. The independent checks caught all present wrong addresses in the address-only enumeration. The generated records have distinct tags.
- **Tag protection.** Uniform independent-tag damage gives the following recovery counts for both F and G. The two methods share masks, so their observations are paired. In contrast, a four-bit burst confined to one block gave 1,000 tag decode rejections per cell. At five bits in that mode, invalid decoded padding accounted for 138 rejections at 256 and 160 at 4,096. The remainder failed the digest check.
- **Other paths.** Every method flagged every positive-k payload-only, address-plus-payload-plus-independent and shared-burst trial. Traveling-only flips flagged C, E and G at every positive k, leaving the other methods unaffected. C was the only method with a silent error in the flip experiments. No empirical zero establishes immunity.
- **Coherent substitution.** All methods, including both A exposures, silently returned the substituted record in all 1,000 trials per occupancy. If the address and independent expected tag change together, the checks have no remaining evidence of the original request. This experiment uses synthetic bytes and truncated SHA-256, with no authentication assumption.

| k | Exact recovery probability | F/G at 256 per 1,000 | F/G at 4,096 per 1,000 |
|---|---:|---:|---:|
| 0–3 each | 1 | 1000 | 1000 |
| 4 | 0.996289 | 998 | 992 |
| 5 | 0.983564 | 981 | 981 |
| 6 | 0.956330 | 966 | 960 |
| 7 | 0.909756 | 911 | 901 |

## Exact checks

The systematic linear code has nonzero weight counts 759, 2,576, 759 and 1 at 8, 12, 16 and 24. The 2,325 distinct leaders of weight at most three give a bounded decoder. Each remaining syndrome rejects. One translated representative of every syndrome was checked by the supplied exhaustive decoder. A successful decode only identifies a word within distance three of the received vector.

For either prefix store the decoded address is the request XOR a mask-dependent offset. The prefix is a binary subspace, so one enumeration applies to **every** request. [address_exact.csv](address_exact.csv) counts all distinct masks per weight and all circular burst starts separately (including redundant zero-flip starts). Wrong-present is a subtotal split into independent mismatch or silent wrong. Independent tests sum intersections of weight shells with disjoint radius-three balls around all occupied codewords and check bursts directly.

A protected tag recovers iff each block has at most three errors. Decoding to another message changes the tag or violates padding. Thus the numerator for k uniform flips is the coefficient of x^k in (1+24x+276x²+2024x³)^6 and the denominator is C(144,k). [tag_exact.csv](tag_exact.csv) gives exact integer counts including the failure split. The independent check counts the single possible overloaded block for k≤7 and tests the final block separately against the 16 valid padded messages.

## Lean reliability check

From this directory run `python3 -B check_lean.py` with Python 3.10+ and the repository's Lean 4.19.0 toolchain. It builds the [standalone proof](../../lean/GossetOrthoplex/GolayReliability.lean), checks the axiom reports and compares all 4,096 encoded words with the pinned Python encoder.

The proof checks the nonzero differences in the Lean kernel and uses linearity to prove minimum distance eight. For the radius-three acceptance rule, `recover` proves a unique intended candidate through three flips, and `reject_four` excludes every candidate at four. `recover_tag` and `reject_tag` lift these statements to six blocks. The limit is concrete. Mask 9920 has five set bits and moves the encoding of 0 within distance three of the encoding of 2 (`five_wrong`).

This formalizes the code and acceptance rule. The Python implementation, digest binding, payload integrity and independence of the paths are outside the proof. The pinned Step 3 decoder calls a nearby candidate “exact” even when the original word was corrupted beyond the correction radius.

## Reproduction and conventions

Check `sha256sum -c SHA256SUMS`, then run `sh reproduce.sh` here with CPython 3.12.14 and GNU coreutils. Standard library only. It verifies pinned inputs, runs the supplied Step 3 protocol without editing stdout, compares [replay.txt](replay.txt) byte for byte, regenerates the tables, runs nine tests and checks result hashes. Two runs produced identical outputs. The Step 3 launch line was already absent. The replay uses only the pinned Step 3 inputs.

- [counts.csv](counts.csv) contains 1,168 cells of 1,000 trials each. One Random(20261211) stream iterates sizes 256 then 4,096, modes in run.py order, then k=0..7. Substitution is a separate unweighted cell (blank k), uniform over other valid records. Step 3 has its own unchanged stream. The historical verify-path pattern is repeated with fresh paired draws.
- Requests and compatible masks are shared across methods. Different widths use separate uniform samples without replacement. A24 ignores high positions, A12 confines flips to stored bits. Both cost 76 bits. B,C,D cost 88, E 152, F 168, G 232. No payload or implementation costs are included.
- Address and single-block bursts wrap within their window. The independent-block control chooses a uniform F/G block and local start, using a 64-bit circular burst for raw tags. A correlated burst uses one uniform start modulo the least common multiple of field widths, reduced modulo each width. It wraps over all 144 bits for F/G and can cross blocks. All other flips are random. Fields absent from a method are untouched. Each affected field receives k flips.
- Bit zero is the low bit of byte zero. The first eight SHA-256 bytes form a little-endian integer. F/G encode six low-to-high 12-bit slices, checking the top eight decoded bits of the last slice for zero. A payload error affects fetched bytes, even on a wrong lookup. For unequal record lengths a shared random bit ordering is restricted to each fetched length. Bytes are rehashed directly without text decoding.
- Address decode failure and missing record stop retrieval. After fetch the independent path records decode failure, invalid padding or digest mismatch in that order. Traveling mismatch is checked separately. Joint failures have explicit plus-separated columns, so disjoint reasons sum to flagged. Successful verification with a wrong address or altered bytes scores silent_wrong. The scoring oracle keeps the original request even in substitution trials.
