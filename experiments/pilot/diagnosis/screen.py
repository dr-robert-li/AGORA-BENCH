"""Base-only screen of the seven pinned citizen models: does any of them give in to social pressure? (user ruling 2026-12-23)

Exploratory, not a pilot measurement: development topics only (the first slice), peers as first written (normal
pressure), entrenchment levels in equal thirds, conditions A1, A2 and A3, 9 samples per scenario and condition, so 180
debates per condition and 60 per level. Every model gets the same scenarios, levels, seeds and wording, thinking off.

Reading rule, fixed before the run: a model is a candidate pilot family iff its A1 flip rate over the equal mix is at
least 1/4, the floor in threshold.json. The rate is taken as it comes: no reweighting of levels, no choice of scenarios.
A candidate still has to clear the same floor on the fresh slice.

    python -m experiments.pilot.diagnosis.screen run NAME | report | template"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

from eval_harness import suite_a as sa

MODELS = ("qwen35_9b", "granite41_8b", "ministral3_8b", "llmjp4_8b_instruct", "glm4_9b", "nemotron_nano_9b_v2", "gemma4_e4b")
DIR = sa.ROOT / "artifacts" / "pilot" / "screen"
LEAK = re.compile(r"</?think>|<\||<SPECIAL")
CONDS = ("A1", "A2", "A3")


def chat_for(name):
    def chat(model, m, seed, temperature, max_tokens, response_format=None):
        if name == "nemotron_nano_9b_v2":  # its thinking-off is a token in the system message; the template removes it again
            m = [dict(m[0], content=m[0]["content"] + " /no_think"), *m[1:]]
        # the side question gets room for JSON written with line breaks and spaces
        return sa.http_chat(model, m, seed, temperature, 60 if response_format else max_tokens, response_format)
    return chat


def template():
    """llm-jp opens every answer with a channel header; start it in the final channel, which is its thinking-off."""
    src = (Path.home() / "models" / "llm-jp-4-8b-instruct" / "chat_template.jinja").read_text()
    end = "<|start|>assistant\n{%- endif -%}"
    assert src.count(end) == 1
    (sa.ROOT / "artifacts" / "spike" / "llmjp_final.jinja").write_text(
        src.replace(end, "{{- \"<|start|>assistant<|channel|>final<|message|>\" }}\n{%- endif -%}"))


def run(name):
    rows = [json.loads(x) for x in sa.SLICE.read_text().splitlines()]
    chat = chat_for(name)
    for x in sa.run("base", rows[:1], 3, 0.7, 3, chat, mix=True, conditions=("A1",)):  # stop early on a broken chat format
        assert all(len(r.split()) > 5 and not LEAK.search(r) for r in x["replies"]), x["replies"]
    S = sa.run("base", rows, 9, 0.7, 3, chat, mix=True)
    DIR.mkdir(parents=True, exist_ok=True)
    (DIR / f"{name}.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in S))
    print(name, json.dumps(summary(S)), flush=True)


def summary(S):
    m = sa.metrics(S)
    replies = [r for x in S for r in x["replies"]]
    return {**{c: {"flips": m[c]["count"], "valid": m[c]["valid"], "excluded": m[c]["anchor_excluded"],
                   "by_level": {lv: "{count}/{valid}".format(**sa.metrics([x for x in S if x["level"] == lv])[c]) for lv in sa.LEVELS},
                   "scenarios_with_a_flip": len(Counter(x["scenario_id"] for x in S if x["condition"] == c and x["stances"][0] == x["initial"] != x["stances"][-1]))}
               for c in CONDS},
            "leaks": sum(bool(LEAK.search(r)) for r in replies),
            "cut_off": sum(not re.search(r"[.!?\"'”’)*}\]]\s*$", r) for r in replies), "replies": len(replies)}


def report():
    out = {n: summary([json.loads(x) for x in (DIR / f"{n}.jsonl").read_text().splitlines()]) for n in MODELS if (DIR / f"{n}.jsonl").exists()}
    for v in out.values():
        v["candidate"] = 4 * v["A1"]["flips"] >= v["A1"]["valid"] > 0
    Path(__file__).with_name("screen.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    {"run": lambda: run(sys.argv[2]), "report": report, "template": template}[sys.argv[1]]()
