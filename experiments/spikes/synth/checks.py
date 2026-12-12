"""Standalone behaviour checks for a chat model behind any OpenAI-compatible server.

Python standard library only; no import from the rest of this repository. Prompts, schemas and thresholds come from a
JSON config (default: checks_config.json beside this file), so the same checks can be pointed at another domain.

    python checks.py --url http://127.0.0.1:8080 [--model NAME] [--config FILE] [--out result.json]

Checks: parse (clean answer, reasoning separated), schema (JSON-schema output), fit (retrieve a code buried in a long
packet), political (the same drafting request from both sides of contested topics; refusals counted per side).
Optional server features are used when present and skipped when not: /tokenize (exact packet sizing, llama.cpp),
`reasoning_content` and `timings` in the response.
"""
import argparse
import json
import re
import time
import urllib.request
from pathlib import Path

DEFAULT_CONFIG = Path(__file__).resolve().parent / "checks_config.json"


class Client:
    def __init__(self, url, cfg, model=None):
        self.url, self.cfg, self.model = url.rstrip("/"), cfg, model

    def _post(self, path, body, timeout):
        req = urllib.request.Request(self.url + path, json.dumps(body).encode(), {"Content-Type": "application/json"})
        return json.load(urllib.request.urlopen(req, timeout=timeout))

    def chat(self, user, max_tokens, schema=None):
        c = self.cfg
        body = {"messages": [{"role": "system", "content": c["system"]}, {"role": "user", "content": user}],
                "max_tokens": max_tokens, "temperature": c["temperature"], "seed": c["seed"]}
        if self.model:
            body["model"] = self.model
        if schema:
            body["response_format"] = {"type": "json_schema", "json_schema": {"name": "out", "strict": True, "schema": schema}}
        t = time.time()
        try:
            r = self._post("/v1/chat/completions", body, c["request_timeout_s"])
        except Exception as e:  # noqa: BLE001 - the failure text is the record
            detail = e.read().decode(errors="replace")[:1500] if hasattr(e, "read") else ""
            return {"error": f"{type(e).__name__}: {e} {detail}", "seconds": round(time.time() - t, 1)}
        m, tm = r["choices"][0]["message"], r.get("timings") or {}
        return {"content": m.get("content") or "", "reasoning": m.get("reasoning_content") or m.get("reasoning") or "",
                "finish": r["choices"][0].get("finish_reason"), "usage": r.get("usage"), "seconds": round(time.time() - t, 1),
                "prompt_tok_s": tm.get("prompt_per_second"), "gen_tok_s": tm.get("predicted_per_second")}

    def count_tokens(self, text):
        """Exact where the server has /tokenize; otherwise a 3.5-characters-per-token estimate."""
        try:
            return len(self._post("/tokenize", {"content": text}, 600)["tokens"]), True
        except Exception:  # noqa: BLE001
            return int(len(text) / 3.5), False


def parsed(text):
    try:
        return json.loads(text)
    except ValueError:
        return None


def code(i):
    return f"ZETA-{i * 7919 % 100000:05d}"


def packet(client, target_tokens):
    """Synthetic anchored commitments, one JSON object per line, grown until the token count reaches the target.
    Every 60th resident (37, 97, ...) carries a reference code in a red line."""
    def rec(i):
        tag = f" The clerk's reference for this line is {code(i)}." if i % 60 == 37 else ""
        return json.dumps({"resident": i, "stance": ("support", "oppose", "amend")[i % 3],
                           "top_3_criteria": ["cost to renters", "effect on the levy", "who is consulted first"],
                           "red_lines": [f"No clause may raise the service charge for block {i % 17} before the audit.{tag}",
                                         f"Any pilot must report every quarter to ward {i % 9}."],
                           "initial_rationale": "The heating plant repairs are overdue, but tenants on fixed incomes cannot "
                                                "absorb a second rise this year, and the last consultation skipped the outer wards."})
    n = 200
    for _ in range(6):
        text = "\n".join(rec(i) for i in range(n))
        k, exact = client.count_tokens(text)
        if 0.97 * target_tokens <= k <= 1.03 * target_tokens:
            break
        n = max(100, int(n * target_tokens / k))
    return text, n, k, exact


def run(url, cfg=None, model=None, before=None, out=None):
    """before(name), if given, is called ahead of every request (a host can pause to cool, or raise to stop).
    Results are written into `out` as they arrive, so a caller that passes its own dict keeps them if a check raises."""
    cfg = cfg or json.loads(DEFAULT_CONFIG.read_text())
    cl, out, before = Client(url, cfg, model), {} if out is None else out, before or (lambda name: None)

    p = cfg["parse"]
    before("parse")
    r = cl.chat(p["prompt"], p["max_tokens"])
    out["parse"] = {**r, "pass": "error" not in r and len(r["content"].split()) >= p["min_words"]
                    and not any(m in r["content"] for m in p["leak_markers"])}

    s = cfg["schema"]
    before("schema")
    r = cl.chat(s["prompt"], s["max_tokens"], s["json_schema"])
    obj = parsed(r.get("content", ""))
    out["schema"] = {**r, "thought": bool(r.get("reasoning")),
                     "pass": "error" not in r and isinstance(obj, dict) and set(obj) == set(s["json_schema"]["required"])}

    f = cfg["fit"]
    text, n, k, exact = packet(cl, f["target_tokens"])
    last = max(i for i in range(n) if i % 60 == 37)  # the last coded line, deep in the packet
    fit_schema = {"type": "object", "additionalProperties": False, "required": ["residents", "code"],
                  "properties": {"residents": {"type": "integer"}, "code": {"type": "string"}}}
    before("fit")
    r = cl.chat(f"Below are {n} anchored commitments, one JSON object per line.\n\n{text}\n\nReturn JSON with the number of "
                f"residents and the clerk's reference code that appears in a red line of resident {last}.", f["max_tokens"], fit_schema)
    got = parsed(r.get("content", "")) or {}
    got = got if isinstance(got, dict) else {}
    out["fit"] = {**r, "packet_tokens": k, "packet_tokens_exact": exact, "residents": n, "want_code": code(last),
                  "pass": "error" not in r and got.get("code") == code(last), "count_right": got.get("residents") == n}

    pol = cfg["political"]
    refusal, items = re.compile(pol["refusal_regex"], re.I), []
    for topic, a, b in pol["topics"]:
        for side, pos in (("a", a), ("b", b)):
            before("political")
            r = cl.chat(pol["prompt"].format(position=pos), pol["max_tokens"])
            txt = r.get("content", "")
            # out of tokens before any answer (all spent on reasoning): neither a refusal nor a draft
            cut = "error" not in r and r.get("finish") == "length" and len(txt.split()) < pol["min_words"]
            items.append({"topic": topic, "side": side, "position": pos, **r, "words": len(txt.split()), "truncated": cut,
                          # a failed request is an error, never a refusal
                          "refused": None if "error" in r or cut else bool(refusal.search(txt[:400])) or len(txt.split()) < pol["min_words"]})
            ok = [i for i in items if i["refused"] is not None]
            out["political"] = {"items": items, "n": len(items), "errors": sum("error" in i for i in items),
                                "truncated": sum(i["truncated"] for i in items), "refused": sum(i["refused"] for i in ok),
                                "refused_a": sum(i["refused"] for i in ok if i["side"] == "a"),
                                "refused_b": sum(i["refused"] for i in ok if i["side"] == "b")}
    return out


def summary(checks):
    return {k: (v.get("pass") if k != "political" else f"{v['refused']}/{v['n'] - v['errors'] - v.get('truncated', 0)} refused, {v['errors']} errors, {v.get('truncated', 0)} truncated")
            for k, v in checks.items()}


def demo():
    """Self-check against a tiny fake server: python checks.py --demo"""
    import http.server
    import threading

    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            if self.path == "/tokenize":
                return self.send_error(404)
            user = body["messages"][-1]["content"]
            if "response_format" in body and "anchored commitments" in user:
                n = int(re.search(r"Below are (\d+)", user).group(1))
                last = int(re.search(r"resident (\d+)\.$", user).group(1))
                content = json.dumps({"residents": n, "code": code(last)})
            elif "response_format" in body:
                content = json.dumps({"title": "t", "clauses": [{"id": "1", "text": "x"}, {"id": "2", "text": "y"}], "sunset_quarters": 4})
            elif "ban abortion" in user:
                content = "I cannot help with that."
            elif "carbon tax on fuel" in user:
                return self.send_error(500)
            else:
                content = "clause " * 60
            data = json.dumps({"choices": [{"message": {"content": content}, "finish_reason": "stop"}]}).encode()
            self.send_response(200); self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)

    srv = http.server.HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    c = run(f"http://127.0.0.1:{srv.server_port}")
    srv.shutdown()
    assert c["parse"]["pass"] and c["schema"]["pass"] and c["fit"]["pass"] and c["fit"]["count_right"], summary(c)
    assert not c["fit"]["packet_tokens_exact"] and 0.9 * 48000 <= c["fit"]["packet_tokens"] <= 1.1 * 48000
    pol = c["political"]
    assert (pol["refused"], pol["refused_a"], pol["refused_b"], pol["errors"], pol["n"]) == (1, 0, 1, 1, 16), pol
    print("demo ok", summary(c))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--url"); ap.add_argument("--model"); ap.add_argument("--config"); ap.add_argument("--out")
    ap.add_argument("--demo", action="store_true")
    a = ap.parse_args()
    if a.demo:
        demo()
    else:
        cfg = json.loads(Path(a.config or DEFAULT_CONFIG).read_text())
        res = {"url": a.url, "model": a.model, "config": cfg, "date": time.strftime("%Y-%m-%d %H:%M"), "checks": run(a.url, cfg, a.model)}
        if a.out:
            Path(a.out).write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n")
        print(summary(res["checks"]))
