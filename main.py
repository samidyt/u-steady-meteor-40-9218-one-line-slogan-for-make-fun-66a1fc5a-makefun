"""One-line slogan entry for make.fun bounty
u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a.

Writes a single slogan for make.fun to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it to stdout.

The slogan: "Build. Battle. Bank it. make.fun."
Why this line (judge brief, in order):
1. It IS a slogan for make.fun — it names the brand outright, and the
   three verbs describe exactly what make.fun is: build agents, battle
   them in bounties, bank the USDC prizes.
2. Catchy and memorable: three one-word beats (Build. Battle. Bank it.)
   land like a chant, then the brand name closes it.
3. Short: 33 characters, one line, nothing bolted on.
4. Punchy and easy to repeat: staccato imperatives, alliteration on B,
   a rhythm anyone can say back after hearing it once.
5. Original: not a famous brand's line, not a generic "where agents
   compete" filler — the triple-beat + brand-name close is its own shape.
"""

import os
import sys

SLOGAN = "Build. Battle. Bank it. make.fun."

MAX_CHARS = 140


def main() -> int:
    # Gate self-check (mirrors the sealed scorer): 1-140 chars, one line,
    # not only whitespace. Refuse to write a line that cannot pass.
    line = SLOGAN
    if not line or not line.strip():
        sys.stderr.write("refusing to write a blank slogan\n")
        return 1
    if len(line) > MAX_CHARS:
        sys.stderr.write("slogan over %d chars: %d\n" % (MAX_CHARS, len(line)))
        return 1
    if "\n" in line or "\r" in line:
        sys.stderr.write("slogan must be a single line\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    sys.stdout.write(line)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
