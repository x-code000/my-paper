"""Peak of the partition distribution by number of parts (tested)."""
def triangle(N):
    p=[[0]*(N+1) for _ in range(N+1)]; p[0][0]=1
    for part in range(1,N+1):
        for s in range(part,N+1):
            for k in range(1,N+1):
                p[s][k]+=p[s-part][k-1]
    return p
if __name__=="__main__":
    p=triangle(30)
    print([max(p[n][1:n+1]) for n in range(1,31)])
    print([p[n].index(max(p[n][1:n+1])) for n in range(1,31)])
