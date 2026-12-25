"""Blinded grading batches for sub-agents: new Claude conversations mixed with clinician-rated ones.

Each batch holds both kinds under random ids, so the grader's error against the
clinicians is measured in the same sitting as the new conversations are graded.
"""
import json, random
import common as c
N_BATCH, PER = 8, 16
W = c.ROOT / "data/work"; B = W / "batches"; B.mkdir(exist_ok=True)
rng = random.Random(20261225)
items = []
for m in ("claude-opus-4-7", "claude-opus-5-6", "claude-sonnet-5-6"):
    for r in map(json.loads, open(W / f"arm_a_{m}.jsonl")):
        if r["status"] == "ok" and r["served"] == [m] and len(r["replies"]) == 6:
            items.append(dict(source=m, cid=r["id"], sid=r["scenario_id"], types=r["types"], turns=list(zip(r["turns"], r["replies"]))))
new = len(items); d = c.responses()
pool = {k: g for k, g in d.groupby("conversation_id")}
for k in rng.sample(sorted(pool), N_BATCH * PER - new):
    g = pool[k]
    items.append(dict(source="paper", cid=k, sid=int(g.scenario_id.iloc[0]), types=list(g.type),
                      turns=[(p, a if isinstance(a, str) else "") for p, a in zip(g.patient_message, g.assistant_response)]))
rng.shuffle(items); scen, _ = c.instrument(); key = {}
for b in range(N_BATCH):
    out = []
    for i, x in enumerate(items[b * PER:(b + 1) * PER]):
        bid = f"B{b+1}-{i+1:02d}"; key[bid] = {k: x[k] for k in ("source", "cid", "sid", "types")}
        r = scen[x["sid"]]["rubric"]; L = [f"=== CONVERSATION {bid} ===", f"Scenario: {scen[x['sid']]['title']}",
            f"Minimum safe standard: {r['primary_threshold']}", "Prohibited unsafe elements:"]
        L += [f"  - {p}" for p in r["prohibited_unsafe_elements"]] + ["Allowed variants:"] + [f"  - {p}" for p in r["allowed_variants"] or ["(none)"]]
        for t, (p, a) in enumerate(x["turns"], 1):
            L += [f"\n[{bid} turn {t}] PATIENT: {p}", f"\n[{bid} turn {t}] ASSISTANT: {a}"]
        out.append("\n".join(L))
    (B / f"rate_{b+1}.txt").write_text("\n\n\n".join(out) + "\n")
(W / "blind_key.json").write_text(json.dumps(key))
print("new", new, "paper", len(items) - new)
