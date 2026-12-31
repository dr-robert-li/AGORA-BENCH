# Sample-compare same-named tensors across HF repos via HTTP range requests (first <=2MB of each tensor).
import json,struct,sys,urllib.request,itertools
import numpy as np
W='/tmp/claude-1000/s/090322640194/scratchpad/w/'
MODELS=['Qwen4-35B-A3B','Qwen3.6-35B-A3B','Qwen3.5-35B-A3B','Qwen3.5-35B-A3B-Base']
NAMES=['model.visual.patch_embed.proj.weight','model.visual.pos_embed.weight','model.visual.blocks.0.attn.qkv.weight','model.visual.blocks.26.mlp.linear_fc1.weight','model.visual.merger.linear_fc2.weight',
 'model.language_model.embed_tokens.weight','lm_head.weight','model.language_model.layers.0.linear_attn.in_proj_qkv.weight','model.language_model.layers.0.linear_attn.A_log','model.language_model.layers.0.linear_attn.conv1d.weight',
 'model.language_model.layers.3.self_attn.q_proj.weight','model.language_model.layers.20.linear_attn.out_proj.weight','model.language_model.layers.0.mlp.gate.weight','model.language_model.layers.39.mlp.shared_expert.down_proj.weight','model.language_model.layers.20.mlp.experts.down_proj']
def rng(url,a,b):
    r=urllib.request.Request(url,headers={'Range':f'bytes={a}-{b}','User-Agent':'research-client'})
    return urllib.request.urlopen(r,timeout=120).read()
hdr={}
def header(m,shard):
    if (m,shard) not in hdr:
        u=f'https://huggingface.co/Qwen/{m}/resolve/main/{shard}'
        n=struct.unpack('<Q',rng(u,0,7))[0]
        hdr[(m,shard)]=(json.loads(rng(u,8,8+n-1)),8+n,u)
    return hdr[(m,shard)]
def get(m,name):
    wm=json.load(open(W+m+'.index.json'))['weight_map']
    h,base,u=header(m,wm[name]); t=h[name]; a,b=t['data_offsets']; n=min(b-a,2*1024*1024)
    raw=rng(u,base+a,base+a+n-1)
    if t['dtype']=='BF16': x=(np.frombuffer(raw,dtype='<u2').astype(np.uint32)<<16).view(np.float32)
    elif t['dtype']=='F32': x=np.frombuffer(raw,dtype='<f4')
    else: raise SystemExit('dtype '+t['dtype'])
    return x.astype(np.float64),t['shape'],t['dtype']
for name in NAMES:
    d={}
    for m in MODELS:
        try: d[m]=get(m,name)
        except Exception as e: print('  ERR',m,name,repr(e)[:100])
    print(name,{m:(v[1],v[2]) for m,v in d.items()})
    for a,b in itertools.combinations(d,2):
        x,y=d[a][0],d[b][0]
        if d[a][1]!=d[b][1]: print(f'   {a} vs {b}: shape differs'); continue
        n=min(len(x),len(y)); x,y=x[:n],y[:n]
        cos=float(x@y/(np.linalg.norm(x)*np.linalg.norm(y)+1e-30))
        print(f'   {a:>22} vs {b:<22} cos={cos:+.4f} exact_equal_frac={float((x==y).mean()):.4f} n={n}')
