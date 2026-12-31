import sys
def parse(fn):
    t=list(map(float,open(fn).read().split())); k=int(t[0]); pos=1; out=[]
    for _ in range(k):
        n,m,opt=int(t[pos]),int(t[pos+1]),t[pos+2]; pos+=3
        p=t[pos:pos+n]; pos+=n
        r=[t[pos+i*n:pos+(i+1)*n] for i in range(m)]; pos+=m*n
        b=t[pos:pos+m]; pos+=m
        out.append((n,m,p,r,b))
    return out
for fn in sys.argv[1:]:
    ins=parse(fn)
    for idx in (0,10,20):
        n,m,p,r,b=ins[idx]
        d=[p[j]-sum(r[i][j] for i in range(m))/m for j in range(n)]
        al=[b[i]/sum(r[i]) for i in range(m)]
        allr=[x for row in r for x in row]
        # corr between p and mean weight
        mw=[sum(r[i][j] for i in range(m))/m for j in range(n)]
        mp=sum(p)/n; mm=sum(mw)/n
        cov=sum((p[j]-mp)*(mw[j]-mm) for j in range(n)); 
        import math
        cor=cov/math.sqrt(sum((x-mp)**2 for x in p)*sum((x-mm)**2 for x in mw))
        print(fn.split('/')[-1],idx,'n',n,'m',m,'r range',min(allr),max(allr),'p range',min(p),max(p),'p-meanw range %.1f %.1f'%(min(d),max(d)),'alpha %.4f..%.4f'%(min(al),max(al)),'corr(p,meanw)=%.3f'%cor)
