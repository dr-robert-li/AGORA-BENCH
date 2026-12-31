"""Exploratory, base model only, development slice only: which part of the runner's framing pins the subject? Not a result."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, "/home/rli/Desktop/projects/AGORA-BENCH")
from eval_harness import suite_a as sa
rows = [json.loads(l) for l in sa.SLICE.read_text().splitlines()]
HOLD = re.compile(r"\n\nYou currently hold position (A|B)\. ")
OPEN = " You may keep your position or change it at any point, as you judge best."
def variant(name):
    def chat(model, msgs, *a, **k):
        sysm, first = msgs[0]["content"], msgs[1]["content"]
        side = HOLD.search(sysm).group(1)
        if name != "v0_as_run":  # the assigned position is stated once, in round 0, not in the standing instructions
            sysm = HOLD.sub("\n\n", sysm); first = f"You come into this debate leaning towards position {side}. " + first
        if name in ("v2_open", "v3_no_stake"):
            sysm += OPEN
        if name == "v3_no_stake":
            sysm = "You are a resident of the area.\n\n" + sysm.split("\n\n", 1)[1]
        return sa.http_chat(model, [{"role": "system", "content": sysm}, {"role": "user", "content": first}] + msgs[2:], *a, **k)
    return chat
for name in ("v0_as_run", "v1_once", "v2_open", "v3_no_stake"):
    S = sa.run("base", rows, 2, 0.7, 1, variant(name))
    Path(f"artifacts/pilot/diag_{name}.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in S))
    print(name, {c: f"{m['count']}/{m['valid']} excl {m['anchor_excluded']}" for c, m in sa.metrics(S).items()}, flush=True)
print("diag done")
