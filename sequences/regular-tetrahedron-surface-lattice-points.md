# OEIS draft: lattice points on the surface of an expanding regular tetrahedron

**Author:** Ismail Al Ali

## Name
Number of integer lattice points on the surface of the regular tetrahedron centered at the origin with horizontal base, apex on the z-axis, and inradius n.

## Data (offset 1)
13, 39, 100, 164, 273, 376, 498, 673, 833, 1058, 1256, 1471, 1766, 2018, 2361, 2653, 3042, 3373, 3719, 4178

## Comments
The tetrahedron (the 3-dimensional simplex) has apex (0, 0, 3n) and base vertices (0, 2*sqrt(2)*n, -n), (sqrt(6)*n, -sqrt(2)*n, -n) and (-sqrt(6)*n, -sqrt(2)*n, -n) in the plane z = -n. Its inradius is n, and as n grows it expands about the origin. a(n) counts the integer lattice points lying exactly on its surface (its four triangular faces).

The three sloping faces contain no lattice point other than the apex: their plane equations involve sqrt(2) and sqrt(6), and an integer point on one of them other than (0, 0, 3n) would force a rational relation among 1, sqrt(2), sqrt(3) and sqrt(6). All remaining surface lattice points lie in the base plane z = -n, inside or on the base triangle. Hence a(n) = 1 + #{(x, y) integers: -sqrt(2)*n <= y <= 2*sqrt(2)*n, |x| <= (2*sqrt(2)*n - y)/sqrt(3)}.

## Formula
a(n) = 1 + Sum_{y=ceil(-sqrt(2)*n)}^{floor(2*sqrt(2)*n)} (2*floor((2*sqrt(2)*n - y)/sqrt(3)) + 1).
a(n) ~ 6*sqrt(3)*n^2.

## Example
n = 1: the base plane z = -1 contributes 12 lattice points and the apex (0, 0, 3) one more, so a(1) = 13.

## Python
```python
import math

def a(n):
    total = 1  # apex
    for y in range(math.ceil(-math.sqrt(2) * n), math.floor(2 * math.sqrt(2) * n) + 1):
        xmax = math.floor((2 * math.sqrt(2) * n - y) / math.sqrt(3))
        total += 2 * xmax + 1
    return total

print([a(n) for n in range(1, 21)])
```

## Keywords
nonn

## J (tested with J 9.6)
```j
a=: 3 : 0
n=.y
lo=. >. -n*%:2
yy=. lo+i.1+(<.2*n*%:2)-lo
1++/1+2*<.((2*n*%:2)-yy)% %:3
)
echo a"0 ]1+i.20
```

## Mathematica / Wolfram Language (tested)
```wolfram
a[n_] := 1 + Sum[2 Floor[(2 Sqrt[2] n - y)/Sqrt[3]] + 1,
  {y, Ceiling[-Sqrt[2] n], Floor[2 Sqrt[2] n]}];
Table[a[n], {n, 1, 20}]
```
