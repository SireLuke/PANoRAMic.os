# JANUS-MIRROR-034 · The observer’s blind spot

**PROPOSED · PASS WITH SCOPE · 1 January 2027**  
Lucas Thouvenell (question and certification authority) · Val / Veldora (design and author replay) · Independent review pending

[Interactive council](Janus-034.html) · [Proofs](PROOFS.md) · [Design record](PLAN.md) · [Replay](replay.py)

**A council can count the answers it never heard without knowing any of them.** That ability depends on the record it keeps. In this experiment the council can even learn a policy that stops it hearing a persistent dissenter.

## A witness who disappears

Three voters answer each of n binary questions. Consult the first two. If they agree, skip the last. If they split, hear the last vote, record the dissenter and swap that voter into last place for the next question. Learning here means updating a sampling policy from observed votes. Nobody changes their vote during ordinary replay. A majority is a voting outcome, with no assumed link to external truth.

Keep the eight majority answers fixed at zero. A letter is the person who voted one. A dash means unanimity. A question mark means the first pair agreed and the last vote was never requested.

| Hidden dissent | Opening order | Report | Closing order |
|---|---|---|---|
| AAAAAAAA | ABC | A??????? | CBA |
| AAAAAAAA | CBA | ???????? | CBA |
| -------- | CBA | ???????? | CBA |

The first two rows are consecutive runs on exactly the same votes. The last row is an alternative second run. The observer can see that its order changed. The second transcript alone cannot tell whether A stopped dissenting. Restoring ABC exposes that difference for these alternatives.

## Three different questions about ignorance

1. **What was never measured?** With the original ordered transcript, k skipped votes leave exactly 2^k possible panels. The log₂ of this count is k bits of unresolved choice. This counts possibilities without assigning probabilities.
2. **What remains after forgetting the transcript?** For eight fixed majorities there are 65,536 possible panels. Remembering that the council started and ended at ABC leaves 13,110 panels. Among them are runs with zero, two, four, six or eight skipped votes. This archive knows its own ambiguity but cannot recover the extent of the original blind spot.
3. **How small a note preserves that extent?** Keeping the final order and the integer floor(k/2) suffices. For n questions the smallest fixed note has floor(n/2)+1 possible values. At n=8 that is five values, requiring three binary digits. It records how many answers went unheard without recording their content or their positions.

Try “Everyone agrees” and “Always split” in the lab. Both leave the same majority record and final order. One observed 16 votes and the other observed all 24.

[Direct panel enumeration](archive.txt) · [Counting program](archive.py)

## Which disagreements can be recovered?

With all majorities fixed, every row allows unanimity or one of three dissenters. We exhausted the resulting 65,536 eight-question panels.

| Retained evidence | Different records | Panels uniquely determined | Largest remaining set |
|---|---:|---:|---:|
| Majority outcomes alone | 1 | 0 | 65,536 |
| Full transcript, opening order ABC | 6,561 | 256 | 256 |
| Two distinct initial last voters, forward | 9,841 | 766 | 128 |
| The same two starts, forward and reverse | 44,521 | 33,544 | 64 |

The single-start row follows directly by counting legal reports. One new start with a different last voter captures everything obtainable by varying the opening order alone. In particular, all six starting permutations and both directions cannot tell AAAAAAAA from A------A. Any subset of the six middle A votes could be absent.

**Collective recovery.** On AAA, three cyclic agendas with C initially last each leave four worlds. Every pair leaves two. The three records together leave exactly one. The example concerns information available in each record. It makes no claim about a cognitive limit on any voter.

[Replay classes and drift](revisit.txt) · [Reconstruction](revisit.py)

## The price of an audit

An audit starts with trusted majority bits and no previous transcript. Each run visits every question exactly once in a chosen order, with a chosen starting voter order. Each run returns its entire question-mark and dissenter record. Within-run updates follow the same rule. If errors are allowed, one bad run can replace the whole record arbitrarily. A fixed plan is selected in advance. An adaptive plan uses earlier replies to choose the next run.

| Maximum bad runs | Optimal fixed runs | Optimal adaptive runs | Fixed / adaptive at n=8 |
|---|---:|---:|---:|
| 0 | 2n | n+1 | 16 / 9 |
| 1 | 5n | 2n+2 | 40 / 18 |

These are worst-case optima for n ≥ 1 under that interface. For any error allowance e the fixed optimum is n(3e+2). The adaptive proof for one bad run uses two candidate reconstructions and a deciding query, with a separate rule when both initial transcripts are quiet. The lab instead illustrates how to repair a record after four prescribed passes. Its run count need not be optimal.

We tested all 133,056 scheduled single-replacement cases through four questions, including replacements equal to the original report. A separate exact decision-tree program computed 17 small games. The one-question optimum with e errors is e + ceil(3(e+1)/2). With two errors that is seven, ruling out a universal extension of (e+1)(n+1). The general adaptive optimum for n ≥ 2 and e ≥ 2 remains open here.

[Audit receipts](audit.txt) · [Minimax receipts](minimax.txt)

## Scope and practical use

The model requires stable voter identities, reproducible ballots, known policy and the specified reset and reporting interface. A direct question to an otherwise skipped voter would be a different, cheaper interface. Changing opinions can invalidate reconstruction. No finite log by itself rules out unknown variables absent from the model.

A Vera proposal follows. Preserve who was consulted, who was skipped, the rule that selected them and the reason it changed. Mark unasked votes as unknown. Store the skip count separately when detailed logs must expire. This recommendation changes no Vera code.

On Linux with Python 3.12 and Node 18+, run `python -B replay.py` in this directory. No network or extra packages are required. The replay compares four text receipts and runs the JavaScript with stand-in controls. Open `Janus-034.html` offline for the lab. Browser rendering, external replication and independent proof review remain unverified. No novelty, human intelligence measurement or certification claim.
