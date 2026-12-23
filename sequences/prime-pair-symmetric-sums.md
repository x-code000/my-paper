# Symmetric prime-pair sums

a(n) = number of distinct values of prime(i) + prime(n+1-i), 1 <= i <= n
(antidiagonal sums of the prime addition table over the first n primes).

Terms n=1..30: 1,1,2,2,2,3,3,3,3,3,4,3,5,6,6,6,6,6,6,5,8,7,7,8,8,7,9,8,8,7
a(100)=27, a(200)=48, a(500)=119, a(1000)=210, a(10000)=1982.
Computed in J first, verified in Python (sieve + brute force to n=200); b-file to n=10000 prepared.

Example: a(8)=3, sums 2+19=21, 3+17=20, 5+13=18, 7+11=18.

Parity: for n>=2 the only odd sum is 2+prime(n); hence a(n)=1 iff n<=2.

Upper bound: limsup a(n)/n <= (log 2)/2. The even sums lie in an interval of
length n*log(2)+o(n), using prime(k)=k*(log k+log log k-1)+o(k) and convexity
of x*(log x+log log x-1). (prime(k) ~ k log k alone is not enough.)

Collision identity: s(i+1)-s(i) = (prime(i+1)-prime(i)) - (prime(n+1-i)-prime(n-i)).

Code (Python):
```python
from sympy import prime
def a(n):
    return len({prime(i) + prime(n+1-i) for i in range(1, n+1)})

print([a(n) for n in range(1, 31)])
```
Code (J, tested with J 9.6):
```j
a=: 3 : 0
p=. p: i. y
s=. p + |. p
# ~. s
)
```

Evaluation 23 Dec 2026: ChatGPT overall 5.8, OEIS 8; Claude 4.5, OEIS 6; Qwen4-Max 4.5, OEIS 8.
OEIS submission package prepared; queued after A398828 and the triangle sequence. Not yet submitted.
Crossrefs: A000040, A049880, A061781.

## Mathematica / Wolfram Language (tested)
```wolfram
a[n_] := Length[Union[Table[Prime[i] + Prime[n + 1 - i], {i, n}]]];
{Table[a[n], {n, 1, 30}], a /@ {100, 200, 500, 1000, 10000}}
```
