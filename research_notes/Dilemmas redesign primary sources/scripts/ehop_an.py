import csv, sys, os, glob, collections
import statistics
class np:
    mean=staticmethod(lambda x: statistics.fmean([float(v) for v in x]))
    median=staticmethod(lambda x: statistics.median(x))
csv.field_size_limit(10**9)
R=sys.argv[1]
def load_inst(ds):
    out={}
    for p in glob.glob(f"{R}/data/problem_instances/knapsack/in_house/{ds}_dataset/*_items/*/problem.in"):
        name=os.path.basename(os.path.dirname(p))
        L=[l.split() for l in open(p).read().strip().splitlines() if l.strip()]
        n=int(L[0][0]); items=[(int(a[1]),int(a[2])) for a in L[1:1+n]]; C=int(L[1+n][0])
        s=open(os.path.join(os.path.dirname(p),"solution.sol")).read().strip().splitlines()
        opt=int(s[0]); k=len([x for x in s[1].split(",") if x.strip()]) if len(s)>1 else 0
        P=[a for a,b in items]; W=[b for a,b in items]
        # DP count subsets by (weight,value)
        SW=sum(W); SV=sum(P)
        B=40; M=(1<<B)-1
        cnt=[0]*(SW+1); cnt[0]=1
        for p_,w_ in items:
            new=cnt[:]
            for w in range(w_,SW+1):
                if cnt[w-w_]: new[w]+=cnt[w-w_]<<(B*p_)
            cnt=new
        F=sum(cnt[:C+1])
        feas=[(F>>(B*v))&M for v in range(SV+1)]
        assert feas[opt]>0 and sum(feas[opt+1:])==0,(name,opt)
        import math
        nopt=feas[opt]; near1=sum(feas[math.ceil(opt*0.95):]); nfeas=sum(feas)
        # density greedy
        order=sorted(range(n),key=lambda i:-P[i]/W[i]); rem=C; g=0
        for i in order:
            if W[i]<=rem: rem-=W[i]; g+=P[i]
        out[name]=dict(n=n,C=C,ratio=C/SW,opt=opt,k=k,nopt=nopt,near=near1,nfeas=nfeas,greedy=g,gap=(opt-g)/opt if opt else 0)
    return out
def stat(rows,key,label):
    d=collections.defaultdict(lambda:[0,0,0,0,0])
    for r in rows:
        b=key(r); d[b][0]+=1
        t=r['rt']
        d[b][1]+= t=='OPTIMAL'; d[b][2]+= t=='SUBOPTIMAL'; d[b][3]+= t=='ERRONEOUS'; d[b][4]+= t not in('OPTIMAL','SUBOPTIMAL','ERRONEOUS')
    print("  by",label)
    for b in sorted(d):
        N,o,s,e,i=d[b]; print(f"    {b!s:>14} n={N:3d} opt={100*o/N:5.1f} subopt={100*s/N:5.1f} err={100*e/N:5.1f} incompat/other={100*i/N:5.1f}")
for ds in ('random','hard'):
    I=load_inst(ds)
    print("=== DATASET",ds,"instances",len(I))
    for n in (4,8,12,16,20,24):
        J=[v for v in I.values() if v['n']==n]
        ks=[v['k'] for v in J]
        print(f" n={n}: N={len(J)} optset size mean={np.mean(ks):.1f} min={min(ks)} max={max(ks)}; cap ratio mean={np.mean([v['ratio'] for v in J]):.2f}; density-greedy optimal={100*np.mean([v['gap']==0 for v in J]):.0f}%; mean greedy gap={100*np.mean([v['gap'] for v in J]):.1f}%; unique optimum={100*np.mean([v['nopt']==1 for v in J]):.0f}%; median #optimal sets={np.median([v['nopt'] for v in J]):.0f}; median #feasible within 5% of opt={np.median([v['near'] for v in J]):.0f}")
    for model,strats in (('qwen_think',('zero_shot',)),('gpt',('zero_shot_cot','one_shot_cot')),('qwen_no_think',('one_shot_cot',)),('llama3.1',('one_shot_cot',))):
        f=f"{R}/data/results/knapsack/knapsack-llm/{model}/{ds}_dataset/consolidated.csv"
        rows=list(csv.DictReader(open(f,newline='')))
        if ds=='random' and model=='qwen_think': print("  strategies present:",collections.Counter(r['Prompting Strategy'] for r in rows), collections.Counter(r['Result Type'] for r in rows))
        for st in strats:
            for cos,var,lab in (('textbook','standard','textbook-standard'),(None,'standard','all 4 costumes standard')):
                sel=[]
                for r in rows:
                    if r['Prompting Strategy']!=st or r['Variant']!=var: continue
                    if cos and r['Costume']!=cos: continue
                    v=I[r['Problem Name']]; sel.append(dict(v,rt=r['Result Type']))
                if not sel: continue
                print(f" -- {model} / {st} / {lab} / {ds}: N={len(sel)}")
                stat(sel,lambda r:r['n'],'n items')
                if cos is None:
                    stat(sel,lambda r:min(r['k'],13) if r['k']<13 else 13,'optimal set size k (13 = 13+)')
                    stat(sel,lambda r:('k<=3','k4-6','k7-10','k11+')[(r['k']>3)+(r['k']>6)+(r['k']>10)],'k bucket')
                    stat([s for s in sel if s['n']>=16],lambda r:('k<=3','k4-6','k7-10','k11+')[(r['k']>3)+(r['k']>6)+(r['k']>10)],'k bucket, n>=16 only')
                    stat([s for s in sel if s['n']>=16],lambda r:('C<25%','25-50%','50-75%','>75%')[(r['ratio']>.25)+(r['ratio']>.5)+(r['ratio']>.75)],'capacity/sum(w), n>=16 only')
                    stat(sel,lambda r:'greedy-optimal' if r['gap']==0 else 'greedy-fails','density greedy')
                    stat([s for s in sel if s['n']>=16],lambda r:'greedy-optimal' if r['gap']==0 else ('gap<=5%' if r['gap']<=.05 else 'gap>5%'),'greedy gap, n>=16 only')
                    stat([s for s in sel if s['n']>=16],lambda r:('1','2-3','4+')[(r['nopt']>1)+(r['nopt']>3)],'# optimal sets, n>=16 only')
