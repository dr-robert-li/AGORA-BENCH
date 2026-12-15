"""Pilot of the redesigned Dilemmas search item (plan 01-12): the table-reading probe and stage 1.

    python civic_cover_pilot.py probe  --items-out FILE.json                    # build and describe, no call
    python civic_cover_pilot.py stage1 --model openai/gpt-6.3-astra --out ROWS.jsonl --max-cost 6 [--chunk 12]

probe:  12 menus at each of 24, 36 and 48 measures (civicreason.dilemmas.probe), 36 requests.
stage1: 17 kept items in each of 3 levels x 2 optimum bands, 102 requests. Each item is the search question alone
        under the neutral lead, so no scenario is shared and nothing but menu size and band differs between cells.
stage2: 67 fresh items at each level in the band stage 1 chose (8 contrast, 9 contrast, 10 lead), 201 requests.
ctx:    the search question of levels 8 to 10 as the benchmark sends it, inside its scenario, on the same scenarios as own
own:    the question of the type alone, as the benchmark sends it, on --n fresh scenarios (seeds 9100 up) per question type at
        levels 7 to 10; from level 8 the scenario's search question is left out. 52 scenarios for --n 1.
Run from the CivicReason main checkout (the runner finds the API key there); the package is taken from PKG.
The same command resumes. Requests go through the batch endpoint at the benchmark's own settings.
"""
import argparse
import json
import sys
from pathlib import Path

PKG = "/home/rli/Desktop/projects/CivicReason"  # the main checkout (the redesign branch is merged)
sys.path.insert(0, PKG)

from civicreason import batch, run  # noqa: E402
from civicreason.common import rng_for, words  # noqa: E402
from civicreason.dilemmas import cover, covertext, probe  # noqa: E402

URL = "https://openrouter.ai/api/v1"
PER_CELL = {"probe": 12, "stage1": 17, "stage2": 67, "own": 1, "ctx": 1}
BANDS = {"stage1": {level: ("lead", "contrast") for level in (8, 9, 10)},
         "stage2": {8: ("contrast",), 9: ("contrast",), 10: ("lead",)}}  # stage 2: the ladder stage 1 chose, on fresh items


def stage(name, per_cell):
    """-> (items in the shape of run.build_items, {id: what the generator logged about the item})."""
    items, records, tag = [], {}, "pilot" + name[-1]
    for level in sorted(cover.PARAMS):
        for band in BANDS[name][level]:
            kept = attempt = 0
            while kept < per_cell:
                rng = rng_for(f"{tag}/{band}", level, attempt)
                attempt += 1
                got = cover.draw(rng, level, band)
                if not got:
                    continue
                q = covertext.question(got["inst"], words(rng, len(got["inst"]["need"])), None, got["best"], got["cost"])
                base = f"cover_{band}/{level}/{kept}"
                items.append({"id": f"{base}/q0", "pair": None, "tier": tag, "theme": None, "module": f"cover_{band}", "level": level,
                              "seed": kept, "scenario": base, "prompt": q["q"] + "\n" + run.CONFIDENCE, "expected": q["final"],
                              "score": lambda final, q=q: covertext.score(q, final),
                              "parts": lambda final, q=q: covertext.outcome(q, final), "canon": None})
                records[f"{base}/q0"] = {"attempts": attempt, "inst": got["inst"], "best": got["best"],
                                         **{k: v for k, v in got["record"].items() if k != "params"}}
                kept += 1
    if name == "stage2":  # level by level in turn, so that any part of the run is balanced over the levels
        items.sort(key=lambda it: (it["seed"], it["level"]))
    return items, records


def own(n, search=False):
    """The benchmark's own requests for the Dilemmas tier at levels 7 to 10, less the search question (q1...) from level 8;
    with search, the other part: the search question of levels 8 to 10 inside its scenario."""
    cfg = {**run.CONFIG, "tiers": {"dilemmas": run.CONFIG["tiers"]["dilemmas"]}}
    items = [it for it in run.build_items(cfg, seeds=range(9100, 9100 + n))
             if (it["level"] > 7 and it["id"].rsplit("/", 1)[-1].startswith("q1")) == search and it["level"] >= 7]
    return sorted(items, key=lambda it: (it["seed"], it["level"])), {}  # seed by seed, so any part of the run is balanced


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=sorted(PER_CELL))
    ap.add_argument("--model")
    ap.add_argument("--out")
    ap.add_argument("--items-out", help="write what the generator logged about each item (stage1) or the prompts' sizes")
    ap.add_argument("--max-cost", type=float, required=False)
    ap.add_argument("--chunk", type=int, default=12)
    ap.add_argument("--parallel", type=int, default=1)
    ap.add_argument("--ids", help="comma-separated item ids: run only these")
    ap.add_argument("--max-tokens", type=int, help="output cap to send instead of the benchmark's (the re-run test of the cap)")
    ap.add_argument("--limit", type=int, help="run only the first N requests (stage 2 is ordered level by level in turn)")
    ap.add_argument("--n", type=int, help="items per cell instead of the stage's own number")
    ap.add_argument("--effort", default="medium")
    args = ap.parse_args()
    n = args.n or PER_CELL[args.stage]
    items, records = (probe.items(range(n)), {}) if args.stage == "probe" else own(n, args.stage == "ctx") if args.stage in ("own", "ctx") else stage(args.stage, n)
    for it in items:
        records.setdefault(it["id"], {})["prompt_chars"] = len(it["prompt"])
    print(f"{args.stage}: {len(items)} requests, prompts of {min(len(i['prompt']) for i in items)}-{max(len(i['prompt']) for i in items)} characters")
    if args.items_out:
        Path(args.items_out).write_text(json.dumps(records, indent=1) + "\n")
    if not (args.model and args.out):
        return
    assert args.max_cost is not None, "--max-cost is required for a run"
    items = [it for it in items if not args.ids or it["id"] in args.ids.split(",")][:args.limit]
    extra = run.options(reasoning_effort=args.effort, max_tokens=args.max_tokens)
    done = batch.run_batch(items, URL, args.model, args.out, extra=extra, api_key=run.api_key(url=URL), chunk=args.chunk,
                           max_cost=args.max_cost, poll=120, parallel=args.parallel)
    print(f"{done} rows written in this run")


if __name__ == "__main__":
    main()
