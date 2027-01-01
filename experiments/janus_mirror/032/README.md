# JANUS-MIRROR-032 · Two languages, one experiment

**PROPOSED · PASS WITH SCOPE · 1 January 2027**  
Lucas Thouvenell (question and certification authority) · Val / Veldora (author and replay) · Independent review pending

Can two observers develop different mathematical descriptions, recognize a shared experiment under scrambled names and teach a third observer their translation?

[Interactive lab](Janus-032.html) · [Proofs and limits](PROOFS.md) · [Design](PLAN.md) · [Lesson](lesson.json) · [Replay](replay.py)

## A prediction neither vocabulary names in advance

One learner counts patterns in the past. The other represents a state by what it predicts for several possible futures. Each gets a different set of command names. Each trial begins at the same initial state. They share exact endpoint units and the assumption of a fixed one-to-one naming convention.

In the equal-cost example, each single key changes the visible number from 20 to 23. The short learner can use words of length 0 through 3. Its peer receives only longer words. The peer trains first. A matcher then chooses short tests based on predictions and the short learner repairs its model. This is cooperative learning with disjoint physical queries. The two grammars and search algorithms were supplied by the author.

| Task | Observation |
|---|---|
| Translate the keys | The reading 34 for cef leaves two dictionaries. The reading 28 for cf selects one. |
| Repair the first language | Predictions for cf, ef and ref miss by +2, +3 and +4 in sequence, with the previous repairs included. |
| Recover the rule | For every word w, F(w) = 20 + 3 times its length + 2 N(cf) + 3 N(ef) + 4 N(ref). |
| Convert the state | A 9 × 4 matrix maps the first learner's nine running counts into the second learner's four predictive coordinates. |

N(ref) counts every choice of an r before an e before an f, with gaps allowed. The search found this term by requesting a shortest disagreement and checking the apparatus. In this example 9 short and 347 long queries suffice. The learned dictionary is c → m, e → n, f → k, r → l. The state map is many-to-one. It preserves future predictions, while distinctions among some histories disappear.

**When the two pair effects are tied**, swapping c and e survives every two-command test. Changing A with r makes rcf and ref distinguish the two roles. Setting that change to zero leaves the ambiguity intact forever.

## The census

In the equal-cost grid each of the three interaction coefficients ranges over −2, −1, 0, 1 and 2. All 125 systems retained the true mapping. Every one of the 3,000 proposed name permutations was checked by an exact all-length comparison with the specified simulator.

| Compatible dictionaries | Systems | Interpretation |
|---:|---:|---|
| 1 | 112 | Unique command correspondence |
| 2 | 12 | One unresolved exchange |
| 24 | 1 | No key is distinguishable |

The grid passed 8,000 held-out word trials of lengths 14 through 77. Five named examples add 320 trials. An evaluator using only the exported rules, states and translations passed 39,585 word/dictionary comparisons. This is a software transfer test. The census counts designed examples, with no statistical sampling interpretation.

[Training log](bench.txt) · [Grid](grid.csv) · [Lesson-only evaluator](teach.py) · [Transfer checks](teach.txt)

## One longer experiment can replace 23 short ones

A special case leaves only the triple effect. One of the 24 possible orders of three distinct keys is active. The fourth key has no role in that effect. Every endpoint equals a known baseline plus a fixed nonzero gain times the count of the active order. Here is the cost of identifying the order from exact endpoint readings.

| Conditions | Proven cost in this model |
|---|---|
| At most three actions per run, known gain | 23 runs in the worst case, even with adaptive choice |
| One run, known gain | Exactly 18 actions |
| Two fixed runs, arbitrary unknown nonzero real gain, recover both quantities | Smallest possible maximum length is 11. Within this limit both runs need 11 actions. |

The 18-action word **eccfeffcrfeferrece** has 24 different counts. Two independent implementations by the same author exclude length 17. The first tested 250,149,900 representatives. The second accounted for 643,242,600 labeled words in the remaining frequency groups, including words ruled out by projection.

Try the lab presets. With unknown gain, ref at strength 2 and rfc at strength 1 both give 76 on the long word. The two 11-action probes **cefefrfcerf** and **rfcferfcrce** instead give baseline-subtracted readings (2,2) and (1,9). The direction of the pair selects the translation. Its magnitude then gives the gain. This is a separate probe design with a known baseline. It needs repeatable starts and a stable gain. The endpoints can become arbitrarily hard to distinguish as the gain approaches zero.

[Counts and collisions](limits.txt) · [First exhaustion](seventeen.txt) · [Second exhaustion](projection.txt) · [Two-run check](pair.txt)

## Two ways to be wrong together

1. An instrument that adds one whenever its command string starts with efre agrees on every training query in the masked example. Both languages predict 35 for efre. The changed apparatus gives 36. Agreement between the models proves nothing about untested changes to the apparatus.
2. In the 031 transfer-bias example, physical starting offset 3 with bias 2 and offset 5 with bias 0 are indistinguishable under all four original keys. A new trusted operation that zeros A can separate them, even if that operation also changes the common level and B. The 2,401-case test relies on knowing what the intervention does to A.

For Vera, preserve the set of surviving translations, the assumptions behind them and any experiment that distinguishes them. Record model equivalence separately from physical attribution. This is a recommendation only.

## Replay and scope

On Linux with Python 3.12, g++ with C++17 support and Node 18+, run `python -B replay.py` from this directory. No additional packages or network access are required. The replay builds the C++ programs in a temporary directory and compares six text receipts, the lesson and the grid byte for byte. The lab uses local JavaScript. Node control checks cover all 264 settings and three presets. Browser rendering remains unverified.

These are constructed noiseless experiments. The language search is bounded. The exact finite lower bounds include computer-assisted steps. No claim of unrestricted invention, uniqueness of physical reality, priority or formal verification. No Vera integration or certification.
