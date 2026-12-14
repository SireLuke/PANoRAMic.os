import GossetOrthoplex.P23

open P23

/-- Emit the packed physical columns, preserving zero slots in frame 2. -/
def edgeMask (f : Frame) (i j : Nat) (negative : Bool) : Nat :=
  (List.range 24).foldl (fun acc bit =>
    let p := 2^bit
    if p % padding f == 0 && evaluateEdge f p i j negative then acc + p else acc) 0

def main : IO Unit := do
  for f in [Frame.original, .c0, .c1, .c2] do
    for i in [0:24] do
      for j in [i+1:24] do
        for negative in [true, false] do
          IO.println (edgeMask f i j negative)
  for m in [0:4096] do
    IO.println (decode (coordinates m))
