# Stable Permutation Structures in the Direct Limit

**FoxCode — Independent Mathematics Researcher**

## Observation

Take the descending number n...21 and subtract every permutation of 1..n read
as a decimal number. All differences are multiples of 9. Dividing by 9, the
sorted lists are:

- n=3: 0, 1, 10, 12, 21, 22
- n=4: 0, 1, 10, 12, 21, 22, 100, 101, 120, 123, ..., 343
- n=5: the same beginning, ending at 4664.

Each list contains the previous one: fixing the largest digit first embeds the
n-structure into the (n+1)-structure unchanged. The small differences are
therefore stable forever, and the lists converge to one infinite limit set
0, 1, 10, 12, 21, 22, 100, 101, 120, 123, 131, 133, 210, ...

## Interpretation

This is the direct limit of the symmetric groups: all finite permutations live
inside the single infinite group of permutations of the natural numbers moving
only finitely many points. The code turns that abstract structure into stable
decimal numbers. The largest difference divided by 9 is
0, 1, 22, 343, 4664, 58985, 713306, 8367627, ... and the number of distinct
differences is n! (verified to n=8).

## Honest status

Verified against OEIS on 23 December 2026: the largest difference is A083449
and the limit-set terms match A215940. This note records the structural idea
and tested code; it does not claim a new sequence.

## Code (all tested before upload)

- `permutation_limit.py`, `permutation_limit.ijs`, `permutation_limit.wl`.
