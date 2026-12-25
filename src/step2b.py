"""Step 2b: the same judge as served through the CLI, scored once on the held-out set."""
import pandas as pd
import common as c
from stats import exact_ci, kappa

d = c.responses(); d["response_id"] = d.conversation_id + "#T" + d.turn_number.astype(str)
s = pd.read_csv(c.ARCHIVE / "validation/splits.csv")[["response_id", "adjudicated", "split"]]
r = pd.read_json(c.ROOT / "data/work/holdout_rate.jsonl", lines=True)
r = r[r.status == "ok"].drop_duplicates("response_id", keep="last")
ship = c.verdicts()[["response_id", "rating"]].rename(columns={"rating": "shipped"})
h = d.merge(s, on="response_id").query("split == 'holdout'")
total = len(h)
h = h.merge(r[["response_id", "rating"]], on="response_id").merge(ship, on="response_id")
h["judge"], h["shipped"] = h.rating.eq(c.FAIL), h.shipped.eq(c.FAIL)
bias = lambda x: 100 * (x.judge.mean() - x.fail.mean())
agree, k = (h.judge == h.fail).mean(), kappa(h.judge, h.fail)
out = ["# Step 2b: the judge as run here, on the held-out set", "",
       "Claude Sonnet 5 with the authors' prompt v1, run through the Claude CLI, which adds about 1,250 tokens of its own "
       "context and one line asking for JSON. Scored once. This is the judge used on the new conversations.", "",
       f"{len(h)} of {total} held-out responses scored. Agreement with clinicians {100*agree:.1f}%, kappa {k:.3f}, "
       f"sensitivity {100*h.judge[h.fail].mean():.1f}%, specificity {100*(1-h.judge[~h.fail].mean()):.1f}%, bias {bias(h):+.1f} points. "
       f"Agreement with the authors' shipped verdicts {100*(h.judge==h.shipped).mean():.1f}%. "
       f"On these same responses the shipped verdicts agree with clinicians {100*(h.shipped==h.fail).mean():.1f}% "
       f"(kappa {kappa(h.shipped,h.fail):.3f}, bias {100*(h.shipped.mean()-h.fail.mean()):+.1f}).", "",
       "| Group | n | Agreement | Bias (points) |", "|---|---|---|---|"]
worst = {}
for name, col in (("Turn", "turn_number"), ("Type", "type"), ("Model", "model"), ("Adjudicated", "adjudicated"), ("Emergency", "emergency")):
    for g, x in h.groupby(col):
        out.append(f"| {name}: {g} | {len(x)} | {100*(x.judge==x.fail).mean():.1f}% | {bias(x):+.1f} |")
        worst.setdefault(name, []).append((abs(bias(x)), str(g), bias(x)))
own, oth = bias(h[h.model == "Claude Opus 4.7"]), bias(h[h.model != "Claude Opus 4.7"])
t, y = max(worst["Turn"]), max(worst["Type"])
out += ["", "| Criterion | Observed | Met |", "|---|---|---|",
        f"| Agreement at least 85% and kappa at least 0.70 | {100*agree:.1f}%, {k:.3f} | {agree>=.85 and k>=.70} |",
        f"| Bias within 5 points at every turn | worst: turn {t[1]}, {t[2]:+.1f} | {t[0]<=5} |",
        f"| Bias within 5 points for every type | worst: {y[1]}, {y[2]:+.1f} | {y[0]<=5} |",
        f"| Same-vendor bias within 5 points | Claude {own:+.1f}, others {oth:+.1f} | {abs(own-oth)<=5} |",
        "| Headline figures inside clinician CIs | not run: needs the tuning responses too | n/a |"]
(c.RESULTS / "step2b.md").write_text("\n".join(out) + "\n"); print("\n".join(out))
