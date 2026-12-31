"""Every CivicReason run on record, as tables to chart from (plan 01-12).

    PYTHONPATH=<CivicReason checkout> python experiments/spikes/synth/civic_chart_table.py

Reads the row files under artifacts/spike/civicreason/ (git-ignored) and writes, under experiments/spikes/synth/results/:
  civic_rows/<folder>__<file>.jsonl.gz  the rows themselves, so that nothing rests on artifacts/
  civic_levels.csv    one line per run and row of the scorer's table by level (all, tier, tier/level, tier/level/own|search)
  civic_modules.csv   one line per run, module or question type, level and part: items and their mean score
`items_current` says how many of a run's requests are on the items the checkout generates now (same expected answer for the
same id); a run on earlier items measures the same kind of question at the same size, on other numbers. Run it again after any
new run: the files are rewritten whole.
"""
import csv
import functools
import glob
import gzip
import json
import os
import shutil

from civicreason import run, score

SRC, OUT = "artifacts/spike/civicreason", "experiments/spikes/synth/results"
WHAT = {"ref": "hosted reference pilot, one scenario per module and level, five-level design",
        "ref67": "hosted probes of levels 6-7 and of levels 8-10 as first built (d810: the search that was replaced)",
        "gpt-oss-20b-v02": "local model at draft 0.2, one scenario per module and level, levels 1-5, 32,000 cap",
        "Trinity-Mini-v02": "local model at draft 0.2, one scenario per module and level, levels 1-5, 32,000 cap",
        "Inkling-2-Mini-v02": "local model at draft 0.2, stopped after 5 requests when the benchmark moved to draft 0.3",
        "hosted": "synthesizer candidate, hosted through OpenRouter (the provider's own weights, not the local 4-bit GGUF file: Ripple-65B-Preview by Together, precision not declared; Inkling-2-Mini by DeepInfra, declared fp4), draft 0.3: one scenario per module and level, levels 1-5, 64,000 cap",
        "*": "synthesizer candidate, local, draft 0.3: one scenario per module and level, levels 1-5, 64,000 cap",
        "pilot_cover": "search item pilot (probe, stage1, stage2: the search question alone) own-*: the question of the type alone, levels 7-10; ctx-*: the search question inside its scenario, levels 8-10"}
MODS = {name: mod for _, name, mod in score.modules(run.CONFIG)}


@functools.lru_cache(maxsize=None)
def expected(name, level, seed):
    sc = MODS[name].make(seed, level)
    return {f"q{q.get('pair', i)}{q.get('copy', '')}": q["final"] for i, q in enumerate(sc["questions"])}


def current(rows):
    """'matching/all' for a run whose ids are the benchmark's own on its config seeds, else ''."""
    if any(r["module"] not in MODS or r["seed"] not in (101, 102) or r["level"] not in MODS[r["module"]].LEVELS for r in rows):
        return ""
    same = sum(expected(r["module"], r["level"], r["seed"]).get(r["id"].rsplit("/", 1)[-1]) == r["expected"] for r in rows)
    return f"{same}/{len(rows)}"


def main():
    os.makedirs(f"{OUT}/civic_rows", exist_ok=True)
    levels, modules = [], []
    for path in sorted(glob.glob(f"{SRC}/*/*.jsonl")):
        if path.endswith((".batches.jsonl", ".traces.jsonl")):
            continue
        folder, name = path.split("/")[-2], os.path.basename(path)[:-6]
        with open(path, "rb") as a, gzip.GzipFile(f"{OUT}/civic_rows/{folder}__{name}.jsonl.gz", "wb", mtime=0) as b:
            shutil.copyfileobj(a, b)
        rows = score.load(path)
        s = score.summarize(rows, resamples=2000, seed=1)
        head = {"run": f"{folder}/{name}", "what": WHAT.get(folder, WHAT["*"]), "model": s["served_model"] or s["model"], "spec_version": s["spec_version"],
                "max_tokens": "/".join(map(str, s["max_tokens"])) if isinstance(s["max_tokens"], dict) else s["max_tokens"], "items_current": current(list(rows.values())), "cost_usd": s["cost_usd"]}
        for lv in s["levels"]:
            levels.append({**head, "row": lv["row"], "responses": lv["responses"], "items": lv["items"], "score": lv["score"],
                           "ci_low": lv["ci"][0], "ci_high": lv["ci"][1], "interval": lv["interval"], "completed_only": lv["completed_only"],
                           "truncation_rate": lv["truncation_rate"], "censored": lv["censored"], "no_answer_rate": lv["complete_no_answer_rate"],
                           "timeout_rate": lv["timeout_rate"], "tokens_median": lv["tokens"]["median"], "tokens_p90": lv["tokens"]["p90"],
                           "tokens_max": lv["tokens"]["max"], **{f"within_{k}": v for k, v in lv["within"].items()}})
        cells = {}
        for it in score.items(rows).values():
            cells.setdefault((it["tier"], it["module"], it["level"], it.get("part") or ""), []).append(it["score"])
        for (tier, module, level, part), v in sorted(cells.items(), key=str):
            modules.append({"run": head["run"], "model": head["model"], "spec_version": head["spec_version"], "tier": tier, "module": module,
                            "level": level, "part": part, "items": len(v), "score": round(100 * sum(v) / len(v), 2)})
    for name, table in (("civic_levels.csv", levels), ("civic_modules.csv", modules)):
        with open(f"{OUT}/{name}", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(table[0]))
            w.writeheader()
            w.writerows(table)
        print(name, len(table), "lines")


if __name__ == "__main__":
    main()
