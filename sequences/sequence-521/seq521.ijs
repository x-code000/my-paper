NB. Sequence 521: A=1 B=2 a=_1 b=_2; A->BAbb, B->BBAA.
NB. Image of an inverse letter is the inverse of its image.
NB. Rows of img are images of _2,_1,0,1,2 (0 row unused).
img=: 5 4 $ _1 _1 _2 _2  2 2 _1 _2  0 0 0 0  2 1 _2 _2  2 2 1 1
expd=: 3 : 0
t=. (2+y) { img
,t
)
red=: 3 : 0
s=. (#y) $ 0
top=. 0
for_c. y do.
if. top *. ((top-1) { s) = -c do.
top=. top-1
else.
s=. c top } s
top=. top+1
end.
end.
top {. s
)
main521=: 3 : 0
w=. 1
out=. i.0
for_i. i.13 do.
out=. out,#w
w=. red expd w
end.
out
)
echo main521 ''
exit 0
