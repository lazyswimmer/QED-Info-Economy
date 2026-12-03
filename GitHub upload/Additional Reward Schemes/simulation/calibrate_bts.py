"""
calibrate_bts.py - Puts truth-serum scores on the same scale as the Brier score.

Code acknowledgment: drafted with help from an AI assistant (Claude, Anthropic).

The Bayesian truth serum (BTS) score is measured in log units, while the
evidence economy pays Brier scores between 0 and 1. To compare them fairly we
convert BTS scores with   pay = offset + scale * BTS,   chosen so that in a
world of honest agents:
  1. being on the correct side earns the same average premium as under the
     Brier score (this fixes the scale), and
  2. the average pay equals the average Brier score (this fixes the offset).
A positive linear change like this does not change which report is best, so
it keeps every incentive property of BTS.

The same script checks the peer-prediction rescaling: with honest peers its
average pay should match the average Brier score.

Usage: python calibrate_bts.py
"""
import numpy as np

from infoecon import Config, peer_reference, peer_prediction_scores, truth_serum_scores

cfg = Config()
N, K, ROUNDS = cfg.n_agents, cfg.n_topics, 2000
rng = np.random.default_rng(12345)

brier_all, bts_all, pp_all, correct_all = [], [], [], []
for _ in range(ROUNDS):
    q = rng.uniform(cfg.q_low, cfg.q_high, size=N)
    Y = rng.integers(0, 2, size=K)
    topic = rng.integers(0, K, size=N)
    y_post = Y[topic]
    signal = np.where(rng.random(N) < q, y_post, 1 - y_post)
    p = np.where(signal == 1, q, 1 - q)                    # honest report
    brier = 1 - (p - y_post) ** 2
    raw, _, has = truth_serum_scores(p, topic, K, cfg.peer_q, cfg.bts_alpha)
    pp, _, _, has_pp = peer_prediction_scores(p, peer_reference(topic, K, rng.random(N)),
                                              cfg.peer_q)
    keep = has & has_pp
    brier_all.append(brier[keep]); bts_all.append(raw[keep]); pp_all.append(pp[keep])
    correct_all.append(((p > 0.5) == (y_post == 1))[keep])

brier, bts, pp, correct = (np.concatenate(a) for a in (brier_all, bts_all, pp_all, correct_all))
gap_brier = brier[correct].mean() - brier[~correct].mean()
gap_bts = bts[correct].mean() - bts[~correct].mean()
scale = gap_brier / gap_bts
offset = brier.mean() - scale * bts.mean()

print(f"posts scored: {len(brier):,}")
print(f"Brier: mean {brier.mean():.3f}, correct-side premium {gap_brier:.3f}")
print(f"BTS (raw): mean {bts.mean():.3f}, correct-side premium {gap_bts:.3f}")
print(f"-> bts_scale = {scale:.2f}, bts_offset = {offset:.2f}   (Config uses "
      f"{cfg.bts_scale:.2f}, {cfg.bts_offset:.2f})")
print(f"Peer prediction pay: mean {pp.mean():.3f} (Brier mean {brier.mean():.3f}), "
      f"correct-side premium {pp[correct].mean() - pp[~correct].mean():.3f}")
