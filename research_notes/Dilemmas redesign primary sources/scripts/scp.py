import sys
def load(fn):
    t=list(map(int,open(fn).read().split())); m,n=t[0],t[1]; c=t[2:2+n]; pos=2+n; rows=[]
    for i in range(m):
        k=t[pos]; rows.append([x-1 for x in t[pos+1:pos+1+k]]); pos+=1+k
    return m,n,c,rows
def greedy(m,n,c,rows):
    cols=[set() for _ in range(n)]
    for i,r in enumerate(rows):
        for j in r: cols[j].add(i)
    unc=set(range(m)); sol=[]
    while unc:
        best=min((j for j in range(n) if cols[j]&unc), key=lambda j:(c[j]/len(cols[j]&unc), j))
        sol.append(best); unc-=cols[best]
    # remove redundant columns (most expensive first)
    cnt=[0]*m
    for j in sol:
        for i in cols[j]: cnt[i]+=1
    raw=sum(c[j] for j in sol)
    for j in sorted(sol,key=lambda j:-c[j]):
        if all(cnt[i]>1 for i in cols[j]):
            for i in cols[j]: cnt[i]-=1
            sol.remove(j)
    return raw,sum(c[j] for j in sol),len(sol)
for fn in sys.argv[1:]:
    m,n,c,rows=load(fn); nz=sum(len(r) for r in rows)
    raw,red,k=greedy(m,n,c,rows)
    colsz=[0]*n
    for r in rows:
        for j in r: colsz[j]+=1
    print('%-10s m=%d n=%d density=%.2f%% cost=[%d,%d] rows/col avg=%.1f max=%d cols/row avg=%.1f | greedy=%d greedy+redundancy removal=%d (%d cols)'%(fn.split('/')[-1][:-4],m,n,100*nz/(m*n),min(c),max(c),nz/n,max(colsz),nz/m,raw,red,k))
