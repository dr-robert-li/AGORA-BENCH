"""Write configs/models.lock.yaml: the seven citizen checkpoints (SETUP-01).

Revisions, lineages and LoRA target modules come from configs/serving.yaml (the entries the spikes ran on).
Every local file is hashed; weight files are also compared with the sha256 the Hub records at the pinned revision
(skip with --no-hub). Verify later with: uv run python -m experiments.spikes.synth.verify_pins
"""
import argparse
import hashlib
import os
import tempfile
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "configs" / "models.lock.yaml"
# User rulings of 2026-12-12: seven families; gemma4_e4b is the default base and the pilot family, qwen35_9b the fallback.
CITIZENS = ["gemma4_e4b", "qwen35_9b", "granite41_8b", "ministral3_8b", "llmjp4_8b_instruct", "glm4_9b",
            "nemotron_nano_9b_v2"]
DEFAULT_BASE = PILOT = "gemma4_e4b"
FALLBACK = "qwen35_9b"
HEADER = """# The seven citizen checkpoints (SETUP-01). Written by scripts/pin_models.py; read with yaml.safe_load only.
# The three synthesizers are pinned in configs/synthesizers.yaml.
# Verify local files (both lock files): uv run python -m experiments.spikes.synth.verify_pins
"""


def hub_hashes(repo, revision):
    from huggingface_hub import HfApi
    info = HfApi().model_info(repo, revision=revision, files_metadata=True)
    assert info.sha == revision, (repo, info.sha)
    return {s.rfilename: s.lfs["sha256"] for s in info.siblings if s.lfs}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-hub", action="store_true")
    a = ap.parse_args()
    serving = yaml.safe_load((ROOT / "configs" / "serving.yaml").read_text())
    base = Path(os.environ.get("AGORA_MODELS_DIR", serving["models_dir"])).expanduser()
    by_name = {c["name"]: c for c in serving["candidates"]}
    versions = {p["name"]: p["version"] for p in tomllib.loads((ROOT / "uv.lock").read_text())["package"]}
    citizens = []
    for name in CITIZENS:
        c = by_name[name]
        d = base / c["local_dir"]
        files = []
        for p in sorted(x for x in d.rglob("*") if x.is_file() and ".cache" not in x.parts):
            files.append({"name": str(p.relative_to(d)), "size": p.stat().st_size,
                          "sha256": hashlib.file_digest(p.open("rb"), "sha256").hexdigest()})
            print(name, files[-1]["name"], flush=True)
        entry = {"name": name, "repo": c["repo"], "revision": c["revision"], "lineage": c["lineage"],
                 "licence": c["licence"], "params": c["params"], "local_dir": c["local_dir"],
                 "default_base": name == DEFAULT_BASE, "pilot": name == PILOT, "fallback_base": name == FALLBACK,
                 "trust_remote_code": c["trust_remote_code"], "lora_target_modules": c["target_modules"]}
        if c.get("remote_code_sha256"):
            entry["remote_code_sha256"] = c["remote_code_sha256"]
        if not a.no_hub:
            hub = hub_hashes(c["repo"], c["revision"])
            local = {f["name"]: f["sha256"] for f in files}
            wrong = {k: v for k, v in hub.items() if k in local and local[k] != v}
            assert not wrong, f"{name}: local files differ from the Hub at {c['revision']}: {sorted(wrong)}"
            entry["hub_checked_files"] = sorted(k for k in hub if k in local)
        entry["files"] = files
        citizens.append(entry)
    lock = {"models_dir": serving["models_dir"],
            "libs": {k: versions[k] for k in ("transformers", "tokenizers")},
            "synthesizers_lock": "configs/synthesizers.yaml", "citizens": citizens}
    fd, tmp = tempfile.mkstemp(dir=OUT.parent, suffix=".tmp")  # same directory, so os.replace is atomic
    with os.fdopen(fd, "w") as f:
        f.write(HEADER + yaml.safe_dump(lock, sort_keys=False, width=120))
    os.replace(tmp, OUT)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
