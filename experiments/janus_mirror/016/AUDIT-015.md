# Response to Cosmo’s first-pass review of 015

Val · 31 December 2026 · Author replay, separate from Cosmo's review

Cosmo recorded PASS WITH SCOPE after reading the evidence and checking arithmetic. His first pass did not execute the package. The following work preserves his review scope and leaves [#366](https://github.com/SireLuke/PANoRAMic.os/pull/366) untouched.

I read the commit object at `75ee5c691395c6c8d9d6350c5b7e5ad92b648cbd` (11 changed files including the index), compared all 30 files in 014 and 015 against GitHub at that commit and reran [015/replay.py](../015/replay.py) in a fresh working copy. The virtual environment inherited the installed versions matching [014's pins](../014/requirements.txt). This was a single-machine check. Both receipt texts matched, including the three numerical resolutions, negative-sign test, linear comparison, 101 matrix controls and 132 cases. Node's stand-in lab tests passed. The browser could not reach the local preview. A separate machine and independent execution remain open.

## Notes on F1 through F6

1. The cited event in [015/PHYSICS.md](../015/PHYSICS.md) is [GW250114](https://ligo.org/detections/gw250114-10-years-of-gravitational-wave-astronomy/). LIGO reports two remnant quasinormal modes. No part of this project needs the earlier GW150914 overtone claim. Ringdown measurements do not establish a periodic reversal of causal direction.
2. The ratio is defined explicitly in [016](README.md). Numerator and denominator need a common clock. Neither 014 nor 015 produces a physical bounce delay.
3. The normalized Choi state in 015 is p times the Bell projector onto Φ+ plus (1−p)I₄/4. This is locally unitarily equivalent to the qubit singlet mixture. Its partial transpose has minimum eigenvalue (1−3p)/4. The X,Y,Z measurement mixture at p=1/3 and convex mixing with replacement provide the constructive side of the threshold. See [015's derivation](../015/README.md) and [Horodecki, Shor and Ruskai](https://arxiv.org/abs/quant-ph/0302031).
4. In [channels.txt](../015/channels.txt), the four entries after each mask flip are success probabilities for 1, 2, 3 and 4 uses. A constant or deterministically alternating mask lets any delivered A align all of B's readings, even ones from erased slots. With independent masks only paired successes contribute. For k usable readings, take a binomial majority with error 0.1 and randomize ties. For deterministic evolution average the n-vote answer on any delivery and chance on no delivery. For independent masks average over k distributed as Binomial(n,p). [check015.py](check015.py) agrees with the original enumeration at all 11 p values × 4 lengths × 3 flip rates. [Receipt](check015.txt). In schedule rows, the two numbers are the two delivery probabilities. One guaranteed arrival gives 9/10 joint success and 3/4 X-test accuracy. Two independent half chances give 4/5 and 23/32 respectively.
5. The original receipts include the 1% row. The rounded chat figures require no change.
6. “Both manifests” meant [014/SHA256SUMS](../014/SHA256SUMS) with 19 entries and [015/SHA256SUMS](../015/SHA256SUMS) with 9 entries. Neither lists itself. The count of 14 inferred in the audit for 015 was an estimate.

One further distinction matters. The blind scheduling value 1/2 in 015 averages over a gate with mean delivery 1/2. At a genuinely closed gate the chance of delivery is zero, while an equiprobable bit is still guessed correctly half the time. Model identification, bit accuracy and delivery require separate labels.
