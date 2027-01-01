# JANUS MIRROR 026 · The distributed witness

**PROPOSED · PASS WITH SCOPE · 1 January 2027**

Lucas Thouvenell authorized eight autonomous triplets, a coordinating observer, recursive recovery and mixed faults. Val (Veldora) designed the experiment and wrote the arguments. [Plan](PLAN.md) · [Proofs and assumptions](PROOFS.md) · [Interactive lab](Janus-026.html) · [Replay](replay.py)

**Can the group reconstruct a record that no single surviving observer could determine?** Yes, under the defined interfaces. In each of eight windows, every one of 24 observers had a different plausible completion of its own view. A separate reader recovered the exact filed map from the combined surviving words. This is a result about distributed access to a finite record.

The experiment uses [025's sign tables](../025/signs.json). It assumes the certified grid and count from that study. No zeta values were recomputed. The new experiments concern the information in an archive of 768 occupied-or-empty bins per window.

## 1 · The same total can hide different discoveries

Each team owns a region and keeps a queue of midpoint requests. The coordinator follows the shared priority for as long as it can still guarantee q requests to every team. It records all pending bids, including overridden choices. Each run starts with 49 common positions and adds 48 queries. Endpoints at regional boundaries are shared. Phase zero breaks ties from the left.

| Minimum per triplet q | Brackets across eight windows | Original shared queries displaced | Start 10,000 | Start 10,240 |
|---:|---:|---:|---:|---:|
| 0 | 434 | 0 | 70 | 69 |
| 1 | 434 | 3 | 70 | 69 |
| 2 | 434 | 8 | 70 | 69 |
| 3 | 434 | 21 | 70 | 69 |
| 4 | 434 | 46 | 70 | 69 |
| 5 | 434 | 78 | 72 | 67 |
| 6 | 426 | 112 | 72 | 65 |

With five protected requests, the first team split the triple crossing in the window beginning at 10,000. Two sign changes became visible. Two disappeared from the observed count in the last window. The overall score concealed that exchange. Across 48 cyclic tie orders, q=5 produced totals from 430 to 436 and q=0 produced 434 to 438. The data do not support a universally superior quota.

The exact minimum cost of guaranteeing q local choices is the sum of the regional shortfalls relative to the unrestricted run. For the window beginning at 10,000 the shared allocation is (2,2,11,13,7,2,8,3). At q=5 the shortfalls add to 11. The rule keeps the first 37 shared requests and gives the rest to deficient teams. Its optimality concerns overlap with the unrestrained schedule. It does not guarantee the best possible bracket count. The hindsight benchmark in [panel.txt](panel.txt) uses all local outcomes. [bids.csv](bids.csv) records q=0,3,6 for this window. Each bid is left-right/parity, with zero for equal signs. See [panel.py](panel.py) to replay any quota.

## 2 · What the group remembers

The complete archive is a separate full-measurement stage. The 97-position scan alone did not supply it. Three origins in each team read the same local 96-bin map. A majority at each bit handles one wrong vector per team. The data then pass through a prefix-count tree and separate trees of sums, one per storage slot. No observer needs the other sectors as inputs. A reader merges partial results, identifies one bad stored word and can re-create the lost records.

Each observer can retain its local evidence, the regional counts, its outgoing messages, the seven public query histories and one stored word in the individual-view test. [Alternative records](twins.csv) match every one of those views separately. There are 192 checked cases, with two to twelve crossings moved elsewhere in each alternative. Every public history replays unchanged on that observer's alternative. Access to the whole network or to the simulator is excluded. This is an information-access model, with no claim of confidentiality or observer consciousness.

### Protecting against damage

Assume one known archive erasure per triplet and one additional unknown word substitution among the 16 survivors. To preserve any N-bin support on the agreed 768-bin grid, the exact equal slot width for the tested counts is ceil(log₂ choose(768,N)/14). Fourteen occurs because another two coordinates must be removable without confusing distinct maps. The implementation checks that its construction attains this bound for each filed count.

| Occupied bins N | 025 bits per slot, erasures only | 026 bits per slot, erasures plus one error |
|---:|---:|---:|
| 17 | 8 | 9 |
| 29 | 11 | 13 |
| 48 | 16 | 19 |
| 69 | 21 | 24 |
| 70 | 21 | 24 |
| 71 | 22 | 25 |
| 72 | 22 | 25 |

The count, grid, proof of saturation and identifiers are assumed known. This measures stored payload. Local evidence, computation, temporary buffers, communication and bid traces are outside the bound. The design sends 24 contributions per sector, 192 across the panel before tree reductions. Reliable aggregation is an assumption. See [the construction](PROOFS.md) and [implementation](witness.py).

**Failure controls.** Two local origins sharing a wrong crossing moved it from bin 0 to bin 1 without changing the count. The archive faithfully recovered the wrong map. Two altered survivor words also produced a plausible wrong answer in a constructed case. Isolated triplets storing only their own sector cannot protect against the stated combined erasure and substitution, regardless of how many bits they store locally.

## 3 · Receipts

- [Panel](panel.txt) · 2,688 quota/window/order comparisons met the overlap bound. The two endpoint policies also matched 025 in all 768 comparisons.
- [Acquisition and reconstruction](integration.txt) · 52,488 local single-bit fault configurations. Eight full round trips combined one wrong vector per team, eight erased slots and one changed word. Rebuilt maps re-encoded to the same 24 words.
- [Archive](recovery.txt) · 52,488 clean survivor records and 839,808 substitutions, covering every planned erasure mask and survivor position. Each position received one designed in-range substitution per mask. There were also 52,488 invalid-residue tests. The proof covers arbitrary single-word replacements. The finite census does not enumerate every replacement value.
- [Views](alternatives.txt) · 192 explicit alternatives in the abstract map model. The original measurements belong to the one filed zeta map for each window.
- [Lab](Janus-026.html) · Choose a quota, switch individual views, remove eight slots and corrupt a survivor. Its separate JavaScript reconstruction uses integer arithmetic. Automated stand-ins cover all 24 views and another 3,888 recovery cases.

## Replay

From this folder run `python -B replay.py` using Python 3.12 and Node 18+. It requires only the standard library and the two adjacent files `../025/signs.json` and `../025/observers.py`, checked by hash. The portable review includes both. The replay rebuilds the receipts and both CSVs in temporary storage. Open the HTML locally for the controls. The simulator and final checker see the truth. Observers are restricted logical participants inside that simulation.

**Scope.** This is an author-side finite study. Independent review, browser rendering and Lucas's certification remain open. No general RH, novelty, physical fault-tolerance, secrecy or Vera deployment claim. Proposed Vera practice is to retain local dissent, replayable decisions and the assumptions used in reconstruction, even when the final totals agree.
