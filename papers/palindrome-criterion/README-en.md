# When Does Reduction Commute with a Signed Substitution? A Palindrome Criterion

**Status:** accomplished work — published in Wolfram Community Ideas on 27 December 2026.  
**Wolfram Community:** https://community.wolfram.com/t/when-does-reduction-commute-with-a-signed-substitution-a-palindrome-criterion/28962  
**Related sequence:** [Signed L-system sequence 521](https://github.com/x-code000/my-paper/tree/main/sequences/sequence-521)

![Palindrome criterion](palindrome-criterion.png)

## Result

A signed L-system substitutes letters and then freely reduces inverse pairs such as `Aa`, `aA`, `Bb`, and `bB`, where a lowercase letter denotes the inverse of the corresponding uppercase letter.

Let `tau` be a substitution extended to words by concatenation, with the order-preserving sign-flip rule

```text
tau(a) = flip(tau(A))
```

Here `flip` inverts every letter but does not reverse their order. Let `red(w)` denote free reduction.

**Criterion.** The equality

```text
red(tau(w)) = red(tau(red(w)))
```

holds for every word `w` if and only if `red(tau(A))` is a palindrome for every generator `A`.

## Why it holds

Everything turns on one inverse pair `Aa`. Put `u = red(tau(A))`. Since flipping preserves cancellations, `red(tau(a)) = flip(u)`, so the pair reduces to `u flip(u)`. This is empty exactly when `flip(u)` equals the group inverse `flip(reverse(u))`, which is equivalent to `u = reverse(u)`. Conversely, when every generator image satisfies the palindrome condition, deleting an inverse pair before substitution does not change the reduced result; free reduction is confluent.

## Tested examples

Palindromic images `A -> ABA` and `B -> aBa` satisfy the equality for all words of length at most 6 over `A, a, B, b`:

```python
good = make_tau({"A": "ABA", "B": "aBa"})
holds(good)
```

Result:

```text
True
```

The sequence-521 rules `A -> BAbb` and `B -> BBAA` are not palindromic, so reduction order matters:

```python
bad = make_tau({"A": "BAbb", "B": "BBAA"})
red(bad("Aa")), red(bad(red("Aa")))
```

Result:

```text
("BAbbbaBB", "")
```

Therefore, for sequence 521, substitution must come first and free reduction must be applied after each generation.

The included Python and Wolfram Language checks were actually run. The Wolfram Language check gives:

```wolfram
{red["ABAaba"], red["BAbbbaBB"]}
```

Result:

```text
{"", "BAbbbaBB"}
```

## Honest scope and prior art

This is an elementary criterion, presented as a clean formulation and a practical test for signed L-systems, not as a claim of a new field or a major discovery. Palindromic automorphisms of free groups were introduced by D. J. Collins in 1995. Related work includes Kassel and Reutenauer's palindromization map for the free group (2008). Pointers to earlier formulations are welcome.

## Files

- `palindrome_criterion.py` — tested Python check.
- `palindrome.wl` — tested Wolfram Language check.
- `palindrome-criterion.png` — graphic comparing a palindromic image with sequence 521.
- `README-ar.md` — Arabic version.

## Disclosure

This work was prepared with AI assistance and was human-edited and verified before publication.
