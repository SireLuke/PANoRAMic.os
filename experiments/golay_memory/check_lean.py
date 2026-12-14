"""Build the Step 4 proof and compare every Lean codeword to the pinned encoder."""

import ast
from pathlib import Path
import subprocess
import sys

from step3.golay_memory_address import CODEWORDS


LEAN = Path(__file__).resolve().parents[2] / "lean"
MODULE = "GossetOrthoplex.GolayReliability"
THEOREMS = ("distance", "attained", "recover", "reject_four",
            "recover_tag", "reject_tag", "five_wrong")


def main():
    subprocess.run(["lake", "build", MODULE], cwd=LEAN, check=True)
    commands = [f"import {MODULE}", "open GolayReliability"]
    commands.extend(f"#print axioms {name}" for name in THEOREMS)
    commands.append('#eval IO.println (toString ((List.range 4096).map encode))')
    result = subprocess.run(
        ["lake", "env", "lean", "--stdin"], cwd=LEAN,
        input="\n".join(commands) + "\n", text=True, stdout=subprocess.PIPE,
    )
    if result.returncode:
        sys.exit(result.stdout or result.returncode)
    *audit, words = result.stdout.splitlines()
    for name, line in zip(THEOREMS, audit, strict=True):
        print(line)
        prefix = f"'GolayReliability.{name}' depends on axioms: "
        dependencies = line.removeprefix(prefix)
        if dependencies not in ("[propext]", "[propext, Quot.sound]"):
            raise SystemExit(f"Review proof dependencies for {name}")
    if ast.literal_eval(words) != CODEWORDS:
        raise SystemExit("Lean and Step 3 disagree on the codebook")
    print("All 4096 codewords agree with Step 3.")


if __name__ == "__main__":
    main()
