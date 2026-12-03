"""
experiments.py - Runs every experiment in the paper and saves the raw results.

Code acknowledgment: drafted with help from an AI assistant (Claude, Anthropic).

Usage:
    python experiments.py            # run everything (about 5 minutes on 16 cores)
    python experiments.py e1 e3      # run only some experiments

Output: ../results/<experiment>.csv (one row per simulation run) and
        ../results/e1_timeseries.csv, ../results/e2_timeseries.csv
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
def e1_baseline(seeds=30):
    """A vs B vs C at the baseline settings, paired by seed."""
    jobs = [(replace(BASE, economy=e, seed=s), {"economy": e, "seed": s})
            for e in "ABC" for s in range(seeds)]
    df, series = run_grid("e1_baseline", jobs, keep_ts=True)
    save_timeseries("e1_timeseries", jobs, series, "economy")


def e2_delay(seeds=20):
    """Feedback delay d in {0, 5, 25, 100} for the evidence and hybrid economies."""
    jobs = [(replace(BASE, economy=e, delay=d, seed=s), {"economy": e, "delay": d, "seed": s,
                                                         "group": f"{e}-d{d}"})
            for e in "BC" for d in (0, 5, 25, 100) for s in range(seeds)]
    df, series = run_grid("e2_delay", jobs, keep_ts=True)
    save_timeseries("e2_timeseries", jobs, series, "group")


def e3_attention_share(seeds=20):
    """How much of the hybrid's pay can come from attention before honesty collapses?"""
    jobs = [(replace(BASE, economy="C", hybrid_attention_share=lam, seed=s),
             {"lambda": lam, "seed": s})
            for lam in (0.0, 0.1, 0.25, 0.5, 0.75, 1.0) for s in range(seeds)]
    run_grid("e3_attention_share", jobs)


def e4_threshold(seeds=10):
    """Deception prevalence x coordination: is there a threshold?"""
    jobs = [(replace(BASE, economy=e, frac_deceivers=f, coordinated=c, seed=s),
             {"economy": e, "frac_deceivers": f, "coordinated": c, "seed": s})
            for e in "ABC" for f in (0.0, 0.1, 0.3, 0.5, 0.7) for c in (False, True)
            for s in range(seeds)]
    run_grid("e4_threshold", jobs)


def e5_ablation(seeds=20):
    """Remove one part of the hybrid at a time (independent and coordinated deceivers)."""
    variants = {
        "full hybrid": {},
        "no attention in ranking": {"w_att": 0.0},
        "no evidence in ranking": {"w_evid": 0.0},
        "no crowd ratings": {"w_crowd": 0.0},
        "no account trust": {"w_trust": 0.0},
        "unweighted crowd": {"weighted_raters": False},
    }
    jobs = [(replace(BASE, economy="C", coordinated=c, seed=s, **kw),
             {"variant": v, "coordinated": c, "seed": s})
            for v, kw in variants.items() for c in (False, True) for s in range(seeds)]
    run_grid("e5_ablation", jobs)


def e6_strategic_liars(seeds=10):
    """Coordinated deceivers who lie only part of the time to keep their trust up."""
    jobs = [(replace(BASE, economy=e, coordinated=True, lie_prob=lp, seed=s),
             {"economy": e, "lie_prob": lp, "seed": s})
            for e in "ABC" for lp in (1.0, 0.5, 0.25) for s in range(seeds)]
    run_grid("e6_strategic_liars", jobs)


def e7_sensitivity(seeds=10):
    """Robustness: learning settings, network shape, investigation cost."""
    jobs = []
    for e in "ABC":
        for T in (0.1, 0.2, 0.5):
            for lr in (0.05, 0.1, 0.3):
                for s in range(seeds // 2):
                    jobs.append((replace(BASE, economy=e, temperature=T, learn_rate=lr, seed=s),
                                 {"economy": e, "param": "learning", "temperature": T,
                                  "learn_rate": lr, "seed": s}))
        for rw in (0.0, 0.1, 1.0):
            for s in range(seeds):
                jobs.append((replace(BASE, economy=e, rewire=rw, seed=s),
                             {"economy": e, "param": "network", "rewire": rw, "seed": s}))
        for cost in (0.0, 0.15, 0.3, 0.5):
            for s in range(seeds):
                jobs.append((replace(BASE, economy=e, invest_cost=cost, seed=s),
                             {"economy": e, "param": "invest_cost", "invest_cost_value": cost,
                              "seed": s}))
    run_grid("e7_sensitivity", jobs)


def e8_trust_formula(seeds=20):
    """Dead end check: the proposal's right/wrong trust count vs Brier-weighted trust."""
    jobs = [(replace(BASE, economy=e, trust_brier=tb, seed=s),
             {"economy": e, "trust_mode": "Brier-weighted" if tb else "right/wrong", "seed": s})
            for e in "BC" for tb in (True, False) for s in range(seeds)]
    run_grid("e8_trust_formula", jobs)


def e9_redesigned_hybrid(seeds=20):
    """Can a hybrid that does not rank by attention beat the pure evidence economy?"""
    variants = {
        "B: evidence": dict(economy="B"),
        "C: original hybrid": dict(economy="C"),
        "C2: no attention in ranking, 10% attention pay": dict(economy="C", w_att=0.0,
                                                               hybrid_attention_share=0.1),
        "C3: no attention in ranking or pay": dict(economy="C", w_att=0.0, hybrid_attention_share=0.0),
    }
    conditions = {
        "baseline": dict(),
        "coordinated campaign": dict(coordinated=True),
        "long delay (d = 100)": dict(delay=100),
        "coordinated + long delay": dict(coordinated=True, delay=100),
    }
    jobs = [(replace(BASE, seed=s, **kv, **kc), {"variant": v, "condition": c, "seed": s})
            for v, kv in variants.items() for c, kc in conditions.items() for s in range(seeds)]
    run_grid("e9_redesigned_hybrid", jobs)


EXPERIMENTS = {"e1": e1_baseline, "e2": e2_delay, "e3": e3_attention_share, "e4": e4_threshold,
               "e5": e5_ablation, "e6": e6_strategic_liars, "e7": e7_sensitivity,
               "e8": e8_trust_formula, "e9": e9_redesigned_hybrid}

if __name__ == "__main__":
    chosen = sys.argv[1:] or list(EXPERIMENTS)
    for name in chosen:
        EXPERIMENTS[name]()
