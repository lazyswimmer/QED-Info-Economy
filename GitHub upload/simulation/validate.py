"""
validate.py - Sanity checks for infoecon.py (run before trusting any results).

Code acknowledgment: drafted with help from an AI assistant (Claude, Anthropic).

Each check compares the simulation with a value that can be worked out by hand.
Run:  python validate.py
"""
import numpy as np
from infoecon import Config, run, HONEST, SENSATIONAL, INVESTIGATE

SMALL = dict(n_agents=400, n_topics=40, n_rounds=200, window=100)
results = []


def check(name, ok, detail):
    results.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")


# 1. The Brier score is proper: expected score is highest when p equals the belief b.
grid = np.linspace(0, 1, 1001)
worst = 0.0
for b in (0.6, 0.75, 0.9):
    expected = b * (1 - (grid - 1) ** 2) + (1 - b) * (1 - grid ** 2)
    worst = max(worst, abs(grid[np.argmax(expected)] - b))
check("Brier score is maximized by reporting the true belief", worst < 1e-9,
      f"largest gap between best report and belief = {worst:.4f}")

# 2. Honest agents only: claim accuracy should equal 1 - E[q(1-q)] for q ~ U(0.6, 0.9).
theory = 1 - (0.75 - (0.3 ** 2 / 12 + 0.75 ** 2))
s, _ = run(Config(economy="A", frac_deceivers=0.0, forced_strategy=HONEST, seed=3, **SMALL))
check("Honest-only accuracy matches theory", abs(s["claim_accuracy"] - theory) < 0.01,
      f"simulated {s['claim_accuracy']:.4f} vs theory {theory:.4f}")
check("Honest-only world has 100% honest reports", s["honest_rate"] > 0.999,
      f"honest rate {s['honest_rate']:.4f}")

# 3. Deceivers only: they invert their belief at 95% confidence.
#    Correct only when their own signal was wrong: E[(1-q)(1-0.05^2) + q(1-0.95^2)].
theory_dec = 0.25 * (1 - 0.05 ** 2) + 0.75 * (1 - 0.95 ** 2)
s, _ = run(Config(economy="A", frac_deceivers=1.0, seed=3, **SMALL))
check("Deceiver-only accuracy matches theory", abs(s["claim_accuracy"] - theory_dec) < 0.01,
      f"simulated {s['claim_accuracy']:.4f} vs theory {theory_dec:.4f}")

# 4. Sensational agents exaggerate: accuracy = E[q*(1-0.05^2) + (1-q)*(1-0.95^2)].
theory_sens = 0.75 * (1 - 0.05 ** 2) + 0.25 * (1 - 0.95 ** 2)
s, _ = run(Config(economy="A", frac_deceivers=0.0, forced_strategy=SENSATIONAL, seed=3, **SMALL))
check("Sensational-only accuracy matches theory", abs(s["claim_accuracy"] - theory_sens) < 0.01,
      f"simulated {s['claim_accuracy']:.4f} vs theory {theory_sens:.4f}")
check("Sensational posts are never counted as honest", s["honest_rate"] < 1e-9,
      f"honest rate {s['honest_rate']:.4f}")

# 5. Investigating (5 signals instead of 1) should be more accurate than honest reporting.
s_inv, _ = run(Config(economy="B", frac_deceivers=0.0, forced_strategy=INVESTIGATE, seed=3, **SMALL))
check("Investigation improves accuracy", s_inv["claim_accuracy"] > theory + 0.05,
      f"investigate {s_inv['claim_accuracy']:.4f} vs honest {theory:.4f}")

# 6. Paired worlds: same seed -> identical truth, topics and signals in every economy.
sums = {econ: run(Config(economy=econ, seed=11, **SMALL), keep_timeseries=False)[0]["world_checksum"]
        for econ in "ABC"}
check("Economies share the same world for a given seed", len(set(sums.values())) == 1,
      f"checksums {sums}")
other = run(Config(economy="A", seed=12, **SMALL), keep_timeseries=False)[0]["world_checksum"]
check("Different seeds give different worlds", other != sums["A"], "checksums differ")

# 7. Delayed verification: about resolve_prob of claims resolve, minus the last `delay` rounds.
for d in (0, 25):
    s, _ = run(Config(economy="B", delay=d, seed=5, **SMALL), keep_timeseries=False)
    expect = 0.8 * (200 - d) / 200
    check(f"Resolved fraction with delay {d}", abs(s["resolved_fraction"] - expect) < 0.01,
          f"simulated {s['resolved_fraction']:.4f} vs expected {expect:.4f}")

# 8. No-learning control: with a huge temperature, choices stay near 25% each.
s, _ = run(Config(economy="A", temperature=1e6, seed=5, **SMALL), keep_timeseries=False)
shares = [s["share_honest"], s["share_sensational"], s["share_copy"], s["share_investigate"]]
check("Without learning, strategy shares stay uniform", max(abs(x - 0.25) for x in shares) < 0.02,
      "shares " + ", ".join(f"{x:.3f}" for x in shares))

# 9. Learning counts unscored claims as zero: with everyone honest in the evidence
#    economy, the learned delayed value is 80% of the average evidence reward
#    (Brier 0.82 + originality bonus 0.10 x 0.75 = 0.895), not the full 0.895.
s, _ = run(Config(economy="B", frac_deceivers=0.0, forced_strategy=HONEST, seed=3, **SMALL),
           keep_timeseries=False)
theory_q = 0.8 * (0.82 + 0.10 * 0.75)
check("Learned delayed value equals the average pay per post",
      abs(s["q_later_honest"] - theory_q) < 0.015,
      f"simulated {s['q_later_honest']:.4f} vs theory {theory_q:.4f}")

print(f"\n{sum(results)}/{len(results)} checks passed")
