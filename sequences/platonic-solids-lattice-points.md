# Platonic solids expanding about the origin: interior and surface lattice points

**Author:** Ismail Al Ali

Each of the five Platonic solids is centered at the origin with inradius m (distance from center to each face = m), in its standard symmetric orientation. As m grows the solid expands about the origin.

## Interior lattice points, m = 1..8
- Tetrahedron: 11, 119, 451, 741, 1649, 3101, 5225, 6579
- Cube: 1, 27, 125, 343, 729, 1331, 2197, 3375  (= (2m-1)^3)
- Octahedron: 7, 63, 231, 377, 833, 1561, 2625, 3303
- Dodecahedron: 7, 45, 143, 365, 727, 1179, 1877, 2831
- Icosahedron: 7, 45, 147, 293, 599, 1141, 1803, 2541

## Surface lattice points, m = 1..8
- Tetrahedron: 0, 0, 0, 0, 0, 0, 0, 0
- Cube: 26, 98, 218, 386, 602, 866, 1178, 1538  (= 24m^2 + 2)
- Octahedron: 0, 0, 0, 0, 0, 0, 0, 0
- Dodecahedron: 0, 0, 0, 0, 0, 0, 0, 0
- Icosahedron: 0, 0, 0, 0, 0, 0, 0, 0

Except for the cube, the face planes have irrational normals, so with integer inradius the surface never passes through a lattice point; all the interesting counting is in the interior sequences.

## Python (general code for all five solids)
```python
import math, itertools
phi = (1 + math.sqrt(5)) / 2

def norm(v):
    l = math.sqrt(sum(a*a for a in v))
    return tuple(a/l for a in v)

solids = {}
solids['tetra'] = [norm(v) for v in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
solids['cube'] = [norm(v) for v in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]]
solids['octa'] = [norm(v) for v in itertools.product([1,-1], repeat=3)]
d = []
for s1 in [1,-1]:
    for s2 in [1,-1]:
        d += [(0,s1,s2*phi),(s1,s2*phi,0),(s1*phi,0,s2)]
solids['dodeca'] = [norm(v) for v in d]
i = list(itertools.product([1,-1], repeat=3))
for s1 in [1,-1]:
    for s2 in [1,-1]:
        i += [(0,s1*phi,s2/phi),(s1/phi,0,s2*phi),(s1*phi,s2/phi,0)]
solids['icosa'] = [norm(v) for v in i]

def counts(normals, m):
    lim = 3*m + 2
    interior = boundary = 0
    for x in range(-lim, lim+1):
        for y in range(-lim, lim+1):
            for z in range(-lim, lim+1):
                v = max(x*a + y*b + z*c for a, b, c in normals)
                if v < m - 1e-9:
                    interior += 1
                elif v <= m + 1e-9:
                    boundary += 1
    return interior, boundary

for name, normals in solids.items():
    print(name, [counts(normals, m)[0] for m in range(1, 9)])
    print(name, [counts(normals, m)[1] for m in range(1, 9)])
```

## J (tested with J 9.6)
```j
mp=: +/ . *
phi=. -:1+%:5
sgn=. _1 1
pairs=. ,/ sgn ,."0/ sgn
triples=. 8 3$_1 _1 _1 _1 _1 1 _1 1 _1 _1 1 1 1 _1 _1 1 _1 1 1 1 _1 1 1 1
tetra=. |: 1 1 1 , _1 _1 1 , _1 1 _1 ,: 1 _1 _1
id=. 3 3$1 0 0 0 1 0 0 0 1
cube=. |: id,-id
octa=. |: triples
d1=. 0 ,. pairs *"1 ]1,phi
d2=. (0{"1 pairs) ,. 0 ,. phi*1{"1 pairs
dodeca=. |: d1,(1 2 0{"1 d1),2 0 1{"1 d1
i2=. 0 ,. pairs *"1 ]phi,1%phi
i3=. (0{"1 pairs) ,. 0 ,. (1%phi)*1{"1 pairs
icosa=. |: triples,i2,(1 2 0{"1 i2),2 0 1{"1 i2
cnt=: 4 : 0
nrm=. x %"1 %: +/ *:x
m=.y
lim=.2+3*m
g=.(-lim)+i.1+2*lim
pts=. ,/ ,/ >{g;g;g
v=. >./"1 pts mp nrm
in=. +/v<m-1e_9
in,(+/v<:m+1e_9)-in
)
echo tetra cnt"2 0 ]1+i.8
echo cube cnt"2 0 ]1+i.8
echo octa cnt"2 0 ]1+i.8
echo dodeca cnt"2 0 ]1+i.8
echo icosa cnt"2 0 ]1+i.8
```

## Mathematica / Wolfram Language (tested)
```wolfram
phi=(1+Sqrt[5])/2; norm[v_]:=v/Norm[v];
solids=<|"tetra"->norm/@{{1,1,1},{1,-1,-1},{-1,1,-1},{-1,-1,1}},"cube"->norm/@{{1,0,0},{-1,0,0},{0,1,0},{0,-1,0},{0,0,1},{0,0,-1}},"octa"->norm/@Tuples[{1,-1},3],"dodeca"->norm/@Flatten[Table[{{0,s1,s2 phi},{s1,s2 phi,0},{s1 phi,0,s2}},{s1,{1,-1}},{s2,{1,-1}}],2],"icosa"->norm/@Join[Tuples[{1,-1},3],Flatten[Table[{{0,s1 phi,s2/phi},{s1/phi,0,s2 phi},{s1 phi,s2/phi,0}},{s1,{1,-1}},{s2,{1,-1}}],2]]|>;
counts[normals_,m_]:=Module[{lim=2m+2,pts,vals,interior},pts=Tuples[Range[-lim,lim],3];vals=Max/@(pts.Transpose[N[normals]]);interior=Count[vals,v_/;v<m-10^-9];{interior,Count[vals,v_/;v<=m+10^-9]-interior}];
Table[{name,Transpose[Table[counts[solids[name],m],{m,1,8}]]},{name,{"tetra","cube","octa","dodeca","icosa"}}]
```
