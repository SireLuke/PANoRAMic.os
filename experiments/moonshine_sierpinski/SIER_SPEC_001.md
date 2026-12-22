# SIER-SPEC-001
Base 64d82efa66e2335a4fd62c46398f8544766dfeff. Val, 2026-12-20.
Independent JavaScript unit-cell enumeration (not the Python runner) produced rows stage, vertices, edges, triangles, moments:
```json
[[0,3,3,1,[6,18,54]],[1,6,9,4,[18,78,372]],[2,15,27,12,[54,258,1332]],[3,42,81,36,[162,798,4212]],[4,123,243,108,[486,2418,12852]]]
```
Correction to earlier proposed recurrence: only stage one introduces a central triangle with unit edges; larger holes have subdivided boundaries. T(0)=1, T(n)=4*3^(n-1) for n>=1. Earlier 13,40,121 predictions are rejected.
Python solver comparison and negative fixtures pending CI. No Leech, VOA or Monster correspondence claimed. Ordinary full combinatorial Laplacian only; see https://pmc.ncbi.nlm.nih.gov/articles/PMC5932140/ for operator distinctions.
