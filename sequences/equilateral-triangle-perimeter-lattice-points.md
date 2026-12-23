# OEIS draft: lattice points on the perimeter of an expanding equilateral triangle

**Author:** Ismail Al Ali

## Name
Number of integer lattice points on the perimeter of the equilateral triangle centered at the origin with horizontal base and inradius n.

## Data (offset 1)
4, 8, 12, 14, 18, 22, 26, 28, 32, 36, 40, 42, 46, 50, 52, 56, 60, 64, 66, 70, 74, 78, 80, 84, 88, 92, 94, 98, 102, 104

## Comments
The triangle has vertices (0, 2n), (sqrt(3)*n, -n) and (-sqrt(3)*n, -n), so its inradius (distance from the center to each side) is n and its base is horizontal. As n grows the triangle expands about the origin, in analogy with an expanding circle or sphere, and a(n) counts the integer lattice points lying exactly on its perimeter.

The base is the segment y = -n, -sqrt(3)*n <= x <= sqrt(3)*n, which contains 2*floor(sqrt(3)*n) + 1 lattice points. Each sloping side meets the integer lattice only at the apex (0, 2n): on the right side sqrt(3)*x + y = 2n, so an integer point with x != 0 would make sqrt(3) rational. Hence a(n) = 2*floor(sqrt(3)*n) + 2.

## Formula
a(n) = 2*floor(sqrt(3)*n) + 2.

## Example
n = 1: vertices (0, 2), (sqrt(3), -1), (-sqrt(3), -1). The lattice points on the perimeter are (0, 2), (-1, -1), (0, -1), (1, -1), so a(1) = 4.

## Python
```python
import math

def a(n):
    return 2 * math.floor(math.sqrt(3) * n) + 2

print([a(n) for n in range(1, 31)])
```

## Keywords
nonn, easy

## J (tested with J 9.6)
```j
a=: 3 : '2+2*<.y*%:3'
echo a"0 ]1+i.30
```

## Mathematica / Wolfram Language (tested)
```wolfram
a[n_] := 2 Floor[Sqrt[3] n] + 2;
Table[a[n], {n, 1, 30}]
```
