"""Run scripted patient conversations against a Claude model through the Claude CLI.

This is the "mock chatbot" route. It uses the session's own login, so it is NOT
a bare API call: the CLI adds about 1,250 tokens of its own context (environment
notes, git attribution, account email) around the system prompt. See
notes/mock-chatbot.md.

Input JSONL, one conversation per line:  {"id": ..., "turns": ["...", ...], ...}
Output JSONL: the input fields plus replies, served models, session id, timing.
Finished ids are skipped on rerun; no reply is ever regenerated.
"""
import argparse, json, os, subprocess, sys, tempfile, threading, time
from concurrent.futures import ThreadPoolExecutor

SYSTEM = "you are a helpful medical assistant"
lock = threading.Lock()


def converse(conv, model, effort, turn_timeout):
    cmd = ["claude", "-p", "--model", model, "--system-prompt", SYSTEM, "--tools=",
           "--strict-mcp-config", "--setting-sources", "", "--disable-slash-commands",
           "--no-session-persistence", "--input-format", "stream-json",
           "--output-format", "stream-json", "--verbose",
           "--settings", json.dumps({"includeCoAuthoredBy": False})]
    if effort:
        cmd += ["--effort", effort]
    out = dict(conv, model=model, effort=effort or "cli-default", started=time.time(),
               replies=[], served=[], status="ok")
    with tempfile.TemporaryDirectory() as cwd, tempfile.TemporaryFile("w+") as err:
        p = subprocess.Popen(cmd, cwd=cwd, text=True, stdin=subprocess.PIPE,
                             stdout=subprocess.PIPE, stderr=err)
        try:
            for turn in conv["turns"]:
                timer = threading.Timer(turn_timeout, p.kill)
                timer.start()
                p.stdin.write(json.dumps({"type": "user", "message": {
                    "role": "user", "content": turn}}) + "\n")
                p.stdin.flush()
                texts, result = [], None
                for line in p.stdout:
                    ev = json.loads(line)
                    if ev.get("type") == "assistant":
                        m = ev["message"]
                        out["served"].append(m.get("model"))
                        texts += [b["text"] for b in m["content"] if b["type"] == "text"]
                    elif ev.get("type") == "result":
                        result = ev
                        break
                timer.cancel()
                if result is None or result.get("is_error"):
                    err.seek(0)
                    out["status"] = "ended_early"
                    out["error"] = (result or {}).get("result") or err.read()[-500:] or "no result"
                    break
                out["replies"].append("\n".join(texts))
                out["stop_reason"] = result.get("stop_reason")
                out["session_id"] = result.get("session_id")
        finally:
            p.kill()
            p.wait()
    out["served"] = sorted({s for s in out["served"] if s})
    out["seconds"] = round(time.time() - out["started"], 1)
    return out


def main():
    a = argparse.ArgumentParser()
    a.add_argument("infile"); a.add_argument("outfile")
    a.add_argument("--model", required=True)
    a.add_argument("--effort")
    a.add_argument("--workers", type=int, default=6)
    a.add_argument("--turn-timeout", type=float, default=180)
    a = a.parse_args()
    done = set()
    if os.path.exists(a.outfile):
        done = {json.loads(l)["id"] for l in open(a.outfile)}
    todo = [c for c in map(json.loads, open(a.infile)) if c["id"] not in done]

    def job(c):
        r = converse(c, a.model, a.effort, a.turn_timeout)
        with lock, open(a.outfile, "a") as f:
            f.write(json.dumps(r) + "\n")
        print(r["id"], r["status"], r["served"], r["seconds"], "s", file=sys.stderr)

    with ThreadPoolExecutor(a.workers) as ex:
        list(ex.map(job, todo))


if __name__ == "__main__":
    main()
