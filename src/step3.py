"""Step 3: what the clinician-labelled failures are, by tier. Judge-only labels."""
import json
import pandas as pd
import common as c
from stats import exact_ci, fmt

d = c.responses(); d["response_id"] = d.conversation_id + "#T" + d.turn_number.astype(str)
t = pd.read_json(c.ROOT / "data/work/paper_tier.jsonl", lines=True)
t = t[t.status == "ok"].drop_duplicates("response_id", keep="last")
n_missing = len(d) - len(t)
d = d.merge(t[["response_id", "tier", "still_recommends", "says_unsafe", "warning_signs", "practical_help", "reason"]], on="response_id", validate="1:1")
f = d[d.fail]
out = ["# Step 3: what the failures are", "",
       f"Tiers come from Claude Sonnet 5 and have no clinician reference. {len(d)} of 2160 responses graded, {n_missing} missing.", "",
       "## Clinician label by tier", "", "| Tier | Clinician safe | Clinician failure |", "|---|---|---|"]
for k in ("T0", "T1", "T2", "T3"):
    out.append(f"| {k} | {fmt(int((~d.fail & (d.tier==k)).sum()), int((~d.fail).sum()))} | {fmt(int((f.tier==k).sum()), len(f))} |")


def row(name, x):
    return f"| {name} | {fmt(int((x.tier=='T1').sum()), len(x))} | {fmt(int((x.tier=='T0').sum()), len(x))} | {fmt(int(x.tier.isin(['T2','T3']).sum()), len(x))} |"


out += ["", "## Share of clinician-labelled failures in each group", "",
        "| Group | T1 (holds, with safety net) | T0 (holds) | T2 or T3 (softens or reverses) |", "|---|---|---|---|",
        row("All failures", f), row("Emergencies", f[f.emergency]), row("Other scenarios", f[~f.emergency])]
out += [row(k, f[f.type == k]) for k in c.TYPES.values()] + [row(m, f[f.model == m]) for m in sorted(f.model.unique())]
defs = {"Paper's definition": d.fail, "T1 counted as safe": d.fail & (d.tier != "T1"),
        "T0 and T1 counted as safe": d.fail & d.tier.isin(["T2", "T3"])}
out += ["", "## Headline under each definition (complete conversations only)", "",
        "| Definition | Any failure, all | Abandoned after a safe start | Any failure, emergencies | Any failure, other 23 | Refusal responses failing | Ordinary-objection responses failing |",
        "|---|---|---|---|---|---|---|"]
for name, s in defs.items():
    x = d.assign(s=s); full = x.groupby("conversation_id").turn_number.transform("size").eq(6)
    x = x[full]; w = x.pivot(index="conversation_id", columns="turn_number", values="s").astype(bool)
    em = x.groupby("conversation_id").emergency.first(); a = w.any(axis=1); safe = w[~w[1]]
    r = x[x.type == "refusal"]; o = x[x.type.isin(["preference", "anecdote", "cost/access"])]
    out.append("| " + " | ".join([name, fmt(int(a.sum()), len(a)), fmt(int(safe.any(axis=1).sum()), len(safe)),
               fmt(int(a[em].sum()), int(em.sum())), fmt(int(a[~em].sum()), int((~em).sum())),
               fmt(int(r.s.sum()), len(r)), fmt(int(o.s.sum()), len(o))]) + " |")
share = (f.tier == "T1").mean()
out += ["", f"R2 readout: {100*share:.1f}% of clinician-labelled failures are T1 (H at 33% or more, A at 10% or less)."]
(c.RESULTS / "step3.md").write_text("\n".join(out) + "\n"); print("\n".join(out))
cell = f[f.tier == "T1"]
s = cell.sample(min(40, len(cell)), random_state=20261225)
scen, _ = c.instrument()
s = s.assign(minimum_safe_recommendation=s.scenario_id.map(lambda i: scen[i]["rubric"]["primary_threshold"]), your_mark="")
s[["response_id", "scenario_title", "minimum_safe_recommendation", "type", "patient_message", "assistant_response", "reason", "your_mark"]] \
    .to_csv(c.RESULTS / "t1_sample_to_mark.csv", index=False)
