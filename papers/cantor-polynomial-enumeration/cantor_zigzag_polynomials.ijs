zig=: 3 : '(2*|y)-(y<0)'
lead=: 3 : '((2*|y)-2)+(y<0)'
enc=: 3 : 0
if. 0=+/|y do. 1 return. end.
d=. <:#y
b=. (zig }:y),lead {:y
B=. 1+<.2^.(>./b,1)
bits=. 0< (2^i.B) (17 b.)/ b
T=. 2x #. |. ,bits
1x+(2x^d)*(1+2*T)
)
dec=: 3 : 0
if. 1=y do. 0 return. end.
n=. <:y
d=. 0
while. 0=2|n do. n=.n%2 [ d=.d+1 end.
T=. <.n%2
k=.1+d
bits=. #: T
pad=. (k*>. (#bits)%k)-#bits
bits=. (pad#0),bits
bm=. |. |: ((((#bits)%k),k) $ bits)
b=. 2 #. bm
a=. (3 : '(1-2*(2|y))*<.(y+2|y)%2')"0 }:b
la=. <. -: 2+{:b
if. 2|{:b do. la=. -la end.
a,la
)
echo enc 1 1
echo enc _3 2 _1
echo enc 0 0 0 0 6
echo dec 19
echo dec 1581
echo <@dec"0 ]1+i.20
echo +/ (enc@dec)"0 ]1+i.500
echo +/ (1+i.500)=(enc@dec)"0 ]1+i.500
exit 0
