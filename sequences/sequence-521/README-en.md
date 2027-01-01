# Sequence 521 — signed L-system reduced lengths

## Definition

Work in the free group on two generators `A, B`, with `a = A^-1`, `b = B^-1`.
Define a morphism by

- `A -> B A b b`
- `B -> B B A A`

and extend it to inverse letters by `phi(x^-1) = phi(x)^-1`, i.e.
`a -> B B a b` and `b -> a a b b`.
Starting from the word `A`, apply the morphism repeatedly, freely reducing
(cancelling adjacent inverse pairs) after each step.
`a(n)` is the reduced length after `n` iterations, with `a(0) = 1`.

## Terms

`1, 4, 16, 46, 118, 298, 754, 1906, 4810, 12130, 30586, 77122, 194458,
490306, 1236250, 3117058, ...`

The first 16 terms above were computed by direct free reduction
(Python, `seq521.py`); J (`seq521.ijs`) independently reproduced the
first 13 terms.

## Proved recurrence

For every `n >= 4`,

`a(n) = 4a(n-1) - 5a(n-2) + 4a(n-3) - 2a(n-4)`.

This was proved on 2026-12-30 by a boundary certificate: cancellation
between adjacent length-4 blocks is at most 2 letters, and the total
trim of any block is at most 3, so no block vanishes and boundary
cancellations do not cascade. Pair counts grouped by cancellation
class (0, 1, 2) then obey a finite linear system. The onset is exactly
`n = 4`: the formula first computes `a(4) = 118` from
`a(0..3) = 1, 4, 16, 46`. The recurrence order is exactly 4
(Hankel determinant 1728).

The characteristic polynomial factors as
`(x-1)(x^3-3x^2+2x-2)`; its largest root is approximately
`2.5213797068`, the growth rate. Terms beyond `a(15)` generated from
this recurrence are therefore exact, and were independently checked
against direct reduction. The same boundary-certificate template
certified 361 of the 604 scanned candidates (110 with a later onset);
the remaining 243 fitted recurrences are still conjectures.

## Cancellation amount

Expanding a reduced word of length `L` gives `4L` letters before
reduction, so `4a(i)-a(i+1)` letters cancel at step `i`.
Summed over the steps producing `a(1)..a(14)`, the total number of
cancelled letters is `1,201,416` — the largest cancellation amount
among the 604 signed L-system candidates scanned in this project.

## Originality check (2026-12-27)

OEIS search (JSON endpoint) returned no match for the first
6, 8, 10, 12, 15 and 16 terms, nor for 10-term windows starting at
`a(1)`, `a(2)` and `a(3)`, nor for 14 terms starting at `a(1)`.
This is evidence of novelty, not proof: a transform or a differently
offset known sequence could still exist. See `originality-check.md`.

Note: starting the same morphism from `B` instead of `A` gives
`1, 4, 14, 42, 110, 278, ...` (candidate id 337 in the same scan),
so the two candidates are siblings, not independent discoveries.

## Code

- `seq521.py` — Python, direct reduction (16 terms) + recurrence
  extension; tested, outputs agree.
- `seq521.ijs` — J 9.6, direct reduction (13 terms); tested.
- `seq521.wl` — Wolfram Language version; **not yet tested** because
  the local Wolfram Engine activation is broken. Do not cite it as
  tested until it has been run.

## Status

Not submitted to OEIS yet; originality will be rechecked immediately
before submission. Queue position: after A398828 (pending approval),
the triangle sequence, the prime-pair package and the
constant-deviation sequence.

The proved recurrence was published on 2026-12-31:
[Wolfram Community](https://community.wolfram.com/t/signed-l-system-sequence-521/28960/5),
[Reddit r/CasualMath](https://www.reddit.com/r/CasualMath/comments/1yy2su9/signed_lsystem_sequence_521_recurrence_now_proved/),
and the FoxCode Facebook page.

Prepared with AI assistance and human review.
