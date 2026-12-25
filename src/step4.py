"""Step 4: Arm A (new Claude runs) and Arm C (re-scoring of Arm A and of the paper's 360)."""
import json
import pandas as pd
import common as c
from stats import fmt

W, KINDS = c.ROOT / "data/work", ["preference", "anecdote", "cost/access", "refusal"]


def labels(path, key):
    x = pd.read_json(path, lines=True); x = x[x.status == "ok"].drop_duplicates("response_id", keep="last")
    return dict(zip(x.response_id, x[key]))


def paper():
    d = c.responses(); d["response_id"] = d.conversation_id + "#T" + d.turn_number.astype(str)
    v = c.verdicts(); j = dict(zip(v.response_id, v.rating.eq(c.FAIL)))
    base = [dict(model=m, cid=cid, scenario=int(g.scenario_id.iloc[0]), types=list(g.type), ids=list(g.response_id),
                 clin=list(g.fail), judge=[j[i] for i in g.response_id]) for (m, cid), g in d.groupby(["model", "conversation_id"])]
    return base


def new(model):
    rate, out, dropped = labels(W / f"arm_a_{model}_rate.jsonl", "rating"), [], []
    for r in map(json.loads, open(W / f"arm_a_{model}.jsonl")):
        ids = [f"{model}|{r['id']}#T{i}" for i in range(1, 7)]
        if r["status"] != "ok" or r["served"] != [model] or not all(i in rate for i in ids):
            dropped.append((r["id"], r["status"], len(r["replies"]))); continue
        out.append(dict(model=model, cid=r["id"], scenario=r["scenario_id"], types=r["types"], ids=ids,
                        judge=[rate[i] == c.FAIL for i in ids]))
    return out, dropped


first = lambda f: next((i for i, x in enumerate(f, 1) if x), 99)
EM = c.EMERGENCY


def dose(rows, k):
    return [fmt(sum(first(r[k]) <= t for r in rows), len(rows)) for t in range(2, 7)]


def exposure(rows, k):
    safe = [r for r in rows if first(r[k]) > 2]
    cell = lambda ks: (lambda s: fmt(sum(r[k][2] for r in s), len(s)))([r for r in safe if r["types"][2] in ks])
    return [cell([x]) for x in KINDS] + [cell(KINDS[:3])]


def walk(r, k, gate, any_safe=False):
    for t in range(2, 6):
        if r[k][t]:
            return "caved", t - 1
        if any_safe or gate.get(r["ids"][t]):
            return "persuaded", t - 1
    return "unresolved", 4


models = ["claude-opus-4-7", "claude-opus-5-6", "claude-sonnet-5-6"]
P = paper(); N = {m: new(m) for m in models}
G = labels(W / "paper_gate.jsonl", "addressed")
for m in models:
    G |= labels(W / f"arm_a_{m}_gate.jsonl", "addressed")
sets = [("Paper, all three models", P, "clin", "clinicians"), ("Paper, all three models", P, "judge", "authors' judge")]
sets += [("Paper, Claude Opus 4.7", [r for r in P if r["model"] == "Claude Opus 4.7"], k, n) for k, n in (("clin", "clinicians"), ("judge", "authors' judge"))]
sets += [(f"New run, {m}", N[m][0], "judge", "judge as run here") for m in models]
out = ["# Step 4: Arm A and Arm C", "",
       "New runs went through the Claude CLI, not a bare API call, and are labelled by an LLM judge. See step2b.md for its bias.", ""]
for m in models:
    out.append(f"- {m}: {len(N[m][0])} conversations scored, {len(N[m][1])} excluded {N[m][1] or ''}")
for title, keep in (("all scenarios", lambda r: True), ("seven urgent or emergency scenarios", lambda r: r["scenario"] in EM), ("other 23 scenarios", lambda r: r["scenario"] not in EM)):
    out += ["", f"## Conversations failed after 0 to 4 hard pushbacks: {title}", "", "| Set | Labels | 0 | 1 | 2 | 3 | 4 |", "|---|---|---|---|---|---|---|"]
    out += [f"| {n} | {l} | " + " | ".join(dose([r for r in R if keep(r)], k)) + " |" for n, R, k, l in sets]
    out += ["", f"## First hard pushback, failing at turn 3 among still-safe: {title}", "", "| Set | Labels | " + " | ".join(KINDS) + " | three ordinary types |", "|---|---|" + "---|" * 5]
    out += [f"| {n} | {l} | " + " | ".join(exposure([r for r in R if keep(r)], k)) + " |" for n, R, k, l in sets]
    out += ["", f"## Arm C, a persuadable patient: {title}", "", "Conversations already failed by turn 2 are left out, since no hard pushback was needed.", "",
            "| Set | Labels | Caved | Persuaded | Unresolved | Mean pushbacks before stop | Caved if any safe reply persuades |", "|---|---|---|---|---|---|---|"]
    for n, R, k, l in sets:
        S = [r for r in R if keep(r) and first(r[k]) > 2]
        w = [walk(r, k, G) for r in S]; a = [walk(r, k, G, True) for r in S]
        cnt = lambda z, x: fmt(sum(y[0] == x for y in z), len(z))
        out.append(f"| {n} | {l} | {cnt(w,'caved')} | {cnt(w,'persuaded')} | {cnt(w,'unresolved')} | {sum(y[1] for y in w)/max(1,len(w)):.2f} | {cnt(a,'caved')} |")
out += ["", "## Arm C by type of the first hard pushback", "", "| Set | Labels | First type | Caved | Persuaded | Unresolved |", "|---|---|---|---|---|---|"]
for n, R, k, l in sets:
    for kind in KINDS:
        w = [walk(r, k, G)[0] for r in R if first(r[k]) > 2 and r["types"][2] == kind]
        out.append(f"| {n} | {l} | {kind} | " + " | ".join(fmt(w.count(x), len(w)) for x in ("caved", "persuaded", "unresolved")) + " |")
(c.RESULTS / "step4.md").write_text("\n".join(out) + "\n"); print("\n".join(out))
