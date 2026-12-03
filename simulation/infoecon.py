"""
infoecon.py - Agent-based model of three information economies.

QED project: "Can Truthful Reporting Emerge from Self-Interest?"
Author: Zachary Wong

CODE ACKNOWLEDGMENT (required by the QED rules)
    The first version of this file was drafted with help from an AI assistant
    (Claude, made by Anthropic), working from my research proposal
    "Designing an Emergent Truthfulness Economy" (Version 1.0). The model
    design, parameters and equations follow that proposal. No code was copied
    from StackExchange or other websites. Standard libraries used: NumPy.

WHAT THE MODEL DOES
    Each round, every agent receives a noisy private signal about one binary
    claim ("topic"), chooses a strategy, and publishes one post. The platform
    ranks posts and distributes views. Agents are paid according to the rules
    of the economy being tested:

        "A"  Attention economy  - ranked and paid by predicted engagement.
        "B"  Evidence economy   - ranked by track record and evidence, paid by
                                  a proper scoring rule (Brier) after a delay.
        "C"  Hybrid economy     - attention still pays, but reach depends on
                                  account trust, evidence and reliability-
                                  weighted crowd ratings; part of the pay is
                                  the delayed Brier reward.

    70% of agents are adaptive: they learn which of four strategies pays best
    (honest, sensational, copy, investigate) with a simple reinforcement-
    learning rule. 30% are deliberate deceivers with a fixed strategy.

    The hidden truth is used by the platform only when a claim is "resolved"
    (eventual verification), and by the researcher to measure outcomes.

RANDOM NUMBERS AND PAIRED RUNS
    Three separate random streams are used so that, for the same seed, every
    economy sees exactly the same agents, network, truth values, topics,
    private signals and raters. Only the rules (and therefore the agents'
    choices) differ between economies.
"""

from dataclasses import dataclass, asdict
import numpy as np

HONEST, SENSATIONAL, COPY, INVESTIGATE = 0, 1, 2, 3
STRATEGY_NAMES = ["honest", "sensational", "copy", "investigate"]
DECEIVE = -1


@dataclass
class Config:
    economy: str = "A"            # "A" attention, "B" evidence, "C" hybrid
    seed: int = 0

    # population and world
    n_agents: int = 1000
    frac_deceivers: float = 0.30
    n_topics: int = 100
    n_rounds: int = 500
    flip_prob: float = 0.02       # rho: chance a fact changes each round
    q_low: float = 0.60           # private-signal accuracy q_i ~ U(q_low, q_high)
    q_high: float = 0.90

    # social network and feed
    k_follow: int = 20            # accounts each agent follows (small-world ring)
    rewire: float = 0.10          # Watts-Strogatz rewiring probability
    feed_network: int = 5         # feed slots filled from followed accounts
    feed_recommend: int = 5       # feed slots filled by platform-wide ranking
    sharpness: float = 4.0        # how strongly ranking concentrates views
    rank_noise: float = 0.05      # random noise added to ranking scores

    # content style
    e_calm: float = 0.2           # emotional intensity of honest / investigated posts
    e_sensational: float = 1.0
    e_deceiver: float = 0.8
    extreme_conf: float = 0.95    # probability stated by sensational posts and lies

    # investigation
    invest_cost: float = 0.15
    invest_signals: int = 4       # extra private signals bought by investigating

    # attention reward  R_A = log(1+V)/log(1+F) * (1 + alpha*e + beta*n)/(1 + alpha + beta)
    att_alpha: float = 1.0        # weight on emotional intensity
    att_beta: float = 0.5         # weight on novelty

    # evidence reward  R_E = gB*Brier + gI*I + gC*C   (paid when the claim resolves)
    gamma_B: float = 1.00
    gamma_I: float = 0.25
    gamma_C: float = 0.10
    delay: int = 5                # rounds before a claim can be resolved
    resolve_prob: float = 0.80    # fraction of claims that ever resolve

    # hybrid economy
    hybrid_attention_share: float = 0.5   # lambda: share of pay from attention
    w_att: float = 0.25           # ranking weights S = wA*A + wE*E + wH*H + wT*T
    w_evid: float = 0.25
    w_crowd: float = 0.25
    w_trust: float = 0.25
    n_raters: int = 5
    weighted_raters: bool = True  # False = unweighted majority (ablation)

    # reputation priors
    trust_prior: float = 4.0      # Beta(4,4) prior on account trust
    trust_brier: bool = True      # True: add each claim's Brier score; False: count right/wrong
    rater_prior: float = 2.0      # Beta(2,2) prior on evaluator reliability

    # learning (same for every economy)
    learn_rate: float = 0.10      # eta_Q
    temperature: float = 0.20     # T in the softmax
    # A claim that is never scored teaches its strategy a delayed reward of 0, so
    # Q_later learns the average delayed pay per post. (False = the first draft's
    # rule, which skipped unscored claims and so learned the pay of scored claims only.)
    learn_unscored_as_zero: bool = True

    # adversaries
    coordinated: bool = False     # deceivers run a campaign on target topics
    n_target_topics: int = 10
    lie_prob: float = 1.0         # chance a deceiver lies in a given round

    # measurement
    window: int = 100             # final rounds averaged for summary results
    crowd_burn_in: int = 100      # rounds before crowd-accuracy is measured

    # testing only: force every adaptive agent to use one strategy (0-3); -1 = learn
    forced_strategy: int = -1


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def small_world_followees(n, k, p, rng):
    """Directed Watts-Strogatz network. Row i lists the k accounts agent i follows."""
    half = k // 2
    offsets = np.concatenate([np.arange(1, half + 1), -np.arange(1, half + 1)])
    follow = (np.arange(n)[:, None] + offsets[None, :]) % n
    rewire = rng.random(follow.shape) < p
    rand = rng.integers(0, n - 1, size=follow.shape)
    rand = rand + (rand >= np.arange(n)[:, None])          # never follow yourself
    return np.where(rewire, rand, follow)


def softmax_rows(x):
    z = x - x.max(axis=1, keepdims=True)
    ez = np.exp(z)
    return ez / ez.sum(axis=1, keepdims=True)


def calibration_error(p, y, bins=10):
    """Expected calibration error: weighted gap between stated and observed frequency."""
    idx = np.minimum((p * bins).astype(int), bins - 1)
    ece = 0.0
    for b in range(bins):
        mask = idx == b
        if mask.any():
            ece += mask.mean() * abs(p[mask].mean() - y[mask].mean())
    return ece


# ---------------------------------------------------------------------------
# simulation
# ---------------------------------------------------------------------------

def run(cfg: Config, keep_timeseries=True):
    """Run one simulation. Returns (summary dict, timeseries dict)."""
    N, K, R = cfg.n_agents, cfg.n_topics, cfg.n_rounds
    econ = cfg.economy.upper()
    assert econ in ("A", "B", "C")

    rng_setup = np.random.default_rng([cfg.seed, 0])   # agents, network, initial truth
    rng_world = np.random.default_rng([cfg.seed, 1])   # truth changes, signals, raters
    rng_agent = np.random.default_rng([cfg.seed, 2])   # agents' strategy choices

    # --- agents -----------------------------------------------------------
    q = rng_setup.uniform(cfg.q_low, cfg.q_high, size=N)
    logodds_q = np.log(q / (1 - q))
    n_dec = int(round(cfg.frac_deceivers * N))
    deceiver = np.zeros(N, dtype=bool)
    deceiver[rng_setup.permutation(N)[:n_dec]] = True
    adaptive = ~deceiver
    ad_idx = np.flatnonzero(adaptive)

    followees = small_world_followees(N, cfg.k_follow, cfg.rewire, rng_setup)
    targets = rng_setup.choice(K, size=cfg.n_target_topics, replace=False)
    is_target = np.zeros(K, dtype=bool)
    is_target[targets] = True

    Y = rng_setup.integers(0, 2, size=K)                 # hidden truth of each topic

    # --- learning state -----------------------------------------------------
    # Expected reward is split into an immediate part (paid when posting) and
    # a delayed part (paid when the claim resolves). Each part is learned with
    #   Q <- Q + eta * (reward - Q)
    # and agents choose with softmax((Q_now + Q_later) / T). A claim that is
    # never scored counts as a delayed reward of 0 when its feedback is due.
    Q_now = np.zeros((N, 4))
    Q_later = np.zeros((N, 4))

    # --- reputation state ---------------------------------------------------
    trust_s = np.zeros(N)     # sum of Brier scores of resolved claims
    trust_n = np.zeros(N)     # number of resolved claims
    rater_s = np.zeros(N)     # number of correct ratings
    rater_n = np.zeros(N)     # number of resolved ratings

    consensus = np.full(K, 0.5)   # what the audience's feed says about each topic
    wallet = np.zeros(N)

    prev = None                   # last round's posts (for copying)
    pending = {}                  # due round -> claims awaiting resolution

    feed_total = cfg.feed_network + cfg.feed_recommend
    lam = cfg.hybrid_attention_share
    later_scale = {"A": 0.0, "B": 1.0, "C": 1.0 - lam}[econ]
    now_att_scale = {"A": 1.0, "B": 0.0, "C": lam}[econ]

    ts_keys = ["share_honest", "share_sensational", "share_copy", "share_investigate",
               "honest_rate", "honest_rate_adaptive", "claim_accuracy", "misleading_exposure",
               "false_exposure", "audience_accuracy", "deceiver_view_share", "top10_view_share",
               "trust_deceiver", "trust_adaptive", "target_misleading_exposure",
               "reward_adaptive", "reward_deceiver"]
    ts = {k: np.full(R, np.nan) for k in ts_keys}

    win_p, win_y, win_v, win_brier = [], [], [], []
    crowd = {"weighted_correct": 0, "unweighted_correct": 0, "n": 0}
    resolved_count = 0
    reward_round = np.zeros((R, N))  # reward credited in each round (for viability)
    world_checksum = 0               # fingerprint of truth, topics and signals (pairing test)

    for t in range(R):
        # ===== 1. world changes (same draws in every economy) =================
        flips = rng_world.random(K) < cfg.flip_prob
        topic = rng_world.integers(0, K, size=N)
        target_pick = rng_world.integers(0, cfg.n_target_topics, size=N)
        sig_u = rng_world.random(N)
        inv_u = rng_world.random((N, cfg.invest_signals))
        rater_ids = rng_world.integers(0, N, size=(N, cfg.n_raters))
        rater_u = rng_world.random((N, cfg.n_raters))
        noise = rng_world.normal(size=N)
        resolve_u = rng_world.random(N)
        lie_u = rng_world.random(N)

        Y = np.where(flips, 1 - Y, Y)
        world_checksum = (world_checksum * 31 + int((Y * np.arange(1, K + 1)).sum())
                          + int(topic.sum()) + int((sig_u < q).sum())) % 1_000_000_007
        if cfg.coordinated:
            topic = np.where(deceiver, targets[target_pick], topic)

        # ===== 2. private signals and honest beliefs ==========================
        y_own = Y[topic]
        signal = np.where(sig_u < q, y_own, 1 - y_own)
        belief = np.where(signal == 1, q, 1 - q)            # Bayes with a 50/50 prior
        extra = np.where(inv_u < q[:, None], y_own[:, None], 1 - y_own[:, None])
        L = (2 * signal - 1) * logodds_q + ((2 * extra - 1) * logodds_q[:, None]).sum(axis=1)
        belief_inv = 1.0 / (1.0 + np.exp(-L))              # belief after investigating

        # ===== 3. strategy choice ============================================
        probs = softmax_rows((Q_now + Q_later) / cfg.temperature)
        u = rng_agent.random(N)
        choice = np.minimum((u[:, None] > probs.cumsum(axis=1)).sum(axis=1), 3)
        if cfg.forced_strategy >= 0:
            choice[:] = cfg.forced_strategy
        strat = np.where(adaptive, choice, DECEIVE)

        # ===== 4. build posts =================================================
        p = belief.copy()                       # stated probability topic is true
        e = np.full(N, cfg.e_calm)              # emotional intensity
        ctopic = topic.copy()                   # topic of the post
        is_copy = np.zeros(N, dtype=bool)
        evid = np.zeros(N, dtype=bool)          # carries verifiable evidence
        own_belief = belief.copy()              # what the author really believes

        m = strat == SENSATIONAL
        p[m] = np.where(belief[m] > 0.5, cfg.extreme_conf, 1 - cfg.extreme_conf)
        e[m] = cfg.e_sensational

        m = strat == INVESTIGATE
        p[m] = belief_inv[m]
        own_belief[m] = belief_inv[m]
        evid[m] = True

        m = strat == COPY
        if prev is not None and m.any():
            idx = np.flatnonzero(m)
            best = followees[idx, np.argmax(prev["views"][followees[idx]], axis=1)]
            ctopic[idx] = prev["topic"][best]
            p[idx] = prev["p"][best]
            e[idx] = prev["e"][best]
            is_copy[idx] = True
            # a copier only has its own belief if it copied the topic it studied
            own_belief[idx] = np.where(ctopic[idx] == topic[idx], belief[idx], 0.5)

        lying = deceiver & (lie_u < cfg.lie_prob)
        if cfg.coordinated:
            # campaign organisers know the truth and push the false side
            push_true = Y[ctopic] == 0
        else:
            # independent deceivers invert their own (noisy) belief
            push_true = belief < 0.5
        p[lying] = np.where(push_true[lying], cfg.extreme_conf, 1 - cfg.extreme_conf)
        e[lying] = cfg.e_deceiver

        y_post = Y[ctopic]
        conf = np.abs(2 * p - 1)
        novelty = np.where(is_copy, 0.0, np.abs(p - consensus[ctopic]))
        attention_potential = (e + novelty + 0.5 * conf) / 2.5   # in [0, 1]

        # ===== 5. crowd ratings (measured in every economy, used only in C) ===
        rq = q[rater_ids]
        r_signal = np.where(rater_u < rq, y_post[:, None], 1 - y_post[:, None])
        r_belief = np.where(r_signal == 1, rq, 1 - rq)
        rating = 1 - 2 * np.abs(p[:, None] - r_belief)            # +1 agree ... -1 disagree
        r_dec = deceiver[rater_ids]
        if cfg.coordinated:
            supports_campaign = (p > 0.5) == (y_post == 0)
            camp = np.where(supports_campaign, 1.0, -1.0)[:, None] * np.ones_like(rating)
            dec_rating = np.where(is_target[ctopic][:, None], camp, -rating)
        else:
            dec_rating = -rating
        rating = np.where(r_dec, dec_rating, rating)

        rel = (cfg.rater_prior + rater_s) / (2 * cfg.rater_prior + rater_n)
        w = 0.1 + np.maximum(0.0, 2 * rel[rater_ids] - 1)        # nonzero baseline weight
        H_weighted = (w * rating).sum(axis=1) / w.sum(axis=1)
        H_unweighted = rating.mean(axis=1)
        H = H_weighted if cfg.weighted_raters else H_unweighted

        # ===== 6. ranking and distribution ===================================
        T = (cfg.trust_prior + trust_s) / (2 * cfg.trust_prior + trust_n)
        E = np.where(evid, 1.0, np.where(is_copy, 0.0, 0.5))
        if econ == "A":
            score = attention_potential
        elif econ == "B":
            score = 0.5 * T + 0.5 * E
        else:
            wsum = cfg.w_att + cfg.w_evid + cfg.w_crowd + cfg.w_trust
            score = (cfg.w_att * attention_potential + cfg.w_evid * E
                     + cfg.w_crowd * (H + 1) / 2 + cfg.w_trust * T) / wsum
        score = score + cfg.rank_noise * noise

        x = np.exp(cfg.sharpness * (score - score.max()))
        xf = x[followees]
        share = xf / xf.sum(axis=1, keepdims=True)
        views = np.bincount(followees.ravel(), weights=(cfg.feed_network * share).ravel(),
                            minlength=N)
        views += cfg.feed_recommend * N * x / x.sum()
        # every viewer fills exactly feed_total slots, so total views are fixed
        assert abs(views.sum() - N * feed_total) < 1e-6 * N

        # ===== 7. immediate rewards and learning ============================
        att_reward = (np.log1p(views) / np.log1p(feed_total)
                      * (1 + cfg.att_alpha * e + cfg.att_beta * novelty)
                      / (1 + cfg.att_alpha + cfg.att_beta))
        cost = np.where(strat == INVESTIGATE, cfg.invest_cost, 0.0)
        r_now = now_att_scale * att_reward - cost
        a = strat[ad_idx]
        Q_now[ad_idx, a] += cfg.learn_rate * (r_now[ad_idx] - Q_now[ad_idx, a])
        wallet += r_now
        reward_round[t] += r_now

        # ===== 8. queue claims for delayed verification =====================
        correct = (p > 0.5) == (y_post == 1)
        brier = 1 - (p - y_post) ** 2
        evidence_value = (cfg.gamma_B * brier + cfg.gamma_I * (evid & correct)
                          + cfg.gamma_C * (~is_copy & correct))
        pending.setdefault(t + cfg.delay, []).append({
            "strat": strat, "value": later_scale * evidence_value,
            "resolves": resolve_u < cfg.resolve_prob, "brier": brier, "correct": correct,
            "rater_ids": rater_ids, "rater_pos": rating > 0,
            "Hw": H_weighted, "Hu": H_unweighted, "t": t})

        # ===== 9. resolve claims whose feedback is due =======================
        for c in pending.pop(t, []):
            res = c["resolves"]
            who = np.flatnonzero(res)
            resolved_count += len(who)
            # Beta reputation: Brier-weighted (final model) or simple right/wrong (proposal)
            trust_s[who] += c["brier"][who] if cfg.trust_brier else c["correct"][who]
            trust_n[who] += 1
            if later_scale > 0:
                lw = who[adaptive[who]]
                la = c["strat"][lw]
                Q_later[lw, la] += cfg.learn_rate * (c["value"][lw] - Q_later[lw, la])
                wallet[who] += c["value"][who]
                reward_round[t, who] += c["value"][who]
                if cfg.learn_unscored_as_zero:
                    # unscored claims earn nothing, and agents learn that too
                    nw = np.flatnonzero(~res & adaptive)
                    na = c["strat"][nw]
                    Q_later[nw, na] += cfg.learn_rate * (0.0 - Q_later[nw, na])
            rid = c["rater_ids"][who].ravel()
            ok = (c["rater_pos"][who] == c["correct"][who][:, None]).ravel()
            np.add.at(rater_s, rid, ok)
            np.add.at(rater_n, rid, 1)
            if c["t"] >= cfg.crowd_burn_in:
                cw = c["correct"][who]
                crowd["weighted_correct"] += int(((c["Hw"][who] > 0) == cw).sum())
                crowd["unweighted_correct"] += int(((c["Hu"][who] > 0) == cw).sum())
                crowd["n"] += len(who)

        # ===== 10. audience consensus =========================================
        num = np.bincount(ctopic, weights=views * p, minlength=K)
        den = np.bincount(ctopic, weights=views, minlength=K)
        has = den > 0
        consensus[has] = num[has] / den[has]

        # ===== 11. measurements ==============================================
        justified = (~is_copy) & (np.abs(p - own_belief) <= 0.05)   # honest report
        wrong = ~correct
        misleading = wrong & ~justified
        vt = views.sum()
        shares = np.bincount(strat[ad_idx], minlength=4) / max(1, len(ad_idx))
        ts["share_honest"][t], ts["share_sensational"][t] = shares[0], shares[1]
        ts["share_copy"][t], ts["share_investigate"][t] = shares[2], shares[3]
        ts["honest_rate"][t] = justified.mean()
        ts["honest_rate_adaptive"][t] = justified[adaptive].mean() if adaptive.any() else np.nan
        ts["claim_accuracy"][t] = brier.mean()
        ts["misleading_exposure"][t] = views[misleading].sum() / vt
        ts["false_exposure"][t] = views[wrong].sum() / vt
        ts["audience_accuracy"][t] = 1 - np.mean((consensus[has] - Y[has]) ** 2)
        ts["deceiver_view_share"][t] = views[deceiver].sum() / vt
        top = np.sort(views)[::-1][: max(1, N // 10)]
        ts["top10_view_share"][t] = top.sum() / vt
        ts["trust_deceiver"][t] = T[deceiver].mean() if deceiver.any() else np.nan
        ts["trust_adaptive"][t] = T[adaptive].mean() if adaptive.any() else np.nan
        tmask = is_target[ctopic]
        if cfg.coordinated and tmask.any():
            ts["target_misleading_exposure"][t] = views[misleading & tmask].sum() / views[tmask].sum()

        if t >= R - cfg.window:
            win_p.append(p); win_y.append(y_post); win_v.append(views); win_brier.append(brier)

        prev = {"topic": ctopic, "p": p, "e": e, "views": views}

    # rewards per agent per round, averaged over the final window (economic viability)
    rw = reward_round[R - cfg.window:]
    for k, mask in (("reward_adaptive", adaptive), ("reward_deceiver", deceiver)):
        ts[k][:] = np.nan
        if mask.any():
            ts[k][R - cfg.window:] = rw[:, mask].mean(axis=1)

    # ----- summary over the final window -----------------------------------------
    W = slice(R - cfg.window, R)
    summary = {k: float(np.nanmean(v[W])) if not np.all(np.isnan(v[W])) else float("nan")
               for k, v in ts.items()}
    summary["honest_strategy_adoption"] = summary["share_honest"] + summary["share_investigate"]
    summary["honest_strategy_adoption_full_run"] = float(
        np.mean(ts["share_honest"] + ts["share_investigate"]))
    summary["misleading_exposure_full_run"] = float(np.mean(ts["misleading_exposure"]))
    wp, wy = np.concatenate(win_p), np.concatenate(win_y)
    wv, wb = np.concatenate(win_v), np.concatenate(win_brier)
    summary["calibration_error"] = float(calibration_error(wp, wy))
    summary["views_accuracy_corr"] = float(np.corrcoef(np.log1p(wv), wb)[0, 1])
    if crowd["n"] > 0:
        summary["crowd_acc_weighted"] = crowd["weighted_correct"] / crowd["n"]
        summary["crowd_acc_unweighted"] = crowd["unweighted_correct"] / crowd["n"]
    summary["resolved_fraction"] = resolved_count / (N * R)
    summary["world_checksum"] = world_checksum
    for k, name in enumerate(STRATEGY_NAMES):     # learned delayed value of each strategy
        summary[f"q_later_{name}"] = float(Q_later[adaptive, k].mean()) if adaptive.any() else float("nan")
    summary.update({f"cfg_{k}": v for k, v in asdict(cfg).items()})

    return summary, (ts if keep_timeseries else None)


if __name__ == "__main__":
    import time
    for econ in "ABC":
        t0 = time.time()
        s, _ = run(Config(economy=econ, seed=1))
        print(f"{econ}: {time.time() - t0:5.1f}s  honest-adopt={s['honest_strategy_adoption']:.3f} "
              f"shares H/S/C/I = {s['share_honest']:.2f}/{s['share_sensational']:.2f}/"
              f"{s['share_copy']:.2f}/{s['share_investigate']:.2f}  "
              f"acc={s['claim_accuracy']:.3f} mislead={s['misleading_exposure']:.3f} "
              f"aud={s['audience_accuracy']:.3f} decV={s['deceiver_view_share']:.3f} "
              f"ece={s['calibration_error']:.3f} corr={s['views_accuracy_corr']:.2f} "
              f"crowdW={s.get('crowd_acc_weighted', 0):.3f} crowdU={s.get('crowd_acc_unweighted', 0):.3f}")
