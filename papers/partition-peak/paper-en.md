# The Peak of the Partition Distribution by Number of Parts

**FoxCode — Independent Mathematics Researcher**

## Observation

For each n, count the partitions of n by their number of parts. For n = 19 the
distribution is {1, 9, 30, 54, 70, 71, 65, 52, 41, 30, 22, 15, 11, 7, 5, 3, 2, 1, 1}.
It rises to a single peak and then falls. Read from the right, every row ends
with the same stable tail 1, 1, 2, 3, 5, 7, 11, ... — the partition numbers
themselves — because partitions with many parts are near all-ones, and only the
small excess over ones is being partitioned.

## Derived sequences (computed to n = 500, row sums checked against p(100) and p(200))

- Peak value: 1, 1, 1, 2, 2, 3, 4, 5, 7, 9, 11, 15, 18, 23, 30, 37, 47, 58, 71, 90, 110, 136, ...
- Peak position (least k attaining the peak): 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 4, 4, 5, 5, 5, 6, ...
- Median number of parts: 1, 1, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 5, 6, ...

The peak position is 18 at n = 100, 28 at n = 200, and 52 at n = 500.

## Honest status

These are classical objects, verified against OEIS on 23 December 2026:
peak value = A002569, peak position = A026819 / A046155, median terms match
A163563. The triangle itself is A008284. This note documents the observation
and tested code; it does not claim a new sequence.

## Code (all tested before upload)

- `partition_peak.py` — Python dynamic programming.
- `partition_peak.ijs` — J dynamic programming.
- `partition_peak.wl` — Mathematica / Wolfram Language.
