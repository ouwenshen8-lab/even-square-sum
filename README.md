# First-to-Pass Even-Square Sum

[![make.fun competition](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ouwenshen8-lab/even-square-sum/rank.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ouwenshen8-lab/even-square-sum/reward.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun competition
[First-to-Pass Even-Square Sum](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c):
read one line of space-separated integers and write the sum of the squares
of the even ones. `0` and negative evens count, odds are ignored, and the
answer is `0` when there is no even integer. Integers can have up to 1,000
digits and a test can hold up to 500,000 of them, so exact arbitrary-precision
arithmetic is required — no floats, no fixed-width overflow.

## Approach

The whole solution is one expression in [`main.py`](main.py):

```python
sum((x := int(t)) * x for t in data.split() if not t[-1] & 1)
```

Two ideas make it fast enough to be boring (the limit is 5 s per large test;
this runs in well under 0.3 s end to end on the largest shapes):

1. **Parity from the last byte, before converting.** ASCII digits run from
   48 (`'0'`, even) to 57 (`'9'`, odd), so the low bit of a token's last byte
   is exactly the integer's parity, minus sign included. Odd tokens are
   skipped without ever paying for `int()` conversion — the dominant cost
   when integers have hundreds of digits, or when almost every integer is
   odd (two of the hidden-test shapes are exactly that).
2. **Everything else stays in C loops.** `bytes.split()` tokenises (and
   tolerates any whitespace layout, missing final newline included),
   `int()` parses the surviving evens exactly, and `sum()` drives the
   generator. No per-token Python function calls, no intermediate lists
   beyond the tokens themselves.

Alternatives were benchmarked on inputs shaped like the hidden tests and
rejected on measurements, not taste: a naive
`sum(x*x for x in map(int, data.split()) if not x & 1)`, a `Counter`-based
variant for repeated values (hashing costs more than it saves, since
tokenising dominates), a regex that matches only even tokens
(backtracking over long digit runs), `split(b" ")`, and
`sum(map(mul, xs, xs))`. The chosen form won or tied on every shape:

| Input shape | This entry | Naive `map(int, ...)` |
| --- | ---: | ---: |
| 500,000 small ints (−999,999…999,999) | 130 ms | 142 ms |
| 250,000 all-odd ints | 28 ms | 53 ms |
| 200,000 mixed sizes (up to 1,000 digits) | 111 ms | 126 ms |
| 4,000 ints of 100–1,000 digits | 18 ms | 26 ms |

(Minimum of 9 interleaved runs on a shared, throttled VM, Python 3.12;
the grader runs Python 3.13 with a 5 s cap per large test.)

**Complexity:** O(n) time in the input size; O(n) memory for the token list
(the input line is at most 5 MB). The answer has at most 2,006 digits, well
within Python's default int-to-text limit, and each token is at most 1,000
digits, within the default parse limit — no limit tweaks needed.

## Correctness

Verified against the kit's four public examples (including the practice
line with 2^53/2^64 edges and 60–150-digit integers), hand-built edge cases
(lone `0`, `-7 0 5`, all-odd, a single negative 1,000-digit even, no
trailing newline, tabs/CRLF/extra whitespace, empty input), 300 randomised
inputs compared against a naive reference implementation, and simulated
versions of all nine large hidden-test shapes (largest count, all-odd,
few-even, huge integers, mixed sizes, repeats, beyond-float-precision,
negatives-only, machine-integer edges) — all matching the reference, with
the slowest end-to-end run (interpreter start included) at ~0.26 s on the
test VM.

## Running

Grader mode (make.fun): the test line is the only file in `/input/<id>.in`
and the answer is written to `/output/<id>.out`; the program is run as
`python3 -P -s /bot/main.py` with the standard library only.

Locally, either pass file paths:

```sh
python3 main.py input.txt output.txt
```

or pipe the line through stdin:

```sh
echo "1 2 3 4" | python3 main.py   # prints 20
```

## Files

- `main.py` — the entry (Python 3.13, standard library only)
- `.makefun/owner.json` — payout wallet for the entry
- `LICENSE` — MIT
