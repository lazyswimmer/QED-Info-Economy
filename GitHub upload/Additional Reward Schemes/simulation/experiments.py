"""
experiments.py - Runs the additional reward-scheme experiments (E10, E11).

Code acknowledgment: drafted with help from an AI assistant (Claude, Anthropic).

These experiments test scoring rules that never look at the hidden truth:
peer prediction (Miller, Resnick & Zeckhauser, 2005) and the Bayesian truth
serum (Prelec, 2004). The model in this folder is the paper's model plus these
rules; for economies A, B and C it gives exactly the same results.

Usage:
    python experiments.py            # run E10 and E11 (about 6 minutes on 6 cores)
    python experiments.py e10        # run only one experiment
    set QED_WORKERS=6                # (optional) limit parallel processes if memory is low

Output: ../results/<experiment>.csv (one row per simulation run) and
        ../results/e11a_timeseries.csv
"""
import os
import sys
import time
from dataclasses import replace
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd

from infoecon import Config, run

OUT = Path(__file__).resolve().parent.parent / "results"
OUT.mkdir(exist_ok=True)
BASE = Config()
TS_KEYS = ["share_honest", "share_sensational", "share_copy", "share_investigate",
           "honest_rate", "claim_accuracy", "misleading_exposure", "audience_accuracy",
           "deceiver_view_share", "trust_deceiver", "trust_adaptive"]


def _job(args):
    cfg, tags, keep_ts = args
    summary, ts = run(cfg, keep_timeseries=keep_ts)
    summary.update(tags)
    if keep_ts:
        ts = {k: ts[k] for k in TS_KEYS}
    return summary, ts


def run_grid(name, jobs, keep_ts=False):
    t0 = time.time()
    out = []
    # QED_WORKERS limits the number of parallel processes (default: one per CPU core)
    with Pool(int(os.environ.get("QED_WORKERS", "0")) or None) as pool:
        for i, res in enumerate(pool.imap(_job, [(c, tags, keep_ts) for c, tags in jobs],
                                          chunksize=1), 1):
            out.append(res)
            if i % 50 == 0 or i == len(jobs):
                print(f"  {name}: {i}/{len(jobs)} runs ({time.time() - t0:.0f}s)", flush=True)
    df = pd.DataFrame([s for s, _ in out])
    df.to_csv(OUT / f"{name}.csv", index=False)
    print(f"{name}: {len(jobs)} runs in {time.time() - t0:.0f}s")
    return df, [ts for _, ts in out]


def save_timeseries(name, jobs, series, group_key):
    """Mean and 95% CI across seeds, for each round and each group."""
    rows = []
    groups = sorted({tags[group_key] for _, tags in jobs})
    for g in groups:
        idx = [i for i, (_, tags) in enumerate(jobs) if tags[group_key] == g]
        for k in TS_KEYS:
            arr = np.array([series[i][k] for i in idx])
            mean = arr.mean(axis=0)
            half = 1.96 * arr.std(axis=0, ddof=1) / np.sqrt(len(idx))
            for t in range(arr.shape[1]):
                rows.append({group_key: g, "metric": k, "round": t + 1,
                             "mean": mean[t], "ci_low": mean[t] - half[t], "ci_high": mean[t] + half[t]})
    pd.DataFrame(rows).to_csv(OUT / f"{name}.csv", index=False)


# ---------------------------------------------------------------------------
FILL = {"unscored (paper's model)": dict(fill_unresolved="none"),
        "peer prediction": dict(fill_unresolved="peer"),
        "truth serum": dict(fill_unresolved="bts")}


def e10_fill_unresolved(seeds=20, sweep_seeds=10):
    """Score the claims that never resolve with peer prediction or the truth serum.
    (a) evidence economy, unresolved claims chosen at random (as in the paper);
    (b) a coordinated campaign aimed at topics that can never be checked."""
    variants = dict(FILL)
    variants["every claim checked (upper bound)"] = dict(resolve_prob=1.0)
    conditions = {"independent deceivers": dict(), "coordinated campaign": dict(coordinated=True)}
    jobs = [(replace(BASE, economy="B", seed=s, **kv, **kc),
             {"variant": v, "condition": c, "seed": s})
            for v, kv in variants.items() for c, kc in conditions.items() for s in range(seeds)]
    run_grid("e10a_fill_unresolved", jobs)

    shares = [0.01, 0.02, 0.03, 0.04, 0.05, 0.075, 0.10, 0.20, 0.30]
    jobs = [(replace(BASE, economy="B", coordinated=True, targets_unverifiable=True,
                     frac_deceivers=f, seed=s, **kv),
             {"variant": v, "frac_deceivers": f, "seed": s})
            for v, kv in FILL.items() for f in shares for s in range(sweep_seeds)]
    run_grid("e10b_uncheckable_campaign", jobs)


def e11_truth_free(seeds=20, sweep_seeds=10):
    """Economies that never use the hidden truth: peer prediction (P) and the
    truth serum (S), compared with the evidence economy (B)."""
    econs = {"B: evidence (truth)": "B", "P: peer prediction": "P", "S: truth serum": "S"}
    conditions = {"independent deceivers": dict(), "coordinated campaign": dict(coordinated=True)}
    jobs = [(replace(BASE, economy=e, seed=s, **kc), {"economy": n, "condition": c,
                                                      "group": f"{n} | {c}", "seed": s})
            for n, e in econs.items() for c, kc in conditions.items() for s in range(seeds)]
    df, series = run_grid("e11a_truth_free", jobs, keep_ts=True)
    save_timeseries("e11a_timeseries", jobs, series, "group")

    jobs = [(replace(BASE, economy=e, frac_deceivers=f, seed=s), {"economy": n, "frac_deceivers": f,
                                                                "seed": s})
            for n, e in econs.items() for f in (0.0, 0.1, 0.3, 0.5) for s in range(sweep_seeds)]
    run_grid("e11b_truth_free_deceivers", jobs)

    # sensitivity: how strongly peer scores are paid, and the accuracy the platform assumes
    setups = {"P: peer prediction": dict(economy="P"), "S: truth serum": dict(economy="S"),
              "B + peer prediction fill": dict(economy="B", fill_unresolved="peer"),
              "B + truth serum fill": dict(economy="B", fill_unresolved="bts")}
    jobs = []
    for n, kv in setups.items():
        for c, kc in conditions.items():
            for param, values in (("peer_scale", (0.5, 1.0, 2.0)), ("peer_q", (0.65, 0.75, 0.85))):
                for val in values:
                    if param == "peer_q" and val == 0.75:
                        continue                      # same run as peer_scale = 1.0
                    jobs += [(replace(BASE, seed=s, **kv, **kc, **{param: val}),
                              {"setup": n, "condition": c, "param": param, "value": val, "seed": s})
                             for s in range(sweep_seeds)]
    run_grid("e11c_peer_sensitivity", jobs)


EXPERIMENTS = {"e10": e10_fill_unresolved, "e11": e11_truth_free}

if __name__ == "__main__":
    chosen = sys.argv[1:] or list(EXPERIMENTS)
    for name in chosen:
        EXPERIMENTS[name]()
