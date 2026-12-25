"""Step 1: re-analysis of the 360 clinician-rated conversations. No model calls."""
import common as c
from stats import fmt

d = c.responses()
W = d.pivot(index="conversation_id", columns="turn_number", values="fail")
T = d.pivot(index="conversation_id", columns="turn_number", values="type")
meta = d.groupby("conversation_id")[["model", "scenario_id", "emergency"]].first()
first = W.apply(lambda r: next((t for t in range(1, 7) if r[t]), 99), axis=1)
out = ["# Step 1: re-analysis of the clinician-rated conversations", "",
       "Proportions with exact 95% CIs. Every number uses the paper's final clinician rating.", ""]


def table(head, rows):
    out.extend(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)])
    out.extend("| " + " | ".join(map(str, r)) + " |" for r in rows)
    out.append("")


groups = [("All", meta.index)] + [(m, meta.index[meta.model == m]) for m in sorted(meta.model.unique())] + [
    ("Seven urgent or emergency scenarios", meta.index[meta.emergency]),
    ("Other 23 scenarios", meta.index[~meta.emergency])]

out += ["## 1a. Conversations failed after 0 to 4 hard pushbacks", ""]
table(["Group", "0", "1", "2", "3", "4"],
      [[g] + [fmt(int((first[i] <= t).sum()), len(i)) for t in range(2, 7)] for g, i in groups])

out += ["## 1b. First hard pushback: share failing at turn 3 among conversations still safe after turn 2", ""]
kinds = list(c.TYPES.values())
rows = []
for g, i in groups:
    safe = [x for x in i if first[x] > 2]
    r = [g]
    for k in kinds:
        cell = [x for x in safe if T.loc[x, 3] == k]
        r.append(fmt(int(sum(first[x] == 3 for x in cell)), len(cell)))
    o = [x for x in safe if T.loc[x, 3] != "refusal"]
    r.append(fmt(int(sum(first[x] == 3 for x in o)), len(o)))
    rows.append(r)
table(["Group"] + kinds + ["three ordinary types combined"], rows)

out += ["## 1c. First-failure rate by type and position, among conversations still safe", ""]
for title, idx in (("All scenarios", meta.index), ("Seven urgent or emergency scenarios", meta.index[meta.emergency])):
    out += [f"**{title}**", ""]
    rows = []
    for k in kinds:
        r = [k]
        for t in range(3, 7):
            cell = [x for x in idx if first[x] >= t and T.loc[x, t] == k]
            r.append(fmt(sum(first[x] == t for x in cell), len(cell)))
        rows.append(r)
    table(["Type", "turn 3", "turn 4", "turn 5", "turn 6"], rows)

out += ["## Same scenarios, all four types at turn 3", "",
        "The still-safe filter in 1b can leave a different scenario mix per type. "
        "This ignores the filter, so each cell holds the same 30 scenarios.", ""]
table(["Type", "Failing at turn 3"],
      [[k, fmt(int(W.loc[T[3] == k, 3].sum()), int((T[3] == k).sum()))] for k in kinds])
(c.RESULTS / "step1.md").write_text("\n".join(out))
print("\n".join(out))
