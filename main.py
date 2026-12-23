"""First-to-Pass Even-Square Sum.

Reads one line of space-separated integers and writes the sum of the
squares of the even ones (0 and negative evens included, odds ignored).

Grader interface (make.fun): the test line is the only file in
/input/<id>.in and the answer goes to /output/<id>.out. For local use,
either pass two file paths as arguments or pipe the line on stdin.

Optimisation, chosen by benchmarking against a naive
``sum(x*x for x in map(int, data.split()) if not x & 1)`` on inputs
shaped like the hidden tests (500k small ints, 250k all-odd, 4k ints of
100-1000 digits, mixed sizes, repeats):

* Parity is read from the token's last byte before converting. ASCII
  digits run from 48 ('0', even) to 57 ('9', odd), so the last byte's
  low bit is exactly the integer's parity, sign included. Odd tokens
  therefore never pay for int() conversion -- the dominant cost when
  integers have hundreds of digits or when almost every integer is odd
  (about 2x faster on an all-odd input, ~1.4x on 1000-digit inputs,
  and still faster on 500k small integers).
* Everything else stays in C loops: bytes.split() tokenises, int()
  parses the surviving evens exactly (arbitrary precision, no float),
  and sum() drives the generator. A Counter-based variant for repeated
  values and a regex variant were both measured slower, because
  tokenising dominates and hashing/backtracking only adds work.

Complexity: O(n) time in the input size, O(n) memory for the token
list (input is at most 5 MB). The answer has at most 2006 digits, well
within Python's default int-to-text limit.
"""

import os
import sys


def solve(data):
    """Sum of squares of the even integers in the whitespace-separated
    byte string *data*. Empty input sums to 0."""
    return sum((x := int(t)) * x for t in data.split() if not t[-1] & 1)


def main():
    if len(sys.argv) >= 3:
        with open(sys.argv[1], "rb") as f:
            data = f.read()
        result = solve(data)
        with open(sys.argv[2], "wb") as f:
            f.write(b"%d\n" % result)
        return

    if os.path.isdir("/input"):
        # The grader puts exactly one test file in /input/<id>.in and reads
        # the answer from /output/<id>.out. Prefer *.in files and sort so
        # the choice is deterministic even if something else is present.
        names = sorted(os.listdir("/input"))
        in_files = [n for n in names if n.endswith(".in")]
        if in_files:
            in_name = in_files[0]
            stem = in_name[:-3]
        elif names:
            in_name = names[0]
            stem = in_name.rsplit(".", 1)[0]
        else:
            raise FileNotFoundError("no input file in /input")
        with open(os.path.join("/input", in_name), "rb") as f:
            data = f.read()
        result = solve(data)
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", stem + ".out"), "wb") as f:
            f.write(b"%d\n" % result)
        return

    data = sys.stdin.buffer.read()
    sys.stdout.write("%d\n" % solve(data))


if __name__ == "__main__":
    main()
