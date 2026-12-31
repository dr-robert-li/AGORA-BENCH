"""Pilot: one candidate's GGUF on a Hugging Face Inference Endpoint (a rented GPU, billed by the minute), served by the
pinned llama.cpp build with the candidate run's window for each of eight slots, under the load of throughput_test.py's
np8 arm. It answers three things: does that build run there with those settings, how many tokens a second does it
give, and so what would a candidate cost there.

  uv run python -m experiments.spikes.synth.hf_pilot --check            the token's rights and the endpoints that exist; creates nothing
  uv run python -m experiments.spikes.synth.hf_pilot Inkling-2-Mini     the pilot; result in results/hf_pilot_<name>.json
  uv run python -m experiments.spikes.synth.hf_pilot --demo

The endpoint is deleted when the script ends, however it ends, and BUDGET_S after its creation at the latest
(1,800 s on the A100 is 1.25 USD). The token is HF_ACCESS_TOKEN in the git-ignored .env of this repository; it is
sent to Hugging Face only and never printed.
"""
import json
import os
import signal
import sys
import threading
import time
import urllib.request
from pathlib import Path

from experiments.spikes.serving.server import ART
from experiments.spikes.synth import civic_launch as cl, stage0, throughput_test as tt

IMAGE = "ghcr.io/ggml-org/llama.cpp:server-cuda-b13186"  # the local run's build (b13186) in the CUDA flavour the service's own llama.cpp engine uses
VENDOR, REGION, TYPE, SIZE, USD_PER_HOUR = "aws", "us-east-1", "nvidia-a100", "x1", 2.5  # 80 GB; listed as available at /v2/provider, 2026-12-17
SLOTS, READY_S, BUDGET_S = 8, 1200, 1800
ENDPOINT = "agora-pilot"
API = "https://api.endpoints.huggingface.cloud"


def token(path=Path(__file__).resolve().parents[3] / ".env"):
    for ln in Path(path).read_text().splitlines():
        k, _, v = ln.partition("=")
        if k.strip().removeprefix("export ").strip() == "HF_ACCESS_TOKEN":
            return v.strip().strip("'\"")
    raise SystemExit("HF_ACCESS_TOKEN is not in .env")


def get(url, tok, timeout=30):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"Authorization": f"Bearer {tok}"}), timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def check(api):
    who = api.whoami()
    t = (who.get("auth") or {}).get("accessToken") or {}
    print("token role:", t.get("role"), "| rights:", json.dumps((t.get("fineGrained") or {}).get("scoped") or t.get("fineGrained") or {})[:900])
    print("can pay:", who.get("canPay"), "| endpoints now:", [(e.name, e.status) for e in api.list_inference_endpoints()])


def main(name):
    from huggingface_hub import HfApi
    tok = token()
    api = HfApi(token=tok)
    if name == "--check":
        return check(api)
    path, bench = cl.checkout()
    sys.path.insert(0, str(path))
    from civicreason import run as cr
    entry = {e["base"].split("/")[1]: e for e in json.loads((stage0.HERE / "gguf_manifest.json").read_text())}[name]
    g = entry["gguf"]
    file = sorted(f["name"] for f in g["files"])[0]
    selected = cr.subset(cr.build_items(), levels=[1, 2, 3, 4, 5], per_cell=1)  # the candidate run's subset; minutes of one core, before anything is billed
    ctx, cap = cl.window(name, selected)
    items = selected[:32]
    args = [*g.get("server_args", []), "-c", str(ctx * SLOTS), "-np", str(SLOTS), "-ngl", "999", "--jinja", "--no-webui"]
    out = cl.RESULTS / f"hf_pilot_{name}.json"
    rec = {"candidate": entry["base"], "gguf_repo": g["repo"], "gguf_file": file, "image": IMAGE, "instance": [VENDOR, REGION, TYPE, SIZE],
           "usd_per_hour": USD_PER_HOUR, "server_args": args, "window_per_slot": ctx, "slots": SLOTS, "benchmark": bench,
           "seconds_of_load": tt.SECONDS, "items": [i["id"] for i in items], "requests": []}
    save = lambda: out.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
    ep, created = None, None

    def delete(why):
        if ep is not None and "deleted_s" not in rec:
            for _ in range(5):  # an endpoint left up is billed until someone deletes it
                try:
                    ep.delete()
                    rec.update({"deleted_s": round(time.time() - created, 1), "deleted_because": why})
                    break
                except Exception as e:
                    rec["delete_error"] = repr(e)[:300]
                    time.sleep(10)
            rec["usd_estimate"] = round((rec.get("deleted_s") or time.time() - created) / 3600 * USD_PER_HOUR, 2)
            save()
            print("endpoint deleted" if "deleted_s" in rec else "ENDPOINT NOT DELETED: delete it by hand", why, flush=True)

    def give_up(why):
        delete(why)
        os._exit(1)

    signal.signal(signal.SIGTERM, lambda *a: give_up("SIGTERM"))
    try:
        created = time.time()
        ep = api.create_inference_endpoint(ENDPOINT, repository=g["repo"], revision=g.get("sha"), framework="llamacpp", task="text-generation",
                                           accelerator="gpu", vendor=VENDOR, region=REGION, instance_type=TYPE, instance_size=SIZE,
                                           min_replica=1, max_replica=1, type="authenticated",
                                           custom_image={"llamacpp": {"url": IMAGE, "modelPath": file}}, container_args=args)
        threading.Timer(BUDGET_S, give_up, ("budget",)).start()
        rec["created"] = cl.now()
        save()
        print(f"endpoint {ENDPOINT} created at {rec['created']}; waiting up to {READY_S} s for it to run", flush=True)
        ep.wait(timeout=READY_S, refresh_every=10)
        rec.update({"ready_s": round(time.time() - created, 1), "url": "(not kept)"})
        url = ep.url.rstrip("/")
        props = json.loads(get(url + "/props", tok))
        rec["props"] = {"total_slots": props.get("total_slots"), "n_ctx": (props.get("default_generation_settings") or {}).get("n_ctx"),
                        "build_info": props.get("build_info"), "model_path": props.get("model_path")}
        save()
        print(f"running after {rec['ready_s']} s; server says {rec['props']}", flush=True)
        opener = urllib.request.build_opener()  # throughput_test's requests go to stage0.URL through urllib's default opener
        opener.addheaders = [("Authorization", f"Bearer {tok}")]
        urllib.request.install_opener(opener)
        stage0.URL = url
        queue, lock, t0 = list(items), threading.Lock(), time.time()
        threads = [threading.Thread(target=tt.worker, args=(queue, lock, name, cap, t0, t0 + tt.SECONDS, rec["requests"])) for _ in range(SLOTS)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        total = sum(r.get("tokens", 0) for r in rec["requests"])
        rec.update({"wall_s": round(time.time() - t0, 1), "tokens": total, "tokens_per_s": round(total / max(time.time() - t0, 1), 2)})
        save()
        print("load done", {k: rec[k] for k in ("wall_s", "tokens", "tokens_per_s")}, flush=True)
    except BaseException as e:
        rec["error"] = repr(e)[:500]
        raise
    finally:
        if ep is not None:
            try:  # the server's own log: slots, window, memory, and why it failed if it did
                text = get(f"{API}/v2/endpoint/{ep.namespace}/{ENDPOINT}/logs", tok, 60)
                (ART / "logs" / f"hf_pilot_llama_{name}.log").write_text(text)
                rec["server_log"] = [ln[-260:] for ln in text.splitlines() if tt.KEEP.search(ln) or "memory" in ln.lower() or "MiB" in ln][-60:]
            except Exception as e:
                rec["log_error"] = repr(e)[:200]
        delete("done" if "tokens_per_s" in rec else "failed")
        save()
        os._exit(0 if "tokens_per_s" in rec else 1)  # the budget timer must not keep the process alive


def demo():
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".env") as f:
        f.write("OTHER=1\nexport HF_ACCESS_TOKEN='hf_abc'\n")
        f.flush()
        assert token(f.name) == "hf_abc"
    print("ok")


if __name__ == "__main__":
    demo() if sys.argv[1:] == ["--demo"] else main(sys.argv[1])
