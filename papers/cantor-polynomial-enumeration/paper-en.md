# Enumerating Integer Polynomials: A Cantor Zigzag Idea, Completed

**Author:** Ismail Al Ali (FoxCode) — independent mathematics researcher
**Date:** 23 December 2026
**Companion code:** [`cantor_zigzag_polynomials.py`](cantor_zigzag_polynomials.py) (tested, see §6)
**Arabic version:** [`paper-ar.md`](paper-ar.md)

## Abstract

The set $\mathbb{Z}[x]$ of polynomials with integer coefficients is
countable — a classical fact. This note starts from a diagonal
("Cantor zigzag") enumeration idea, examines exactly what the original
formulation does and does not cover, and completes it into an explicit,
computable bijection between the positive integers and $\mathbb{Z}[x]$,
including negative and zero coefficients and the constant term. We give
a full proof, a cost analysis, and a quantitative comparison of index
distortion against Gödel prime encoding, Morton bit-interleaving, and
height-ordered (Cantor shell) enumeration. The components are all
classical; the value is educational and methodological: an explicit,
tested, invertible numbering whose index size is logarithmic in the
coefficient magnitudes.

## 1. The original zigzag formulation and its exact scope

The diagonal pairing itself is correct: it is a bijection between pairs
$(r,c)$ of nonnegative integers and positive integers $N$, via
$S=r+c$ and

$$N=\frac{S(S+1)}2+r+1\ (S\ \text{odd}),\qquad
  N=\frac{S(S+1)}2+c+1\ (S\ \text{even}),$$

with an explicit inverse (in code, integer `isqrt` is used instead of a
floating square root, which loses precision for large $N$; e.g.
$N=100\mapsto(r,c)=(8,5)$).

The row $r$ encodes the support structure in binary: bit $e-1$ signals
the term $x^e$ (row 1 for $x$, 2 for $x^2$, 3 for $x^2+x$, 4 for $x^3$,
8 for $x^4$). Every nonempty finite set of positive exponents has
exactly one row. This part is sound and elegant.

But the actual scope is much narrower than "all polynomials":

- Row 0 gives only the nonnegative constants $0,1,2,\dots$
- Rows $r\ge1$ give polynomials with **no constant term at all**, whose
  coefficients on their support are all strictly positive ($\ge1$).
- Hence $x+1$ and $2x^2+4x+1$ do not occur, nor does any negative
  coefficient or negative constant.
- The single column $c$ must encode a tuple of $k$ positive
  coefficients, where $k$ is the number of support terms. The original
  text lists the pair order $(1,1),(1,2),(2,1),\dots$ but gives no
  general formula for $k$-tuples or its inverse; without a complete
  definition there is no complete encode/decode pair and no proof.

If the column encoding were completed (e.g. by iterated Cantor
pairing), the formulation would correctly enumerate the subset:
nonnegative constants, and constant-free polynomials with positive
coefficients. No more.

## 2. A complete bijection between positive integers and $\mathbb{Z}[x]$

We enumerate **all** integer polynomials, including negative and zero
coefficients and the constant term, with no repetition and no omission.

**Representation.** $[a_0,\dots,a_d]$ means
$a_0+a_1x+\cdots+a_dx^d$, in canonical form $a_d\ne0$; the zero
polynomial is $[0]$.

**Encoding.**
1. $N=1$ for the zero polynomial.
2. For a nonzero polynomial of degree $d$, convert coefficients to
   nonnegative integers by sign-zigzag:
   - lower coefficients $i<d$: $b_i=2a_i$ if $a_i\ge0$, and
     $b_i=-2a_i-1$ if $a_i<0$
     (order $0,-1,1,-2,2,\dots\mapsto0,1,2,3,4,\dots$);
   - leading coefficient $a_d\ne0$: $b_d=2a_d-2$ if $a_d>0$, and
     $b_d=-2a_d-1$ if $a_d<0$
     (order $1,-1,2,-2,\dots\mapsto0,1,2,3,\dots$).

   The nonzero variant guarantees no non-canonical image with a zero
   leading coefficient ever appears.
3. Bit-interleave $b_0,\dots,b_d$ into one number $T$ (Morton order):
   bit $j$ of $b_i$ goes to position $j(d+1)+i$.
4. Pack the pair $(d,T)$ as $M+1=2^d(2T+1)$, then set $N=M+2$.

**Decoding** reverses the steps: from $N>1$, the degree is the 2-adic
valuation $d=v_2(N-1)$, then $T=((N-1)/2^d-1)/2$, the $b_i$ are
extracted from their bit positions, and sign-zigzag is inverted.

## 3. Proof of bijectivity

Each step is a bijection on its domain:

- Sign-zigzag is a bijection $\mathbb{Z}\to\mathbb{N}_0$, and its
  nonzero variant is a bijection $\mathbb{Z}\setminus\{0\}\to\mathbb{N}_0$
  (both are explicit with explicit inverses, checked case by case on
  sign and parity).
- Bit-interleaving at fixed length $d+1$ is a bijection
  $\mathbb{N}_0^{d+1}\to\mathbb{N}_0$, because the bit positions are
  partitioned without overlap or gaps among the components: every
  position $p$ belongs to component $p\bmod (d+1)$ alone, at bit index
  $\lfloor p/(d+1)\rfloor$. De-interleaving is the exact inverse.
- Packing $(d,T)\mapsto 2^d(2T+1)$ is a bijection
  $\mathbb{N}_0^2\to\{1,2,3,\dots\}$, because every positive integer is
  uniquely a power of two times an odd number.
- Canonical form is unique: every nonzero polynomial has exactly one
  degree $d$ and one leading coefficient $a_d\ne0$, so the tuple
  $(a_0,\dots,a_d)$ is unique; trailing zeros cannot create a second
  representation because the leading coefficient is encoded through the
  nonzero zigzag.

A composition of bijections is a bijection; together with $N=1$
reserved for the zero polynomial, we obtain a complete bijection
between the positive integers and $\mathbb{Z}[x]$: no repetition, no
omission. ∎

**Efficiency note.** Always $d\le\log_2 N$, so decoding never invents
an astronomically large degree. The bit-length of $N$ is about
$d+(d+1)\cdot\max_i \text{bits}(b_i)$: logarithmic in the coefficient
magnitudes, not unary.

**Examples** (from actually running the code):
- First 20: $1\to0$, $2\to1$, $3\to x$, $4\to-1$, $5\to x^2$, $6\to2$,
  $7\to x-1$, $8\to-2$, $9\to x^3$, $10\to3$, $11\to-x$, $12\to-3$,
  $13\to x^2-1$, $14\to4$, $15\to-x-1$, $16\to-4$, $17\to x^4$,
  $18\to5$, $19\to x+1$, $20\to-5$.
- $x+1\leftarrow19$; $-x^2+2x-3\leftarrow1581$; $6x^4\leftarrow16793617$.
- $N=2^{100}+12345$ decodes to $x^3-3x-8388611$ and re-encodes to $N$.

## 4. Cost analysis

Let $d$ be the degree and $B=\max_i \text{bits}(b_i)$ the largest
coefficient bit-length after zigzag ($B\approx\log_2\max|a_i|+1$).

- **Index size:** $\text{bits}(N)=\Theta(d+(d+1)B)$. For dense
  polynomials this is within a constant factor of the information
  content $(d+1)B$; the overhead is the degree packing ($d$ bits) and
  Morton spreading, which at most doubles the span when one coefficient
  dominates.
- **Encoding/decoding time:** the reference implementation is
  bit-by-bit, $O(dB)$ bit operations with big-integer shifts of size
  $O(dB)$ bits; in practice it round-trips thousands of polynomials,
  including degree 1000 and coefficients up to $10^6$, in well under a
  second (see §6). A production version would use word-level Morton
  masks, but correctness does not depend on that.
- **Decoding safety:** $d=v_2(N-1)\le\log_2 N$, so a hostile or random
  $N$ cannot force allocation of an enormous coefficient list beyond
  $O(\log N)$ entries, each of $O(\log N)$ bits.

## 5. Index distortion: this numbering vs. known numberings

Define the height $H(p)=\max(d,\max_i|a_i|)$. A "fair" enumeration
would give polynomials of height $\le H$ indices comparable to their
count. No explicit bijection is perfectly fair; the table below
(measured with the companion code) shows how this numbering distorts.

| polynomial | height $H$ | index $N$ | bits of $N$ |
|---|---:|---:|---:|
| $100$ | 100 | 398 | 9 |
| $100x$ | 100 | 164003 | 18 |
| $x^{10}$ | 10 | 1025 | 11 |
| $x^{20}$ | 20 | 1048577 | 21 |
| $x^{20}+1$ | 20 | 4398047559681 | 43 |
| dense degree 10, coeffs $\le2$ | 10 | 2207849419777 | 42 |
| dense degree 20, all coeffs $1$ | 20 | 4611681620381925377 | 62 |
| $-x^2+2x-3$ | 3 | 1581 | 11 |

Counting all canonical polynomials of height $\le H$ against the
largest index they receive under this numbering:

| $H$ | count of polys, height $\le H$ | max index | ratio |
|---:|---:|---:|---:|
| 1 | 9 | 27 | 3.0 |
| 2 | 125 | 1829 | 14.6 |
| 3 | 2401 | 63369 | 26.4 |
| 4 | 59049 | 16269841 | 275.5 |

Reading: constants are numbered almost optimally ($N\approx4|a|$);
pure powers $x^d$ get $N\approx2^d$, exponential in height; dense
polynomials pay the Morton spread. The numbering favours small degree
and small coefficients, in that order.

**Comparison with known numberings.**

- **Gödel prime encoding** $\prod p_i^{b_i}$: index bit-length is
  $\sum b_i\log_2 p_i$, i.e. *unary* in the coefficient magnitudes —
  exponentially larger indices than here. Its virtue is logical
  (arithmetization), not compactness.
- **Iterated Cantor pairing:** each pairing roughly doubles bit-length,
  so a $(d+1)$-tuple costs exponential-in-$d$ bits. The diagonal idea
  is the same spirit as §1, but naive iteration is far more distorting
  than Morton interleaving.
- **Height-ordered (Cantor shell) enumeration:** list polynomials by
  increasing height, lexicographically within a shell. This is the
  fairest by construction — index $\approx$ count of height $\le H$ —
  but computing the index of a given polynomial, or the polynomial at a
  given index, requires counting shells, which is far more expensive
  than the closed-form encode/decode here.
- **This numbering:** closed-form both ways, logarithmic in coefficient
  magnitude, at the price of the distortion table above.

**Sparse/dense hybrid (honest status).** Sparse polynomials such as
$x^{20}+1$ are penalised because Morton interleaving reserves bit
lanes for all $d+1$ coefficients, mostly zero. A sparse encoding of
(exponent, coefficient) pairs would be much smaller for such inputs,
and a tagged choice $\min(\text{sparse},\text{dense})$ would give a
more compact *injection*. But it would no longer be a bijection onto
all positive integers: the image would have gaps, and restoring
surjectivity requires ranking the image, which is not closed-form.
We therefore present the hybrid only as a possible compact injection,
not as an improved enumeration. Claiming otherwise would be dishonest.

## 6. Testing (code was run before publication)

`cantor_zigzag_polynomials.py` was executed before this note was
written; all tests passed in about 0.38 s:

- Round trip $N\to$ polynomial $\to N$ for the first 5000 integers,
  with all 5000 polynomials distinct.
- Round trip polynomial $\to N\to$ polynomial for every canonical
  polynomial of degree $\le4$ with coefficients in $[-3,3]$: 16807
  polynomials.
- 2000 random polynomials of degree $\le11$ with coefficients up to
  $10^6$, a degree-1000 polynomial, and a degree-52 example with
  coefficients $\sim10^6$ (index of 1115 bits).
- The original zigzag pairing round-trips for the first 5000 integers,
  and $N=100\mapsto(8,5)$.

Tests support the implementation; the proof in §3 is what establishes
the bijection for all inputs.

## 7. Originality, honestly

Countability of $\mathbb{Z}[x]$ is classical in any set-theory course
(a countable union of finite-dimensional pieces), as is the resulting
countability of algebraic numbers. Explicit encodings are classical
too: Gödel prime encoding, iterated Cantor pairing, and Morton/Z-order
bit-interleaving in computing. The construction here is a clean
composition of known components, with the practical merits of
logarithmic index size in the coefficients and degree bounded by
$\log_2 N$, in the zigzag spirit of the original idea. There is no new
mathematics; the value is educational/methodological — turning an
enumeration intuition into an explicit, provable, tested bijection,
with its distortion measured rather than hidden. It is suitable as
teaching material or as an introduction to encoding research, not as a
research claim by itself.

## References (background)

- Cantor's diagonal argument and pairing function (classical).
- Gödel numbering / arithmetization (classical logic).
- Morton order (Z-order curve), bit interleaving (classical computing).
- Countability of $\mathbb{Z}[x]$ and of algebraic numbers (standard
  set theory / algebra texts).

## J code (tested with J 9.6)

Coefficient lists are $[a_0,\dots,a_d]$. The verbs `enc` and `dec` implement the bijection of §2; they were run before publication and round-trip the first 500 positive integers, with `enc 1 1` giving 19 ($x+1$), `enc _3 2 _1` giving 1581 ($-x^2+2x-3$), and `enc 0 0 0 0 6` giving 16793617 ($6x^4$).

```j
zig=: 3 : '(2*|y)-(y<0)'
lead=: 3 : '((2*|y)-2)+(y<0)'
enc=: 3 : 0
if. 0=+/|y do. 1 return. end.
d=. <:#y
b=. (zig }:y),lead {:y
B=. 1+<.2^.(>./b,1)
bits=. 0< (2^i.B) (17 b.)/ b
T=. 2x #. |. ,bits
1x+(2x^d)*(1+2*T)
)
dec=: 3 : 0
if. 1=y do. 0 return. end.
n=. <:y
d=. 0
while. 0=2|n do. n=.n%2 [ d=.d+1 end.
T=. <.n%2
k=.1+d
bits=. #: T
pad=. (k*>. (#bits)%k)-#bits
bits=. (pad#0),bits
bm=. |. |: ((((#bits)%k),k) $ bits)
b=. 2 #. bm
a=. (3 : '(1-2*(2|y))*<.(y+2|y)%2')"0 }:b
la=. <. -: 2+{:b
if. 2|{:b do. la=. -la end.
a,la
)
echo enc 1 1
echo enc _3 2 _1
echo enc 0 0 0 0 6
echo dec 19
echo dec 1581
echo <@dec"0 ]1+i.20
echo +/ (enc@dec)"0 ]1+i.500
echo +/ (1+i.500)=(enc@dec)"0 ]1+i.500
exit 0
```

## Mathematica / Wolfram Language code (tested)
```wolfram
zigzag[a_] := If[a >= 0, 2 a, -2 a - 1];
unzigzag[b_] := If[EvenQ[b], b/2, -(b + 1)/2];
zigzagNonzero[a_] := If[a > 0, 2 a - 2, -2 a - 1];
unzigzagNonzero[b_] := If[EvenQ[b], b/2 + 1, -(b + 1)/2];
interleave[seq_] := Module[{k = Length[seq]},
  Sum[If[BitGet[seq[[i]], j] == 1, 2^(j k + i - 1), 0],
    {i, k}, {j, 0, Max[IntegerLength[#, 2] & /@ seq]}]];
deinterleave[t_, k_] :=
  Table[Sum[If[BitGet[t, j k + i - 1] == 1, 2^j, 0],
    {j, 0, IntegerLength[t, 2]}], {i, k}];
encode[c_List] := Module[{cc = c, d, seq},
  While[Length[cc] > 1 && Last[cc] == 0, cc = Most[cc]];
  If[cc == {0}, 1,
    d = Length[cc] - 1;
    seq = Join[zigzag /@ Most[cc], {zigzagNonzero[Last[cc]]}];
    2^d (2 interleave[seq] + 1) + 1]];
decode[n_] := If[n == 1, {0},
  Module[{d = IntegerExponent[n - 1, 2], t, seq},
    t = ((n - 1)/2^d - 1)/2;
    seq = deinterleave[t, d + 1];
    Join[unzigzag /@ Most[seq], {unzigzagNonzero[Last[seq]]}]]];
{Table[decode[n], {n, 1, 20}],
 encode /@ {{0}, {1}, {-1}, {1, 1}, {-3, 2, -1}, {0, 0, 0, 0, 6}},
 decode /@ {100, 10^6},
 And @@ Table[encode[decode[n]] == n, {n, 1, 5000}]}
```
