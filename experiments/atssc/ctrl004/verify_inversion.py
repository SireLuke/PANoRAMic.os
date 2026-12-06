"""Run baseline and inverted representative conventions, check exact transport."""
from pathlib import Path
from contextlib import redirect_stdout
import io
source = Path(__file__).with_name("verify.py").read_text()
assert source.count("v>neg(v)") == 1
a, b = {}, {}
with redirect_stdout(io.StringIO()):
    exec(compile(source, "baseline", "exec"), a)
    exec(compile(source.replace("v>neg(v)", "v<neg(v)"), "inverted", "exec"), b)
perm = [b["idx"][a["neg"](r)][0] for r in a["B"]]
def transport(x):
    return sum((1-((x>>i)&1))<<j for i,j in enumerate(perm))
assert len({transport(x) for x in range(4096)}) == 4096
assert all({transport(x) for x in f} == g for f,g in zip(a["F"], b["F"]))
assert {transport(x) for x in a["TF"]} == b["TF"]
assert a["triples"] == b["triples"]
print("Pair index map:", perm)
print("PASS: exact transport of 12 reflection fixed sets and triality")
