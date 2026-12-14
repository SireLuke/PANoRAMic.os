#!/bin/sh
# Run from experiments/golay_memory using CPython 3.12.
set -eu
sha256sum -c inputs.sha256
python3 -B step3/golay_step3_protocol.py > replay.txt
cmp replay.txt step3/golay_step3_results.txt
python3 -B run.py
python3 -B exact.py
python3 -B -m unittest -v test_step4
sha256sum -c results.sha256
