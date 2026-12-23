# Regular tetrahedron expanding symmetrically about the origin

**Author:** Ismail Al Ali

Vertices: (n, n, n), (n, -n, -n), (-n, n, -n), (-n, -n, n).
All four vertices are at the same distance sqrt(3)*n from the center (the origin), and every edge has length 2*sqrt(2)*n, so the tetrahedron is regular and expands uniformly about its center.

The four faces lie in the planes x+y+z = -n, x-y-z = -n, -x+y-z = -n and -x-y+z = -n.

Number of integer lattice points on its surface:
a(n) = 8*n^2 + 2
10, 34, 74, 130, 202, 290, 394, ...

Each face is a lattice triangle with (2n+1)(n+1) lattice points; the four faces share six edges of 2n+1 points each and four vertices, giving 4(2n+1)(n+1) - 6(2n+1) + 4 = 8n^2 + 2.

Unlike the horizontal-base orientation, every face and every edge here carries lattice points symmetrically, and the count is a simple quadratic polynomial.

## Python
```python
def a(n):
    return 8 * n * n + 2

print([a(n) for n in range(1, 8)])
```

## J (tested with J 9.6)
```j
a=: 3 : '2+8**:y'
echo a"0 ]1+i.7
```

## Mathematica / Wolfram Language (tested)
```wolfram
a[n_] := 8 n^2 + 2;
Table[a[n], {n, 1, 7}]
```
