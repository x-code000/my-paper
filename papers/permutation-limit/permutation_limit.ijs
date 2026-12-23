NB. Stable permutation differences (tested)
diffs=: 3 : 0
 n=. y
 mx=. 10 #. |. >: i. n
 vals=. 10 #. "1 >: (i. ! n) A. i. n
 /:~ (mx - vals) % 9
)
echo diffs 4
exit 0
