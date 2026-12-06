# DUAL-010 local execution receipt

2026-12-06. Maintainer-supplied Windows PowerShell output from dual010.py. Source revision, execution time and canonical hash agreement not yet verified.

```
Generators: [0, 1, 2, 4, 8, 9]
Fiber kernel basis: ['0xf', '0x33', '0x55', '0x96', '0x605', '0xa11', '0x1111', '0x2100', '0x4114', '0x8100', '0x10105', '0x20214']
F_ind
0,0,0|0,0,0|0,0,0       49152
0,3,3|0,0,0|0,3,3       16384
2,0,0|0,0,0|2,0,0       98304
2,0,0|1,0,0|1,0,0       49152
2,3,3|0,0,0|2,3,3       32768
2,3,3|1,0,3|1,3,0       8192
2,3,3|1,3,0|1,0,3       8192
Label SHA-256: 3c200de4e1995f2fe26e84d800185d926ca294b3fddf7895b1b85f27be48fd67
Histogram SHA-256: 3d9b9d6ea8ab2b900426f675b713daf0a3376acfe1d3acd4ad303be615b0550b
F_int
0,0,0|0,0,0|0,0,0       49152
0,3,3|0,0,3|0,3,0       8192
0,3,3|0,3,0|0,0,3       8192
2,0,0|1,0,0|1,0,0       147456
2,3,3|1,0,3|1,3,0       24576
2,3,3|1,3,0|1,0,3       24576
Label SHA-256: b5d30c97fd8f3a50185db0dd48ea667c316d8358dc1d07294658018e47580c6f
Histogram SHA-256: ff707fea9d90016141d4dc623a636865d3c832db74563c80ddad2fce41ace6df
Changed labels: 147456
Schur polynomial certificate checks: 5056
```

Both histogram totals are 262144. Reported changed fraction is 147456/262144 = 9/16. Marginal histograms alone do not establish the joint transition count.

## Follow-up ledger
- [ ] Pin local source revision and canonical serialization; compare all four hashes.
- [ ] Independently reproduce certificate checks and label-wise transition table.
- [ ] DUAL-011: derive or falsify a structural explanation of 9/16 from the fiber map; avoid inferring causality from marginals.
- [ ] Record hardware, runtime and peak memory if a further local run is needed.

No novelty or independent reproduction claim. Certification pending.
