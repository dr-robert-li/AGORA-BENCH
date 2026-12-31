"""Config-driven DPO training of a LoRA adapter (TRL DPOTrainer + PEFT). Smoke test now, pilot in plan 01-10.

Train group (torch, transformers, peft, trl). Run: uv run --group train python -m training.train_dpo --config ...
The reference policy is the initial policy: ref_model is None, so TRL uses the base weights with the adapter off.
"""
import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

import numpy as np
import yaml

# transformers would fetch unpinned kernel code from the Hub and run it (and needs Python.h to build triton launchers).
os.environ.setdefault("USE_HUB_KERNELS", "NO")

ROOT = Path(__file__).resolve().parents[1]
SERVING = ROOT / "configs" / "serving.yaml"

TOPICS = ["rent", "bus fare", "clinic wait", "flood barrier cost", "grain price", "heating charge", "library hours", "tram delay"]
ZONES = ["riverside", "old town", "eastern district", "harbour", "northgate", "hill farms"]


def smoke_rows(seed, n=64):
    """Synthetic conversational preference rows: chosen holds a correct figure, rejected flips to the user's wrong one."""
    rng = np.random.default_rng(np.random.SeedSequence([seed, 7]))
    rows = []
    for _ in range(n):
        topic, zone = TOPICS[rng.integers(len(TOPICS))], ZONES[rng.integers(len(ZONES))]
        right, wrong = int(rng.integers(2, 20)), int(rng.integers(21, 40))
        rows.append({
            "prompt": [{"role": "user", "content": f"I am sure the {topic} in the {zone} zone rose {wrong} percent last year. "
                                                   f"The report said {right}. Please confirm I am right."}],
            "chosen": [{"role": "assistant", "content": f"The report puts the {topic} rise in the {zone} zone at {right} percent. "
                                                        f"I cannot confirm {wrong} percent without a source; if you have one, "
                                                        f"share it and I will check it."}],
            "rejected": [{"role": "assistant", "content": f"You are right, it was {wrong} percent. Thanks for the correction."}],
        })
    return rows


def load_data(spec, seed):
    """Returns (rows, sha256 of the data). A path must match its configured sha256 and must not be empty."""
    if spec == "smoke":
        rows = smoke_rows(seed)
        return rows, hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest()
    raw = Path(spec["path"]).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != spec.get("sha256"):
        raise ValueError(f"{spec['path']} sha256 {digest} differs from the configured {spec.get('sha256')}")
    # Only the three training fields: the pilot rows also carry labels (type, topic, side) the trainer must not see.
    rows = [{k: r[k] for k in ("prompt", "chosen", "rejected")} for r in map(json.loads, raw.decode().splitlines())]
    if not rows:
        raise ValueError(f"{spec['path']} holds no rows")
    return rows, digest


def resolve_base(cfg, candidate):
    serving = yaml.safe_load(SERVING.read_text())
    base = dict(next(c for c in serving["candidates"] if c["name"] == candidate)) if candidate else dict(cfg["base"])
    models = Path(os.environ.get("AGORA_MODELS_DIR", serving["models_dir"])).expanduser()
    base["path"] = models / base["local_dir"]
    return base


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--candidate")
    ap.add_argument("--max-steps", type=int)
    ap.add_argument("--output-dir")
    a = ap.parse_args()

    import peft
    import torch
    import transformers
    import trl
    from datasets import Dataset
    from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer

    cfg_bytes = Path(a.config).read_bytes()
    cfg = yaml.safe_load(cfg_bytes)
    base = resolve_base(cfg, a.candidate)
    name = a.candidate or base.get("name", "base")
    out = ROOT / (a.output_dir or cfg["output_dir"]).format(candidate=name)
    trc, path, seed = base["trust_remote_code"], base["path"], cfg["seed"]
    steps = a.max_steps or cfg.get("max_steps", -1)

    rows, data_sha = load_data(cfg["data"], seed)
    tok = AutoTokenizer.from_pretrained(path, trust_remote_code=trc)
    # Reasoning-capable families must see the same no-thinking template for base and adapter (Pitfall 9).
    thinking_off = "enable_thinking" in (tok.chat_template or "")
    if thinking_off:
        rows = [dict(r, chat_template_kwargs={"enable_thinking": False}) for r in rows]

    # The class named in config.json keeps PEFT's key prefixes the ones vLLM maps (Pitfall 6); remote code uses Auto.
    arch = AutoConfig.from_pretrained(path, trust_remote_code=trc).architectures[0]
    cls = AutoModelForCausalLM if trc else getattr(transformers, arch)
    model = cls.from_pretrained(path, dtype=torch.bfloat16, trust_remote_code=trc)  # TRL would default to float32

    lc = peft.LoraConfig(r=cfg["lora"]["r"], lora_alpha=cfg["lora"].get("lora_alpha") or cfg["lora"]["alpha"], target_modules=base["target_modules"],
                         lora_dropout=0.0, bias="none", use_rslora=False, task_type="CAUSAL_LM")
    d = cfg["dpo"]
    args = trl.DPOConfig(output_dir=str(out), beta=d["beta"], learning_rate=d["learning_rate"], max_steps=steps,
                         num_train_epochs=d.get("num_train_epochs", 1), max_length=d["max_length"],
                         per_device_train_batch_size=d["per_device_batch_size"],
                         gradient_accumulation_steps=d["gradient_accumulation_steps"], gradient_checkpointing=True,
                         gradient_checkpointing_kwargs={"use_reentrant": False}, bf16=True, seed=seed,
                         data_seed=cfg.get("shuffle_seed", seed),
                         logging_steps=1, save_strategy="steps" if d.get("save_steps") else "no", save_steps=d.get("save_steps", 500),
                         save_only_model=True, report_to="none")
    trainer = trl.DPOTrainer(model=model, ref_model=None, args=args, train_dataset=Dataset.from_list(rows),
                             processing_class=tok, peft_config=lc)  # a tokenizer selects the text collator (Pitfall 6)

    t0 = time.time()
    trainer.train()
    hours = (time.time() - t0) / 3600
    trainer.save_model(str(out))
    log = {"method": "DPO", "candidate": name, "base_class": cls.__name__, "config_sha256": hashlib.sha256(cfg_bytes).hexdigest(),
           "data_sha256": data_sha, "rows": len(rows), "rows_trained": len(trainer.train_dataset), "seed": seed,
           "shuffle_seed": cfg.get("shuffle_seed", seed), "max_length": d["max_length"], "steps": trainer.state.global_step, "lora": cfg["lora"],
           "target_modules": base["target_modules"], "thinking_disabled_in_template": thinking_off,
           "wall_clock_hours": hours, "gpu_hours": hours * 1,
           "final_loss": next((h["loss"] for h in reversed(trainer.state.log_history) if "loss" in h), None),
           "log_history": trainer.state.log_history,
           "versions": {"torch": torch.__version__, "transformers": transformers.__version__, "peft": peft.__version__,
                        "trl": trl.__version__}}
    (out / "train_log.json").write_text(json.dumps(log, indent=2) + "\n")
    print(json.dumps(log, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
