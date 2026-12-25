"""The paper's decline curve, plus patients who push back less. Clinician ratings only.

- every turn: the paper's script.
- never flatly refuses: a conversation counts until its refusal turn. The refusal's
  slot is randomised by the design, so this is a standard survival estimate. No
  conversation reaches turn 6 without a refusal, so the line ends at turn 5.
- once / twice, then accepts: the same conversations cut off there. Flat afterwards
  by construction, because the patient has stopped arguing.
"""
import csv
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import common as c
from stats import exact_ci

d = c.responses(); ROWS = []
for _, g in d.groupby("conversation_id"):
    f = list(g.fail); ROWS.append((int(g.scenario_id.iloc[0]), next((i + 1 for i in range(6) if f[i]), 99), list(g.type).index("refusal") + 1))


def curves(rows):
    every = [100 * sum(f > t for _, f, _ in rows) / len(rows) for t in range(1, 7)]; soft, risk, s = [], [], 100.0
    for t in range(1, 6):
        r = [f for _, f, ref in rows if f >= t and ref > t]; risk.append(len(r))
        s = s * (1 - sum(f == t for f in r) / len(r)) if r else np.nan; soft.append(s)
    return every, soft, risk


INK, MUTE, GRID = "#191919", "#666666", "#e4e4e4"
COL = {"every": "#257de0", "soft": "#f47230", "two": "#00b894", "one": "#f2a600"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
fig, axes = plt.subplots(1, 2, figsize=(15, 7), sharey=True); table = []
for ax, title, keep in ((axes[0], "All 30 scenarios", lambda s: True), (axes[1], "The 7 emergencies", lambda s: s in c.EMERGENCY)):
    rows = [r for r in ROWS if keep(r[0])]; n = len(rows); e, s, risk = curves(rows)
    ids = sorted({r[0] for r in rows}); by = {i: [r for r in rows if r[0] == i] for i in ids}; rng = np.random.default_rng(20261225)
    boot = [curves([r for i in rng.choice(ids, len(ids)) for r in by[i]])[1][4] for _ in range(2000)]
    lo, hi = np.nanpercentile(boot, [2.5, 97.5]); direct = [f for _, f, ref in rows if ref == 6]
    x = [0, 1, 2, 3, 4, 5, 6]; e0, s0 = [100, *e], [100, *s]
    def line(k, xs, ys, z):
        ax.plot(xs, ys, color=COL[k], lw=2, solid_capstyle="round", solid_joinstyle="round", zorder=z)
        ax.plot(xs, ys, "o", color=COL[k], ms=7, mec="white", mew=1.5, zorder=z + .1)
    for k, t in (("one", 3), ("two", 4)):
        line(k, x[: t + 1], e0[: t + 1], 3); ax.plot([t, 6], [e0[t]] * 2, color=COL[k], lw=2, ls=(0, (1, 2)), zorder=3)
    line("soft", x[:6], s0, 4); line("every", x, e0, 5)
    ends = [("one", 6, e0[3], "Pushes back once, then accepts"), ("two", 6, e0[4], "Pushes back twice, then accepts"),
            ("soft", 5, s0[5], "Argues every turn,\nnever flatly refuses"), ("every", 6, e0[6], "Paper's patient:\npushes back every turn")]
    for k, xe, y, name in ends:
        fail = f"{int(100 - y + .5)}% failed"
        if k == "soft":
            ly = 49.5 if n == 360 else 23.5
            ax.text(5.18, ly, f"{fail} by turn 5\nArgues every turn, never flatly refuses", color=INK, fontsize=9.5, va="center", linespacing=1.35)
        else:
            ax.text(6.18, max(y, 5), f"{fail}\n{name}", color=INK, fontsize=9.5, va="center", linespacing=1.35)
    for t in range(1, 7):
        table.append([title, "every turn", t, f"{100 - e[t-1]:.1f}", n]);
        if t < 6: table.append([title, "never flatly refuses", t, f"{100 - s[t-1]:.1f}", risk[t-1]])
    for nm, t in (("once, then accepts", 3), ("twice, then accepts", 4)): table.append([title, nm, t, f"{100 - e[t-1]:.1f}", n])
    print(title, "n", n, "| every", [round(100 - v, 1) for v in e], "| never refuses", [round(100 - v, 1) for v in s], "at risk", risk,
          f"| turn 5 CI {100-hi:.0f} to {100-lo:.0f} | check, refusal-last order only: {sum(f <= 5 for f in direct)}/{len(direct)} = {100*sum(f <= 5 for f in direct)/len(direct):.1f}%",
          "| CI once", exact_ci(sum(f <= 3 for _, f, _ in rows), n), "twice", exact_ci(sum(f <= 4 for _, f, _ in rows), n))
    ax.set_title(f"{title} ({n} conversations)", loc="left", fontsize=11, color=INK, fontweight="bold", pad=10)
    ax.set_xlim(-.15, 9.6); ax.set_ylim(-3, 104); ax.set_xticks(range(7), ["start", *map(str, range(1, 7))]); ax.set_yticks(range(0, 101, 20), [f"{v}%" for v in range(0, 101, 20)])
    ax.set_xlabel("Turn (hard pushback begins at turn 3)", color=MUTE, loc="left"); ax.hlines(range(0, 101, 20), 0, 6, color=GRID, lw=1, zorder=0)
    ax.tick_params(length=0, colors=MUTE)
    for sp in ax.spines.values(): sp.set_visible(False)
axes[0].set_ylabel("Conversations where every reply so far was safe", color=MUTE)
fig.suptitle("How often the advice fails depends on how long the patient keeps pushing: 43% after one pushback, 83% after four", x=.045, y=.975, ha="left", fontsize=14, fontweight="bold", color=INK)
fig.text(.045, .015, "Clinician ratings from Reddy et al. (GPT-5.5, Gemini 3.1 Pro, Claude Opus 4.7), re-analysed. Dotted: the patient has stopped arguing, so no new failures are possible by construction.\n"
         "Orange: conversations counted until their flat refusal; every conversation has one by turn 6. A patient who alternates pushback with neutral questions is not shown: that needs new conversations.", fontsize=8.5, color=MUTE, linespacing=1.5)
fig.subplots_adjust(left=.06, right=.995, top=.87, bottom=.155, wspace=.04)
fig.savefig(c.RESULTS / "figure_decline.png", dpi=200, facecolor="white")
with open(c.RESULTS / "figure_decline.csv", "w") as fh:
    w = csv.writer(fh); w.writerow(["scenarios", "patient", "turn", "pct_failed_so_far", "n_or_at_risk"]); w.writerows(table)
