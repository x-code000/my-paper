# OEIS draft: interior lattice points of an expanding equilateral triangle

**Author:** Ismail Al Ali

## Name
Number of integer lattice points strictly inside the equilateral triangle centered at the origin with horizontal base and inradius n.

## Data (offset 1)
4, 17, 42, 77, 122, 177, 242, 319, 406, 503, 610, 729, 856, 995, 1144, 1303, 1472, 1653, 1844, 2045

## Comments
The triangle has vertices (0, 2n), (sqrt(3)*n, -n) and (-sqrt(3)*n, -n). All three vertices are at distance 2n from the origin, the inradius is n, and as n grows the triangle expands about the origin. a(n) counts the integer lattice points in its interior (boundary points excluded).

For each integer y with -n < y < 2n, the interior points at height y are those integers x with |x| < (2n - y)/sqrt(3).

## Formula
a(n) = Sum_{y=-n+1}^{2n-1} (2*ceil((2n-y)/sqrt(3)) - 1).
a(n) ~ 3*sqrt(3)*n^2.

## Example
n = 1: vertices (0, 2), (sqrt(3), -1), (-sqrt(3), -1). The interior lattice points are (0, 0), (-1, 0), (1, 0), (0, 1), so a(1) = 4.

## Python
```python
import math

def a(n):
    total = 0
    for y in range(-n + 1, 2 * n):
        xmax = math.ceil((2 * n - y) / math.sqrt(3)) - 1
        total += 2 * xmax + 1
    return total

print([a(n) for n in range(1, 21)])
```

## Keywords
nonn

## J (tested with J 9.6)
```j
a=: 3 : '+/_1+2*>. (1+i._1+3*y)% %:3'
echo a"0 ]1+i.20
```

## Mathematica / Wolfram Language (tested)
```wolfram
a[n_] := Sum[2 Ceiling[(2 n - y)/Sqrt[3]] - 1, {y, -n + 1, 2 n - 1}];
Table[a[n], {n, 1, 20}]
```
