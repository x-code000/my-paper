# Goldbach geometric moment sequence (draft)

## Definition
For n >= 2, consider the Goldbach partitions of 2n into primes p <= q, p + q = 2n.
Plot each partition as the lattice point (p, q). All these points lie on the line
x + y = 2n and are symmetric about the centre (n, n).
a(n) = sum over Goldbach partitions (p, q) of 2n of (n - p)^2,
i.e. half the sum of the squared distances from the centre (n, n) to the
partition points (p, q), since that squared distance is 2*(n-p)^2.

## Terms (n = 2, 3, ...)
0, 0, 1, 4, 1, 16, 34, 20, 58, 100, 75, 136, 90, 84, 178, 376, 316, 144,
379, 424, 667, 760, 893, 988, 675, 968, 931, 1044, 1158, 928

## Example
n = 10: 20 = 3+17 = 7+13, so a(10) = (10-3)^2 + (10-7)^2 = 49 + 9 = 58.

## Python
```python
from sympy import primerange

def a(n):
    primes = set(primerange(2, 2 * n))
    return sum((n - p) ** 2 for p in range(2, n + 1)
               if p in primes and 2 * n - p in primes)

print([a(n) for n in range(2, 32)])
```


## Notes
- a(n) = 0 iff the only Goldbach partition of 2n is n + n with n prime
  (or n = 2, 3). For n >= 4, a(n) > 0 is implied by Goldbach's conjecture
  together with a partition with p < n; this is not proved in general.
- Related: A002375 (number of Goldbach partitions), A002372 (ordered),
  A303603 (maximum difference q - p).
- OEIS search on 2026-12-21 for these terms found no matching sequence.
- Status: code verified in Google Colab on 2026-12-21 (output matched exactly);
  stored on GitHub as Markdown. Not yet submitted to OEIS (account approval pending).

## J (tested with J 9.6)
```j
a=: 3 : 0
p=.2+i.y-1
+/(*:y-p)*(1 p:p)*1 p:(2*y)-p
)
echo a"0 ]2+i.30
```

Mathematica/Wolfram Language code is pending actual testing on Wolfram Cloud (local engine activation is broken); it is intentionally not included until tested.
