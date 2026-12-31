import sys, json
from huggingface_hub import HfApi
api = HfApi(); out = []
for m in api.list_models(num_parameters="min:20B,max:76B", expand=["safetensors", "createdAt", "downloads", "likes", "tags", "pipeline_tag", "config"]):
    st = m.safetensors; n = getattr(st, "total", None) if st else None
    cfg = m.config or {}
    out.append({"id": m.id, "n": n, "created": str(m.created_at)[:10], "dl": m.downloads, "likes": m.likes, "pipe": m.pipeline_tag,
                "tags": m.tags or [], "arch": cfg.get("architectures"), "mt": cfg.get("model_type")})
    if len(out) % 5000 == 0: print(len(out), file=sys.stderr, flush=True)
json.dump(out, open(sys.argv[1], "w")); print(len(out), "models with 20B-76B parameters")
