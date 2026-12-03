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

# ---- truth-free scoring (economies P and S, and filling in unresolved claims) ----
from infoecon import peer_reference, peer_prediction_scores, truth_serum_scores

# 9. Reference peers: always another post on the same topic, -1 only when alone.
rng = np.random.default_rng(0)
topic = rng.integers(0, 50, size=80)                   # sparse, so some posts are alone
ref = peer_reference(topic, 50, rng.random(80))
alone = np.bincount(topic, minlength=50)[topic] == 1
ok = (np.all(ref[~alone] != np.flatnonzero(~alone)) and np.all(topic[ref[~alone]] == topic[~alone])
      and np.all(ref[alone] == -1))
check("Reference peer is another post on the same topic", ok,
      f"{(~alone).sum()} posts with peers, {alone.sum()} alone")

# 10. Peer prediction is proper when peers are honest with accuracy qbar: the best
#     report is the belief. If peers are right only with probability Q, the best
#     report moves to 1/2 + (2Q - 1)/(2 qbar - 1) * (b - 1/2)  (clipped to [0, 1]).
def pay_vs_peer(peer_p, qbar=0.75):
    """Pay for every report on the grid when the reference peer stated peer_p."""
    p_all = np.append(grid, peer_p)
    ref = np.full(len(p_all), len(grid))
    return peer_prediction_scores(p_all, ref, qbar)[0][:len(grid)]


def best_report(b, Q, qbar=0.75):
    pr1 = Q * b + (1 - Q) * (1 - b)                       # chance the peer says "true"
    expected = pr1 * pay_vs_peer(0.9, qbar) + (1 - pr1) * pay_vs_peer(0.1, qbar)
    return grid[int(np.argmax(expected))]
gaps = [abs(best_report(b, 0.75) - b) for b in (0.6, 0.75, 0.9)]
check("Peer prediction is maximized by the true belief (honest peers)", max(gaps) < 1e-9,
      f"largest gap {max(gaps):.4f}")
pred = [min(1, max(0, 0.5 + (2 * Q - 1) / 0.5 * (0.75 - 0.5))) for Q in (0.6, 0.3)]
got = [best_report(0.75, Q) for Q in (0.6, 0.3)]
check("Peer prediction best report with unreliable peers matches formula",
      max(abs(g - e) for g, e in zip(got, pred)) < 1e-3,
      f"belief 0.75: peers right 60% -> best {got[0]:.3f} (formula {pred[0]:.3f}); "
      f"peers right 30% -> best {got[1]:.3f} (formula {pred[1]:.3f})")

# 11. Truth serum, honest world: the correct answer scores higher, and an honest
#     report beats flipping it.
q = rng.uniform(0.6, 0.9, size=(400, 1000))
Y = rng.integers(0, 2, size=(400, 100))
tp = rng.integers(0, 100, size=(400, 1000))
yp = np.take_along_axis(Y, tp, axis=1)
sig = np.where(rng.random((400, 1000)) < q, yp, 1 - yp)
p_h = np.where(sig == 1, q, 1 - q)
honest = np.mean([truth_serum_scores(p_h[i], tp[i], 100, 0.75, 1.0)[0].mean() for i in range(400)])
flip_one = []
for i in range(400):                                    # one agent flips, the rest stay honest
    pf = p_h[i].copy(); pf[0] = 1 - pf[0]
    flip_one.append(truth_serum_scores(pf, tp[i], 100, 0.75, 1.0)[0][0]
                    - truth_serum_scores(p_h[i], tp[i], 100, 0.75, 1.0)[0][0])
check("Truth serum: flipping your answer lowers your score (honest crowd)",
      np.mean(flip_one) < 0, f"average change from flipping {np.mean(flip_one):+.3f}")

# 12. New economies share the same world, and score (almost) every claim.
sums2 = {econ: run(Config(economy=econ, seed=11, **SMALL), keep_timeseries=False)[0]["world_checksum"]
         for econ in "PS"}
check("Truth-free economies share the same world", set(sums2.values()) == set(sums.values()),
      f"checksums {sums2}")
sP, _ = run(Config(economy="P", seed=5, **SMALL), keep_timeseries=False)
check("Peer-prediction economy scores every claim at once", sP["resolved_fraction"] > 0.99,
      f"scored fraction {sP['resolved_fraction']:.4f}")
sF, _ = run(Config(economy="B", fill_unresolved="peer", seed=5, **SMALL), keep_timeseries=False)
check("Filling in unresolved claims scores all claims after the delay",
      abs(sF["resolved_fraction"] - (200 - 5) / 200) < 0.01,
      f"scored fraction {sF['resolved_fraction']:.4f} vs expected {(200 - 5) / 200:.4f}")

print(f"\n{sum(results)}/{len(results)} checks passed")
