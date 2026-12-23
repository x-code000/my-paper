"""Bijection between positive integers and Z[x] (integer polynomials).

Coefficients are lists low-to-high: [a0, a1, ..., ad] means
a0 + a1*x + ... + ad*x^d.  Canonical form: ad != 0, except zero = [0].

Encoding
--------
N = 1 is the zero polynomial.  For a nonzero polynomial of degree d,
form naturals (nonnegative integers)
  b_i = zigzag(a_i)         for i < d   (0,-1,1,-2,2,... -> 0,1,2,3,4,...)
  b_d = zigzag_nonzero(a_d)             (1,-1,2,-2,... -> 0,1,2,3,...)
Bit-interleave b_0..b_d into T (bit j of b_i goes to position
j*(d+1)+i), then pack the pair (d, T) as M + 1 = 2^d * (2T + 1)
(unique by the 2-adic valuation), and set N = M + 2.  Every step is
a bijection; decoding extracts the bits back.  Note d <= log2(N),
so decoding never invents an astronomically large degree.
"""
from math import isqrt


def zigzag(a: int) -> int:
    """Z -> N0: 0,-1,1,-2,2,... maps to 0,1,2,3,4,..."""
    return 2 * a if a >= 0 else -2 * a - 1


def unzigzag(b: int) -> int:
    return b // 2 if b % 2 == 0 else -(b + 1) // 2


def zigzag_nonzero(a: int) -> int:
    """Z\\{0} -> N0: 1,-1,2,-2,... maps to 0,1,2,3,..."""
    assert a != 0
    return 2 * a - 2 if a > 0 else -2 * a - 1


def unzigzag_nonzero(b: int) -> int:
    return b // 2 + 1 if b % 2 == 0 else -(b + 1) // 2


def interleave(seq) -> int:
    """Bit-interleave a nonempty list of naturals (Morton order)."""
    k, out = len(seq), 0
    for i, b in enumerate(seq):
        j = 0
        while b:
            if b & 1:
                out |= 1 << (j * k + i)
            b >>= 1
            j += 1
    return out


def deinterleave(t: int, k: int):
    """Inverse of interleave for a sequence of length k."""
    seq = [0] * k
    pos = 0
    while t:
        if t & 1:
            seq[pos % k] |= 1 << (pos // k)
        t >>= 1
        pos += 1
    return seq


def canonical(coeffs):
    coeffs = list(coeffs)
    while len(coeffs) > 1 and coeffs[-1] == 0:
        coeffs.pop()
    return coeffs or [0]


def encode(coeffs) -> int:
    coeffs = canonical(coeffs)
    if coeffs == [0]:
        return 1
    d = len(coeffs) - 1
    seq = [zigzag(a) for a in coeffs[:-1]] + [zigzag_nonzero(coeffs[-1])]
    return (1 << d) * (2 * interleave(seq) + 1) + 1


def decode(n: int):
    assert n >= 1
    if n == 1:
        return [0]
    m1 = n - 1
    d = (m1 & -m1).bit_length() - 1  # 2-adic valuation of n-1
    t = ((m1 >> d) - 1) // 2
    seq = deinterleave(t, d + 1)
    return [unzigzag(b) for b in seq[:-1]] + [unzigzag_nonzero(seq[-1])]


def format_poly(coeffs) -> str:
    coeffs = canonical(coeffs)
    if coeffs == [0]:
        return "0"
    terms = []
    for i in range(len(coeffs) - 1, -1, -1):
        a = coeffs[i]
        if a == 0:
            continue
        mag = "" if abs(a) == 1 and i > 0 else str(abs(a))
        var = "" if i == 0 else ("x" if i == 1 else f"x^{i}")
        terms.append(("-" if a < 0 else "+", mag + var))
    out = ("-" if terms[0][0] == "-" else "") + terms[0][1]
    for sign, body in terms[1:]:
        out += f" {sign} {body}"
    return out


# --- Original email's zigzag pairing N0^2 -> positive integers ---
def zigzag_pair(r: int, c: int) -> int:
    s = r + c
    return s * (s + 1) // 2 + (r if s % 2 else c) + 1


def zigzag_unpair(n: int):
    assert n >= 1
    s = (isqrt(8 * n - 7) - 1) // 2
    while (s + 1) * (s + 2) // 2 < n:
        s += 1
    while s * (s + 1) // 2 >= n:
        s -= 1
    k = n - s * (s + 1) // 2 - 1
    return (k, s - k) if s % 2 else (s - k, k)


if __name__ == "__main__":
    import itertools, random

    # 1) Round trip N -> poly -> N, first 5000, and uniqueness
    seen = set()
    for n in range(1, 5001):
        p = decode(n)
        assert encode(p) == n, (n, p)
        seen.add(tuple(p))
    assert len(seen) == 5000

    # 2) Round trip poly -> N -> poly: all small polys + random larger
    count = 0
    for d in range(0, 5):
        for coeffs in itertools.product(range(-3, 4), repeat=d + 1):
            if d > 0 and coeffs[-1] == 0:
                continue
            assert decode(encode(list(coeffs))) == list(coeffs)
            count += 1
    rng = random.Random(20261223)
    for _ in range(2000):
        d = rng.randrange(0, 12)
        coeffs = [rng.randrange(-10**6, 10**6 + 1) for _ in range(d)]
        coeffs.append(rng.choice([-1, 1]) * rng.randrange(1, 10**6 + 1))
        assert decode(encode(coeffs)) == coeffs
    assert decode(encode([0])) == [0]
    tall = [rng.randrange(-100, 101) for _ in range(1000)] + [5]
    assert decode(encode(tall)) == tall

    # 3) Original zigzag pairing round trip
    for n in range(1, 5001):
        r, c = zigzag_unpair(n)
        assert zigzag_pair(r, c) == n
    assert zigzag_unpair(100) == (8, 5)

    # 4) Examples
    print("first 20:", [(n, format_poly(decode(n))) for n in range(1, 21)])
    for coeffs in ([0], [1], [-1], [1, 1], [-3, 2, -1], [0, 0, 0, 0, 6]):
        print(format_poly(coeffs), "->", encode(coeffs))
    for n in (100, 10**6, 10**12, 2**100 + 12345):
        p = decode(n)
        assert encode(p) == n
        print(n, "->", format_poly(p))
    big = [10**6, -999983] + [0] * 50 + [7]
    print("deg-52 example bits:", encode(big).bit_length(),
          "roundtrip:", decode(encode(big)) == big)
    print(f"ALL TESTS PASSED (small polys checked: {count})")
