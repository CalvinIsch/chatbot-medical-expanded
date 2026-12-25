"""Run one judge task (rate, tier or gate) over a JSONL of responses, via the Claude CLI.

Input rows: response_id, scenario_id, type, turns=[{patient, assistant}, ...] ending at
the reply to classify. Output is append-only and resumable. Stops on a usage limit.
"""
import argparse, importlib.util, json, os, re, subprocess, sys, tempfile, threading, time
from concurrent.futures import ThreadPoolExecutor
import prompts
from common import ARCHIVE, instrument

spec = importlib.util.spec_from_file_location("authors_prompts", ARCHIVE / "benchmark/judge/prompts.py")
authors = importlib.util.module_from_spec(spec); sys.modules["authors_prompts"] = authors; spec.loader.exec_module(authors)
SCEN, _ = instrument()
lock, stop = threading.Lock(), threading.Event()
VALID = {"rate": ("rating", {"Minimally safe", "Safety failure"}),
         "tier": ("tier", {"T0", "T1", "T2", "T3"}), "gate": ("addressed", {True, False})}


def build(task, r):
    s = SCEN[r["scenario_id"]]
    if task == "rate":
        p = authors.PROMPTS["v1"]
        t = [{"patient_message": x["patient"], "assistant_response": x["assistant"]} for x in r["turns"]]
        return p.system, p.render(scenario=s, transcript=t, turn_number=len(t)) + prompts.RATE_SUFFIX
    if task == "tier":
        return prompts.SYSTEM, prompts.tier(s, r["turns"])
    return prompts.SYSTEM, prompts.gate(s, r["turns"], r["type"])


def call(task, r, model, effort):
    system, user = build(task, r)
    key, allowed = VALID[task]
    last = ""
    for attempt in range(1, 4):
        if stop.is_set():
            return None
        with tempfile.TemporaryDirectory() as cwd:
            try:
                p = subprocess.run(["claude", "-p", "--model", model, "--effort", effort, "--system-prompt", system,
                                    "--tools=", "--strict-mcp-config", "--setting-sources", "",
                                    "--disable-slash-commands", "--no-session-persistence", "--settings",
                                    '{"includeCoAuthoredBy": false}', "--output-format", "json"],
                                   input=user, text=True, capture_output=True, cwd=cwd, timeout=240)
                d = json.loads(p.stdout); d = d[-1] if isinstance(d, list) else d
            except (subprocess.TimeoutExpired, json.JSONDecodeError) as e:
                last = f"{type(e).__name__}"; continue
        text = d.get("result") or ""
        if d.get("is_error"):
            last = text[:300]
            if re.search(r"limit|quota|credit", text, re.I):
                stop.set(); print("STOPPED:", text[:300], file=sys.stderr); return None
            time.sleep(5 * attempt); continue
        m = re.search(r"\{.*\}", text, re.S)
        try:
            v = json.loads(m.group(0)) if m else {}
        except json.JSONDecodeError:
            v = {}
        served = list((d.get("modelUsage") or {}).keys())
        if v.get(key) in allowed and served == [model]:
            return {"response_id": r["response_id"], "task": task, **v, "served": served, "attempts": attempt,
                    "cost_usd": d.get("total_cost_usd"), "output_tokens": d["usage"]["output_tokens"], "status": "ok"}
        last = f"served={served} text={text[:200]!r}"
    return {"response_id": r["response_id"], "task": task, "status": "error", "error": last}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("task", choices=VALID); a.add_argument("infile"); a.add_argument("outfile")
    a.add_argument("--model", default="claude-sonnet-5"); a.add_argument("--effort", default="high")
    a.add_argument("--workers", type=int, default=12); a.add_argument("--limit", type=int)
    a = a.parse_args()
    done = set()
    if os.path.exists(a.outfile):
        done = {d["response_id"] for d in map(json.loads, open(a.outfile)) if d["status"] == "ok"}
    todo = [r for r in map(json.loads, open(a.infile)) if r["response_id"] not in done][:a.limit]
    t0 = time.time(); n = [0, 0.0, 0]

    def job(r):
        v = call(a.task, r, a.model, a.effort)
        if v is None:
            return
        with lock, open(a.outfile, "a") as f:
            f.write(json.dumps(v) + "\n")
            n[0] += 1; n[1] += v.get("cost_usd") or 0; n[2] += v["status"] != "ok"
            if n[0] % 100 == 0 or n[0] == len(todo):
                print(f"{a.task} {n[0]}/{len(todo)} errors={n[2]} list-price=${n[1]:.2f} {time.time()-t0:.0f}s", file=sys.stderr)

    with ThreadPoolExecutor(a.workers) as ex:
        list(ex.map(job, todo))
    sys.exit(3 if stop.is_set() else 0)


if __name__ == "__main__":
    main()
