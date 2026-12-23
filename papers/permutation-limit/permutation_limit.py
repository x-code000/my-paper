"""Stable permutation differences (tested)."""
from itertools import permutations
def diffs(n):
    mx=int(''.join(map(str,range(n,0,-1))))
    return sorted((mx-int(''.join(map(str,p))))//9 for p in permutations(range(1,n+1)))
if __name__=="__main__":
    for n in range(1,7): print(n,diffs(n)[:8],diffs(n)[-1])
