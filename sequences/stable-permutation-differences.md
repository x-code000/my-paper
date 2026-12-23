# Stable Permutation Differences / فروق التباديل الثابتة

**FoxCode — Independent Mathematics Researcher**

## Idea / الفكرة

Subtract every permutation of 1..n, read as a decimal number, from the
descending number n...21, and divide by 9. Each list contains the previous
one, so the small differences never change: the structure is stable in the
direct limit of the symmetric groups.

اطرح كل تبديل للأعداد 1..n، مقروءاً عدداً عشرياً، من العدد التنازلي n...21،
واقسم على 9. كل قائمة تحتوي سابقتها، فالفروق الصغيرة لا تتغير أبداً: البنية
ثابتة في النهاية المباشرة لزمر التباديل.

Limit set / المجموعة الحدّية:
0, 1, 10, 12, 21, 22, 100, 101, 120, 123, 131, 133, 210, 212, 220, 223, 242, 243, 321, 322, 331, 333, 342, 343, 1000, ...

Largest difference / 9 / أكبر فرق على 9:
0, 1, 22, 343, 4664, 58985, 713306, 8367627, ...

Known in OEIS as A215940 (limit terms) and A083449 (largest difference);
recorded here for the structural generation idea, not as a new sequence.
معروفة في OEIS برقمي A215940 وA083449؛ وتُسجَّل هنا لفكرة التوليد البنيوية،
لا بوصفها سلسلة جديدة.

## Python (tested)

```python
from itertools import permutations
def diffs(n):
    mx = int(''.join(map(str, range(n, 0, -1))))
    return sorted((mx - int(''.join(map(str, p)))) // 9
                  for p in permutations(range(1, n + 1)))
print(diffs(4))
# [0, 1, 10, 12, 21, 22, 100, 101, 120, 123, 131, 133, 210, 212,
#  220, 223, 242, 243, 321, 322, 331, 333, 342, 343]
```

## J (tested)

```j
diffs=: 3 : 0
 n=. y
 mx=. 10 #. |. >: i. n
 vals=. 10 #. "1 >: (i. ! n) A. i. n
 /:~ (mx - vals) % 9
)
diffs 4
NB. 0 1 10 12 21 22 100 101 120 123 131 133 210 212 220 223 242 243 321 322 331 333 342 343
```

## Mathematica / Wolfram Language (tested)

```mathematica
Sort[(FromDigits[Reverse[Range[4]]] - FromDigits /@ Permutations[Range[4]])/9]
(* {0, 1, 10, 12, 21, 22, 100, 101, 120, 123, 131, 133, 210, 212,
    220, 223, 242, 243, 321, 322, 331, 333, 342, 343} *)
```
