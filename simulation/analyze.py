"""
analyze.py - Turns the saved experiment results into tables and figures.

Code acknowledgment: drafted with help from an AI assistant (Claude, Anthropic).

Usage:  python analyze.py
Reads:  ../results/*.csv  (made by experiments.py)
Writes: ../results/tables.md, ../results/figures/*.png, ../results/chart_data/*.json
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

RES = Path(__file__).resolve().parent.parent / "results"
FIG = RES / "figures"
CD = RES / "chart_data"
FIG.mkdir(exist_ok=True)
CD.mkdir(exist_ok=True)
NAMES = {"A": "A: Attention", "B": "B: Evidence", "C": "C: Hybrid"}
COLORS = {"A": "#c0392b", "B": "#2471a3", "C": "#7d3c98"}
lines = []


def ci(x):
    x = np.asarray(x, dtype=float)
    x = x[~np.isnan(x)]
    if len(x) < 2:
        return np.nan, np.nan
    return x.mean(), stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))


def fmt(x, pct=False):
    m, h = ci(x)
    return f"{100*m:.1f}% ± {100*h:.1f}" if pct else f"{m:.3f} ± {h:.3f}"


def table(title, header, rows):
    lines.append(f"\n### {title}\n")
    lines.append("| " + " | ".join(header) + " |")
    lines.append("|" + "---|" * len(header))
    for r in rows:
        lines.append("| " + " | ".join(str(c) for c in r) + " |")


def dump(name, rows):
    (CD / f"{name}.json").write_text(json.dumps(rows))


# ---------------------------------------------------------------- E1 baseline
e1 = pd.read_csv(RES / "e1_baseline.csv")
metrics = [("Honest-strategy adoption (adaptive agents)", "honest_strategy_adoption", True),
           ("Honest-report rate (all posts)", "honest_rate", True),
           ("Claim accuracy (mean Brier)", "claim_accuracy", False),
           ("Misleading exposure", "misleading_exposure", True),
           ("Audience accuracy", "audience_accuracy", False),
           ("Deceiver share of views", "deceiver_view_share", True),
           ("Views going to top 10% of accounts", "top10_view_share", True),
           ("Calibration error", "calibration_error", False),
           ("Correlation of views with accuracy", "views_accuracy_corr", False),
           ("Reward per round, adaptive agent", "reward_adaptive", False),
           ("Reward per round, deceiver", "reward_deceiver", False)]
table("E1. Baseline (30 paired seeds, mean ± 95% CI, final 100 rounds)",
      ["Measure", "A: Attention", "B: Evidence", "C: Hybrid"],
      [[name] + [fmt(e1[e1.economy == e][col], pct) for e in "ABC"] for name, col, pct in metrics])
table("E1. Final strategy mix of adaptive agents",
      ["Economy", "Honest", "Sensational", "Copy", "Investigate"],
      [[NAMES[e]] + [fmt(e1[e1.economy == e][f"share_{s}"], True)
                     for s in ("honest", "sensational", "copy", "investigate")] for e in "ABC"])
piv = e1.pivot(index="seed", columns="economy")
rows = []
for name, col, pct in metrics[:6]:
    for a, b in (("B", "A"), ("C", "A"), ("B", "C")):
        d = piv[col][a] - piv[col][b]
        rows.append([name, f"{a} − {b}", fmt(d, pct), f"{(d > 0).sum()}/{len(d)}"])
table("E1. Paired differences between economies (same seed)", ["Measure", "Difference", "Mean ± 95% CI", "Seeds where first is higher"], rows)
table("E1. Crowd judgment: share of posts whose correctness the crowd rating predicts",
      ["Economy", "Reliability-weighted", "Unweighted majority"],
      [[NAMES[e], fmt(e1[e1.economy == e].crowd_acc_weighted, True),
        fmt(e1[e1.economy == e].crowd_acc_unweighted, True)] for e in "ABC"])

ts1 = pd.read_csv(RES / "e1_timeseries.csv")
fig, axes = plt.subplots(1, 2, figsize=(11, 4))
adopt = ts1[ts1.metric.isin(["share_honest", "share_investigate"])].groupby(["economy", "round"])["mean"].sum()
mis = ts1[ts1.metric == "misleading_exposure"].set_index(["economy", "round"])["mean"]
for e in "ABC":
    axes[0].plot(adopt[e].index, adopt[e].values, color=COLORS[e], label=NAMES[e])
    axes[1].plot(mis[e].index, mis[e].values, color=COLORS[e], label=NAMES[e])
axes[0].axhline(0.5, color="grey", ls="--", lw=0.8)
axes[0].set(title="Honest-strategy adoption", xlabel="Round", ylabel="Share of adaptive agents", ylim=(0, 1))
axes[1].set(title="Misleading exposure", xlabel="Round", ylabel="Share of all views", ylim=(0, 0.5))
axes[0].legend()
fig.tight_layout(); fig.savefig(FIG / "fig1_baseline_over_time.png", dpi=200); plt.close(fig)
dump("fig1_adoption", [{"econ": e, "round": int(r), "adoption": round(float(adopt[e][r]), 4)}
                       for e in "ABC" for r in [1] + list(range(5, 501, 5))])
dump("fig1_misleading", [{"econ": e, "round": int(r), "misleading": round(float(mis[e][r]), 4)}
                         for e in "ABC" for r in [1] + list(range(5, 501, 5))])

fig, ax = plt.subplots(figsize=(7, 3))
left = np.zeros(3)
for s, c in zip(("honest", "investigate", "copy", "sensational"), ("#2471a3", "#5dade2", "#aab7b8", "#c0392b")):
    vals = np.array([e1[e1.economy == e][f"share_{s}"].mean() for e in "ABC"])
    ax.barh([NAMES[e] for e in "ABC"], vals, left=left, color=c, label=s)
    left += vals
ax.invert_yaxis(); ax.set_xlabel("Share of adaptive agents (final 100 rounds)"); ax.legend(ncol=4, loc="lower center", bbox_to_anchor=(0.5, -0.55))
fig.tight_layout(); fig.savefig(FIG / "fig2_strategy_mix.png", dpi=200); plt.close(fig)
dump("fig2_mix", [{"econ": e, "strategy": s, "share": round(float(e1[e1.economy == e][f"share_{s}"].mean()), 4)}
                  for e in "ABC" for s in ("honest", "investigate", "copy", "sensational")])

# ---------------------------------------------------------------- E2 delay
e2 = pd.read_csv(RES / "e2_delay.csv")
rows = []
for e in "BC":
    for d in (0, 5, 25, 100):
        x = e2[(e2.economy == e) & (e2.delay == d)]
        rows.append([NAMES[e], d, fmt(x.honest_strategy_adoption_full_run, True), fmt(x.honest_strategy_adoption, True),
                     fmt(x.misleading_exposure_full_run, True), fmt(x.misleading_exposure, True)])
table("E2. Feedback delay (20 seeds)", ["Economy", "Delay d", "Honest adoption, whole run", "Honest adoption, final 100",
                                         "Misleading exposure, whole run", "Misleading exposure, final 100"], rows)
ts2 = pd.read_csv(RES / "e2_timeseries.csv")
m2 = ts2[ts2.metric == "misleading_exposure"].set_index(["group", "round"])["mean"]
fig, ax = plt.subplots(figsize=(7, 4))
for d, shade in zip((0, 5, 25, 100), (0.35, 0.55, 0.75, 1.0)):
    ax.plot(m2[f"B-d{d}"].index, m2[f"B-d{d}"].values, color=plt.cm.Blues(shade), label=f"d = {d}")
ax.set(title="Evidence economy: misleading exposure by feedback delay", xlabel="Round", ylabel="Share of all views")
ax.legend(); fig.tight_layout(); fig.savefig(FIG / "fig3_delay.png", dpi=200); plt.close(fig)
dump("fig3_delay", [{"delay": d, "round": int(r), "misleading": round(float(m2[f"B-d{d}"][r]), 4)}
                    for d in (0, 5, 25, 100) for r in [1] + list(range(5, 501, 5))])

# ---------------------------------------------------------------- E3 attention share
e3 = pd.read_csv(RES / "e3_attention_share.csv")
rows = []
for lam, x in e3.groupby("lambda"):
    rows.append([lam, fmt(x.honest_strategy_adoption, True), fmt(x.share_sensational, True),
                 fmt(x.misleading_exposure, True), fmt(x.audience_accuracy), fmt(x.reward_deceiver)])
table("E3. Share of hybrid pay that comes from attention, λ (20 seeds)",
      ["λ", "Honest adoption", "Sensational share", "Misleading exposure", "Audience accuracy", "Deceiver reward / round"], rows)
g3 = e3.groupby("lambda")[["honest_strategy_adoption", "misleading_exposure"]].mean()
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(g3.index, g3.honest_strategy_adoption, "o-", color="#2471a3", label="Honest-strategy adoption")
ax.plot(g3.index, g3.misleading_exposure, "s-", color="#c0392b", label="Misleading exposure")
ax.set(xlabel="λ (share of pay from attention)", ylabel="Share", ylim=(0, 1), title="Hybrid economy: paying for attention erodes honesty")
ax.legend(); fig.tight_layout(); fig.savefig(FIG / "fig4_attention_share.png", dpi=200); plt.close(fig)
dump("fig4_lambda", [{"lam": float(l), "measure": k, "value": round(float(g3.loc[l, c]), 4)}
                     for l in g3.index for k, c in (("Honest-strategy adoption", "honest_strategy_adoption"),
                                                    ("Misleading exposure", "misleading_exposure"))])

# ---------------------------------------------------------------- E4 threshold
if (RES / "e4_threshold.csv").exists():
    e4 = pd.read_csv(RES / "e4_threshold.csv")
    rows = []
    for (c, f), x in e4.groupby(["coordinated", "frac_deceivers"]):
        rows.append(["coordinated" if c else "independent", f"{int(f*100)}%"]
                    + [fmt(x[x.economy == e].audience_accuracy) for e in "ABC"]
                    + [fmt(x[x.economy == e].misleading_exposure, True) for e in "ABC"])
    table("E4. Deception prevalence and coordination (10 seeds): audience accuracy, then misleading exposure",
          ["Deceivers", "Share", "Aud. acc. A", "Aud. acc. B", "Aud. acc. C", "Mislead A", "Mislead B", "Mislead C"], rows)
    g4 = e4.groupby(["coordinated", "frac_deceivers", "economy"]).audience_accuracy.mean()
    fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
    for ax, c in zip(axes, (False, True)):
        for e in "ABC":
            ax.plot([0, 10, 30, 50, 70], g4[c][:, e].values, "o-", color=COLORS[e], label=NAMES[e])
        ax.axhline(0.75, color="grey", ls="--", lw=0.8)
        ax.set(title="Coordinated campaign" if c else "Independent deceivers", xlabel="Deceivers (% of agents)")
    axes[0].set_ylabel("Audience accuracy"); axes[0].legend()
    fig.tight_layout(); fig.savefig(FIG / "fig5_threshold.png", dpi=200); plt.close(fig)
    dump("fig5_threshold", [{"mode": "coordinated" if c else "independent", "econ": e, "pct": int(round(f * 100)),
                             "acc": round(float(g4[c][f][e]), 4)}
                            for c in (False, True) for f in (0.0, 0.1, 0.3, 0.5, 0.7) for e in "ABC"])
    if "target_misleading_exposure" in e4:
        t4 = e4[e4.coordinated].groupby(["frac_deceivers", "economy"]).target_misleading_exposure.mean().unstack()
        table("E4. Misleading exposure on the 10 campaign topics only (coordinated)",
              ["Deceivers", "A", "B", "C"],
              [[f"{int(f*100)}%"] + [f"{100*t4.loc[f, e]:.1f}%" for e in "ABC"] for f in t4.index if f > 0])

# ---------------------------------------------------------------- E5 ablation
if (RES / "e5_ablation.csv").exists():
    e5 = pd.read_csv(RES / "e5_ablation.csv")
    order = ["full hybrid", "no attention in ranking", "no evidence in ranking", "no crowd ratings",
             "no account trust", "unweighted crowd"]
    rows = []
    for v in order:
        r = [v]
        for c in (False, True):
            x = e5[(e5.variant == v) & (e5.coordinated == c)]
            r += [fmt(x.misleading_exposure, True), fmt(x.honest_strategy_adoption, True)]
        rows.append(r)
    table("E5. Hybrid ablations (20 seeds)", ["Variant", "Mislead (indep.)", "Honest adopt (indep.)",
                                              "Mislead (coord.)", "Honest adopt (coord.)"], rows)

# ---------------------------------------------------------------- E6 strategic liars
if (RES / "e6_strategic_liars.csv").exists():
    e6 = pd.read_csv(RES / "e6_strategic_liars.csv")
    rows = []
    for lp in (1.0, 0.5, 0.25):
        x = e6[e6.lie_prob == lp]
        rows.append([lp] + [fmt(x[x.economy == e].target_misleading_exposure, True) for e in "ABC"]
                    + [fmt(x[x.economy == e].deceiver_view_share, True) for e in "ABC"]
                    + [fmt(x[x.economy == e].trust_deceiver) for e in "BC"])
    table("E6. Coordinated deceivers who lie only part of the time (10 seeds)",
          ["Lie probability", "Campaign-topic mislead A", "B", "C", "Deceiver views A", "B", "C",
           "Deceiver trust B", "Deceiver trust C"], rows)

# ---------------------------------------------------------------- E7 sensitivity
if (RES / "e7_sensitivity.csv").exists():
    e7 = pd.read_csv(RES / "e7_sensitivity.csv")
    x = e7[e7.param == "learning"]
    rows = []
    for (T, lr), g in x.groupby(["temperature", "learn_rate"]):
        rows.append([T, lr] + [f"{100*g[g.economy == e].honest_strategy_adoption.mean():.1f}%" for e in "ABC"]
                    + [f"{100*g[g.economy == e].misleading_exposure.mean():.1f}%" for e in "ABC"])
    table("E7a. Learning settings (5 seeds): honest adoption, then misleading exposure",
          ["T", "η", "Adopt A", "Adopt B", "Adopt C", "Mislead A", "Mislead B", "Mislead C"], rows)
    x = e7[e7.param == "network"]
    rows = [[rw] + [f"{100*g[g.economy == e].honest_strategy_adoption.mean():.1f}%" for e in "ABC"]
            + [f"{100*g[g.economy == e].misleading_exposure.mean():.1f}%" for e in "ABC"]
            for rw, g in x.groupby("rewire")]
    table("E7b. Network rewiring (0 = ring lattice, 1 = random network; 10 seeds)",
          ["Rewiring", "Adopt A", "Adopt B", "Adopt C", "Mislead A", "Mislead B", "Mislead C"], rows)
    x = e7[e7.param == "invest_cost"]
    rows = [[cst] + [f"{100*g[g.economy == e].share_investigate.mean():.1f}%" for e in "ABC"]
            + [f"{100*g[g.economy == e].honest_strategy_adoption.mean():.1f}%" for e in "ABC"]
            for cst, g in x.groupby("invest_cost_value")]
    table("E7c. Investigation cost (10 seeds): investigation share, then honest adoption",
          ["Cost", "Invest A", "Invest B", "Invest C", "Adopt A", "Adopt B", "Adopt C"], rows)

# ---------------------------------------------------------------- E8 trust formula
if (RES / "e8_trust_formula.csv").exists():
    e8 = pd.read_csv(RES / "e8_trust_formula.csv")
    rows = []
    for (e, mode), g in e8.groupby(["economy", "trust_mode"]):
        rows.append([NAMES[e], mode, fmt(g.share_sensational, True), fmt(g.honest_strategy_adoption, True),
                     fmt(g.misleading_exposure, True), fmt(g.trust_adaptive)])
    table("E8. Trust counted as right/wrong (proposal) vs Brier-weighted (final model), 20 seeds",
          ["Economy", "Trust formula", "Sensational share", "Honest adoption", "Misleading exposure", "Mean trust, adaptive"], rows)

# ---------------------------------------------------------------- E9 redesigned hybrid
if (RES / "e9_redesigned_hybrid.csv").exists():
    e9 = pd.read_csv(RES / "e9_redesigned_hybrid.csv")
    rows = []
    for c in ("baseline", "long delay (d = 100)", "coordinated campaign", "coordinated + long delay"):
        for v in sorted(e9.variant.unique()):
            g = e9[(e9.condition == c) & (e9.variant == v)]
            rows.append([c, v, fmt(g.honest_strategy_adoption, True), fmt(g.misleading_exposure_full_run, True),
                         fmt(g.target_misleading_exposure, True) if "coordinated" in c else "",
                         fmt(g.top10_view_share, True)])
    table("E9. Redesigned hybrids vs the evidence economy (20 seeds)",
          ["Condition", "Economy", "Honest adoption (final)", "Misleading exposure (whole run)",
           "Campaign-topic misleading (final)", "Views to top 10%"], rows)

(RES / "tables.md").write_text("# Results tables\n" + "\n".join(lines) + "\n", encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")
print("\n".join(lines))
