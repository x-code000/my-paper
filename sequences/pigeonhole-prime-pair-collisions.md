# Pigeonhole + numbers: prime-pair sum collision excess
Definition: a(n)= number of unordered prime pairs p<q<2n minus number of distinct sums p+q.
Terms n=2..21: 0,0,0,0,0,2,2,4,7,7,11,11,11,16,20,20,20,27,27,33 (verified by direct computation).
Cross-check 22-23 Dec 2026 (ChatGPT, Claude, DeepSeek, Qwen4-Max) with detailed 1-10 scoring:
overall ChatGPT 6.4, Claude 4.2, DeepSeek 3.4, Qwen 3.3. Verdict: do not submit to OEIS in this form;
it is a direct transform related to A049880. Promising refinement: D(n), even integers not representable
as p+q with distinct odd primes below 2n. Benefit outside mathematics: none proven.

Refinement D(n) (Qwen proposal): even integers in [8,P+Q] not representable as p+q, distinct odd primes p<q<2n.
Terms n=2..21: 0,0,0,0,0,1,1,1,1,1,1,1,1,3,2,2,2,3,3,3 verified by our computation.
Evaluation: ChatGPT overall 4.3/10, OEIS suitability 7/10; Claude overall 3/10, OEIS 4/10.
Improvements: start n=3, re-index by number of odd primes, study missing set, extend terms, compare A334810.

## Python (tested)
```python
from sympy import primerange

def a(n):
    p = list(primerange(2, 2 * n))
    s = [p[i] + p[j] for i in range(len(p)) for j in range(i + 1, len(p))]
    return len(s) - len(set(s))

def D(n):
    p = list(primerange(3, 2 * n))
    if len(p) < 2:
        return 0
    s = {p[i] + p[j] for i in range(len(p)) for j in range(i + 1, len(p))}
    return sum(1 for e in range(8, p[-1] + p[-2] + 1, 2) if e not in s)

print([a(n) for n in range(2, 22)])
print([D(n) for n in range(2, 22)])
```

## J (tested with J 9.6)
```j
a=: 3 : 0
p=. (p: i.2*y) #~ (p: i.2*y)<2*y
u=. (,</~i.#p) # ,p+/p
(#u)-#~.u
)
echo a"0 ]2+i.20
d=: 3 : 0
p=. (p: i.2*y) #~ ((p: i.2*y)<2*y)*2< p: i.2*y
if. 2>#p do. 0 return. end.
s=. ~. (,</~i.#p) # ,p+/p
e=. 8+2*i. >: <.((+/ _2{.p)-8)%2
# e -. s
)
echo d"0 ]2+i.20
```

## Mathematica / Wolfram Language (tested)
```wolfram
a[n_] := Module[{p = Prime[Range[PrimePi[2 n - 1]]], s},
  s = Flatten[Table[p[[i]] + p[[j]], {i, Length[p]}, {j, i + 1, Length[p]}]];
  Length[s] - Length[Union[s]]];
d[n_] := Module[{p = Select[Prime[Range[PrimePi[2 n - 1]]], # > 2 &], s},
  If[Length[p] < 2, 0,
    s = Union[Flatten[Table[p[[i]] + p[[j]], {i, Length[p]}, {j, i + 1, Length[p]}]]];
    Length[Complement[Range[8, Last[p] + p[[-2]], 2], s]]]];
{Table[a[n], {n, 2, 21}], Table[d[n], {n, 2, 21}]}
```
