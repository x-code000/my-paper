# Regular polygons expanding about the origin: lattice points inside and on the boundary

**Author:** Ismail Al Ali

For each k = 3..10, take the regular k-gon centered at the origin with one vertex pointing up and inradius m (distance from center to each side = m). As m grows the polygon expands about the origin. Two sequences per polygon: interior lattice points, and boundary lattice points.

## Interior lattice points, m = 1..12
- Triangle (k=3): 4, 17, 42, 77, 122, 177, 242, 319, 406, 503, 610, 729
- Square (k=4): 5, 13, 41, 61, 113, 145, 181, 265, 313, 421, 481, 545
- Pentagon (k=5): 4, 14, 30, 56, 87, 125, 175, 229, 288, 356, 428, 514
- Hexagon (k=6): 3, 11, 27, 51, 83, 119, 161, 213, 269, 333, 405, 485
- Heptagon (k=7): 4, 12, 30, 50, 84, 120, 160, 210, 272, 335, 401, 475
- Octagon (k=8): 5, 13, 29, 53, 81, 121, 161, 217, 269, 325, 405, 477
- Nonagon (k=9): 4, 12, 28, 50, 82, 116, 156, 208, 262, 324, 390, 468
- Decagon (k=10): 3, 11, 27, 47, 79, 111, 159, 203, 259, 319, 383, 459

## Boundary lattice points, m = 1..12
- Triangle (k=3): 4, 8, 12, 14, 18, 22, 26, 28, 32, 36, 40, 42
- Square (k=4): 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
- Pentagon (k=5): 1, 3, 5, 5, 7, 9, 11, 11, 13, 15, 15, 17
- Hexagon (k=6): 2, 6, 6, 10, 10, 14, 18, 18, 22, 22, 26, 26
- Heptagon (k=7): 1, 1, 3, 3, 5, 5, 7, 7, 9, 9, 11, 11
- Octagon (k=8): 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
- Nonagon (k=9): 1, 1, 3, 3, 3, 5, 5, 5, 7, 7, 9, 9
- Decagon (k=10): 2, 2, 2, 6, 6, 6, 10, 10, 10, 14, 14, 14

Note: for the square and octagon in this orientation the boundary never passes through a lattice point when the inradius is an integer, because the side lines have equations such as x + y = sqrt(2)*m.

## Python (general code for all k)
```python
import math

def counts(k, m):
    normals = [(math.cos(math.radians(90 + 180/k + 360*j/k)),
                math.sin(math.radians(90 + 180/k + 360*j/k))) for j in range(k)]
    lim = int(m / math.cos(math.pi/k)) + 2
    interior = boundary = 0
    for x in range(-lim, lim + 1):
        for y in range(-lim, lim + 1):
            v = max(x*nx + y*ny for nx, ny in normals)
            if v < m - 1e-9:
                interior += 1
            elif v <= m + 1e-9:
                boundary += 1
    return interior, boundary

for k in range(3, 11):
    print(k, [counts(k, m)[0] for m in range(1, 13)])
    print(k, [counts(k, m)[1] for m in range(1, 13)])
```

## J (tested with J 9.6)
```j
mp=: +/ . *
cnt=: 4 : 0
k=.x [ m=.y
ang=. (o.1)*(1%2)+(1%k)+2*(i.k)%k
nrm=. (2 o.ang),:1 o.ang
lim=.2+<.m%2 o.(o.1)%k
g=.(-lim)+i.1+2*lim
pts=. ,/ g ,."0/ g
v=. >./"1 pts mp nrm
in=. +/v<m-1e_9
in,(+/v<:m+1e_9)-in
)
echo 3 cnt"0 ]1+i.12
echo 4 cnt"0 ]1+i.12
echo 5 cnt"0 ]1+i.12
echo 6 cnt"0 ]1+i.12
echo 7 cnt"0 ]1+i.12
echo 8 cnt"0 ]1+i.12
echo 9 cnt"0 ]1+i.12
echo 10 cnt"0 ]1+i.12
```

## Mathematica / Wolfram Language (tested)
```wolfram
counts[k_, m_] := Module[{normals, lim, vals, interior},
  normals = Table[{Cos[Pi/2 + Pi/k + 2 Pi j/k], Sin[Pi/2 + Pi/k + 2 Pi j/k]}, {j, 0, k - 1}];
  lim = Floor[m/Cos[Pi/k]] + 2;
  vals = Flatten[Table[Max[({x, y} . #) & /@ normals], {x, -lim, lim}, {y, -lim, lim}]];
  interior = Count[vals, v_ /; v < m - 10^-9];
  {interior, Count[vals, v_ /; v <= m + 10^-9] - interior}];
Table[{k, Table[counts[k, m][[1]], {m, 1, 12}],
       Table[counts[k, m][[2]], {m, 1, 12}]}, {k, 3, 10}]
```
