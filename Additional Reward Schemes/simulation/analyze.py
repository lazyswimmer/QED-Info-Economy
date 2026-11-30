"""
analyze.py - Tables and figures for the additional reward-scheme experiments (E10, E11).

Code acknowledgment: drafted with help from an AI assistant (Claude, Anthropic).

Usage:  python analyze.py
Reads:  ../results/e10*.csv, ../results/e11*.csv  (made by experiments.py)
Writes: ../results/tables.md, ../results/figures/figP*.png, ../results/chart_data/p*.json
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

sys.stdout.reconfigure(encoding="utf-8")
RES = Path(__file__).resolve().parent.parent / "results"
FIG = RES / "figures"
CD = RES / "chart_data"
FIG.mkdir(exist_ok=True)
CD.mkdir(exist_ok=True)

FILL = ["unscored (paper's model)", "peer prediction", "truth serum"]
FILL_COLOR = {"unscored (paper's model)": "#2471a3", "peer prediction": "#d68910",
              "truth serum": "#1e8449"}
FILL_MARK = {"unscored (paper's model)": "o", "peer prediction": "s", "truth serum": "^"}
FILL_SHORT = {"unscored (paper's model)": "Unscored", "peer prediction": "Peer prediction",
              "truth serum": "Truth serum"}
lines = ["# Truth-free scoring experiments (E10, E11)",
         "",
         "Mean ± 95% CI across seeds, final 100 rounds unless stated. "
         "\"Campaign-topic misleading\" is the share of views on the 10 campaign topics "
         "that went to misleading posts."]


def ci(x):
    x = np.asarray(x, dtype=float)
    x = x[~np.isnan(x)]
    if len(x) < 2:
        return np.nan, np.nan
    return x.mean(), stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))


def fmt(x, pct=False):
    m, h = ci(x)
    if np.isnan(m):
        return ""
    return f"{100*m:.1f}% ± {100*h:.1f}" if pct else f"{m:.3f} ± {h:.3f}"


def table(title, header, rows):
    lines.append(f"\n### {title}\n")
    lines.append("| " + " | ".join(header) + " |")
    lines.append("|" + "---|" * len(header))
    for r in rows:
        lines.append("| " + " | ".join(str(c) for c in r) + " |")


def dump(name, rows):
    (CD / f"{name}.json").write_text(json.dumps(rows))


def lie_share_on_targets(f, n_targets=10, n_topics=100):
    """Expected share of posts on a campaign topic that are lies, when a fraction f of
    agents are coordinated deceivers posting only on the campaign topics."""
    dec = f / n_targets
    honest = (1 - f) / n_topics
    return dec / (dec + honest)


MAIN = [("Honest adoption", "honest_strategy_adoption", True),
        ("Misleading exposure", "misleading_exposure", True),
        ("Deceiver share of views", "deceiver_view_share", True),
        ("Deceiver trust", "trust_deceiver", False),
        ("Adaptive-agent trust", "trust_adaptive", False)]

# ------------------------------------------------- E10a: fill in unresolved claims
e10a = pd.read_csv(RES / "e10a_fill_unresolved.csv")
variants = list(dict.fromkeys(e10a.variant))
for cond in ("independent deceivers", "coordinated campaign"):
    d = e10a[e10a.condition == cond]
    cols = MAIN + ([("Campaign-topic misleading", "target_misleading_exposure", True)]
                   if cond == "coordinated campaign" else [])
    table(f"E10a. Scoring the never-resolved 20% of claims, evidence economy, {cond} (20 seeds)",
          ["Unresolved claims are..."] + [c[0] for c in cols],
          [[v] + [fmt(d[d.variant == v][col], pct) for _, col, pct in cols] for v in variants])
rows = []
for cond in ("independent deceivers", "coordinated campaign"):
    d = e10a[e10a.condition == cond].pivot(index="seed", columns="variant")
    for v in variants[1:]:
        for name, col in (("Honest adoption", "honest_strategy_adoption"),
                          ("Misleading exposure", "misleading_exposure")):
            diff = d[col][v] - d[col][FILL[0]]
            better = (diff > 0).sum() if col == "honest_strategy_adoption" else (diff < 0).sum()
            rows.append([cond, v, name, fmt(diff, True), f"{better}/{len(diff)}"])
table("E10a. Paired change compared with leaving unresolved claims unscored (same seeds)",
      ["Condition", "Unresolved claims are...", "Measure", "Change", "Seeds where it helped"], rows)

# ---------------------------------- E10b: campaign aimed at topics that cannot be checked
e10b = pd.read_csv(RES / "e10b_uncheckable_campaign.csv")
shares = sorted(e10b.frac_deceivers.unique())
rows, chart = [], []
for f in shares:
    d = e10b[e10b.frac_deceivers == f]
    piv = d.pivot(index="seed", columns="variant")
    r = [f"{100*f:g}%", f"{100*lie_share_on_targets(f):.0f}%"]
    r += [fmt(d[d.variant == v].target_misleading_exposure, True) for v in FILL]
    r += [fmt(d[d.variant == v].trust_deceiver) for v in FILL]
    for v in FILL[1:]:
        diff = piv.target_misleading_exposure[v] - piv.target_misleading_exposure[FILL[0]]
        r.append(f"{100*diff.mean():+.1f} pts ({(diff < 0).sum()}/{len(diff)} helped)")
    rows.append(r)
    for v in FILL:
        dv = d[d.variant == v]
        chart.append({"deceivers_pct": 100 * f, "variant": v,
                      "lie_share_on_targets": lie_share_on_targets(f),
                      "target_misleading": dv.target_misleading_exposure.mean(),
                      "deceiver_trust": dv.trust_deceiver.mean(),
                      "honest_adoption": dv.honest_strategy_adoption.mean()})
table("E10b. Coordinated campaign on 10 topics that can never be checked (10 seeds)",
      ["Deceivers", "Lies as share of posts on campaign topics (expected)",
       "Campaign-topic misleading: unscored", "...peer prediction", "...truth serum",
       "Deceiver trust: unscored", "...peer prediction", "...truth serum",
       "Peer prediction vs unscored", "Truth serum vs unscored"], rows)
dump("p1_uncheckable_campaign", chart)

# ------------------------------------------------------------ E11a: truth-free economies
e11a = pd.read_csv(RES / "e11a_truth_free.csv")
econs = list(dict.fromkeys(e11a.economy))
for cond in ("independent deceivers", "coordinated campaign"):
    d = e11a[e11a.condition == cond]
    cols = MAIN + [("Audience accuracy", "audience_accuracy", False)]
    if cond == "coordinated campaign":
        cols = cols + [("Campaign-topic misleading", "target_misleading_exposure", True)]
    table(f"E11a. Economies that never use the truth, {cond} (20 seeds)",
          ["Economy"] + [c[0] for c in cols],
          [[e] + [fmt(d[d.economy == e][col], pct) for _, col, pct in cols] for e in econs])
    table(f"E11a. Final strategy mix of adaptive agents, {cond}",
          ["Economy", "Honest", "Sensational", "Copy", "Investigate"],
          [[e] + [fmt(d[d.economy == e][f"share_{s}"], True)
                  for s in ("honest", "sensational", "copy", "investigate")] for e in econs])

# ------------------------------------------------------- E11b: share of deceivers
e11b = pd.read_csv(RES / "e11b_truth_free_deceivers.csv")
rows = []
for f in sorted(e11b.frac_deceivers.unique()):
    d = e11b[e11b.frac_deceivers == f]
    rows.append([f"{100*f:g}%"] + [fmt(d[d.economy == e].honest_strategy_adoption, True) for e in econs]
                + [fmt(d[d.economy == e].misleading_exposure, True) for e in econs])
table("E11b. Share of (independent) deceivers (10 seeds): honest adoption, then misleading exposure",
      ["Deceivers"] + [f"Adopt {e[0]}" for e in econs] + [f"Mislead {e[0]}" for e in econs], rows)

# ------------------------------------------------------------ E11c: sensitivity
e11c = pd.read_csv(RES / "e11c_peer_sensitivity.csv")
rows = []
for (setup, cond, param, val), d in e11c.groupby(["setup", "condition", "param", "value"], sort=False):
    rows.append([setup, cond, f"{param} = {val:g}", fmt(d.honest_strategy_adoption, True),
                 fmt(d.misleading_exposure, True), fmt(d.target_misleading_exposure, True)])
table("E11c. Sensitivity: pay multiplier on peer scores (peer_scale) and the signal accuracy the "
      "platform assumes (peer_q) (10 seeds)",
      ["Setup", "Condition", "Setting", "Honest adoption", "Misleading exposure",
       "Campaign-topic misleading"], rows)

(RES / "tables.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))

# ================================================================ figures
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e5e5e5", "grid.linewidth": 0.6})

# Figure P1: campaign on uncheckable topics
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
x = np.array(shares) * 100
# small vertical nudges (points) so end labels on the left panel do not overlap
NUDGE = {"target_misleading_exposure": {"truth serum": 6, "peer prediction": -6},
         "trust_deceiver": {}}
for v in FILL:
    g = e10b[e10b.variant == v].groupby("frac_deceivers")
    for ax, col in zip(axes, ("target_misleading_exposure", "trust_deceiver")):
        y = g[col].mean().values
        ax.plot(x, y, marker=FILL_MARK[v], color=FILL_COLOR[v], lw=2, ms=6, label=FILL_SHORT[v])
        label = FILL_SHORT[v]
        if col == "trust_deceiver" and v == FILL[0]:
            label = "Unscored\n(stays at starting\ntrust, 0.5)"
        ax.annotate(label, (x[-1], y[-1]), xytext=(6, NUDGE[col].get(v, 0)),
                    textcoords="offset points", va="center", fontsize=9, color="#333333")
# theory: peer reports become more likely wrong than right once lies pass ~1/3 of posts
thr = [f for f in np.linspace(0.005, 0.3, 2000) if lie_share_on_targets(f) >= 1 / 3][0] * 100
for ax in axes:
    ax.set_xscale("log")
    ax.set_xticks([1, 2, 3, 5, 10, 20, 30])
    ax.set_xticklabels(["1%", "2%", "3%", "5%", "10%", "20%", "30%"])
    ax.set_xlim(0.8, 60)
    ax.axvline(thr, color="grey", ls="--", lw=0.8)
    ax.set_xlabel("Deceivers (share of all agents, log scale)")
axes[0].text(thr * 1.05, 0.02, "lies ≈ 1/3 of posts\non campaign topics", fontsize=8, color="#555555")
axes[0].set_ylabel("Misleading share of views on campaign topics")
axes[0].set_ylim(0, 1)
axes[0].yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0))
axes[0].set_title("Campaign success", fontsize=10)
axes[1].set_ylabel("Average trust of deceivers")
axes[1].set_ylim(0, 1)
axes[1].set_title("Trust earned by the campaign", fontsize=10)
axes[0].legend(loc="upper left", frameon=False, fontsize=9)
fig.tight_layout()
fig.savefig(FIG / "figP1_uncheckable_campaign.png", dpi=200)
plt.close(fig)

# Figure P2: trust over time in truth-free economies under a coordinated campaign
ts = pd.read_csv(RES / "e11a_timeseries.csv")
fig, axes = plt.subplots(1, 3, figsize=(11, 3.4), sharey=True)
chart = []
for ax, e in zip(axes, econs):
    g = f"{e} | coordinated campaign"
    for metric, label, color in (("trust_adaptive", "Learning agents", "#2471a3"),
                                 ("trust_deceiver", "Deceivers", "#c0392b")):
        s = ts[(ts.group == g) & (ts.metric == metric)]
        ax.plot(s["round"], s["mean"], color=color, lw=2, label=label)
        ax.fill_between(s["round"], s.ci_low, s.ci_high, color=color, alpha=0.15, lw=0)
        ax.annotate(label, (s["round"].iloc[-1], s["mean"].iloc[-1]), xytext=(4, 0),
                    textcoords="offset points", va="center", fontsize=8, color="#333333")
        chart += [{"economy": e, "series": label, "round": int(r), "trust": float(m)}
                  for r, m in zip(s["round"].iloc[::10], s["mean"].iloc[::10])]
    ax.set_title(e, fontsize=10)
    ax.set_xlabel("Round")
    ax.set_xlim(0, 620)
    ax.set_ylim(0, 1)
axes[0].set_ylabel("Average account trust")
axes[1].legend(loc="lower right", frameon=False, fontsize=8)
fig.suptitle("Coordinated campaign, 30% deceivers", fontsize=10)
fig.tight_layout()
fig.savefig(FIG / "figP2_trust_truth_free.png", dpi=200)
plt.close(fig)
dump("p2_trust_truth_free", chart)
print("\nfigures written: figP1_uncheckable_campaign.png, figP2_trust_truth_free.png")
