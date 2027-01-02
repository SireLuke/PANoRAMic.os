# JANUS-MIRROR-034 · Design record

1 January 2027 · Lucas accepted The Observer’s Blind Spot. Val / Veldora, author bench.

Model a council of three binary voters on a finite list of questions. After a split, the dissenter goes last on the next question. The first two votes can settle a question and leave the last vote unobserved. Keep the underlying votes fixed across replays unless explicitly testing that assumption.

1. Separate never seeing a vote from forgetting one. Compare a private transcript, majority archive, and the archive plus the learned ordering. Can the observer report how much was unseen without reporting the answers?
2. Test whether restarting in a different order or reversing the question list repairs the resulting blind spots. Identify what no amount of replay of the same kind can resolve.
3. Let the observer select questions to put first. Compare fixed and adaptive schedules. Challenge recovery with a bounded number of corrupted runs.
4. Test whether pooled records can recover a panel outside any individual record's capacity. Preserve examples where learning changes the readings and cases in which a changed underlying vote remains invisible.

This is a constructed model of learning as a change in sampling policy. No claim that majority is truth, or that human intelligence can be measured this way. Author design notes, no independent preregistration.
