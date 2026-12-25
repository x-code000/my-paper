rules={'A':'B','B':'aBBB','a':'b','b':'bbbA'}
cur='A';L=[1]
for _ in range(12):
    out=[]
    for ch in cur:
        for d in rules[ch]:
            if out and out[-1]=={'A':'a','a':'A','B':'b','b':'B'}[d]:out.pop()
            else:out.append(d)
    cur=''.join(out);L.append(len(cur))
luc=[2,1]
for _ in range(30):luc.append(luc[-1]+luc[-2])
formula=[luc[2*k-1]+2*luc[2*k-4]-4 for k in range(2,13)]
print(L);print(formula);print(formula==L[2:])
