# Truth-free scoring experiments (E10, E11)

Mean ± 95% CI across seeds, final 100 rounds unless stated. "Campaign-topic misleading" is the share of views on the 10 campaign topics that went to misleading posts.

### E10a. Scoring the never-resolved 20% of claims, evidence economy, independent deceivers (20 seeds)

| Unresolved claims are... | Honest adoption | Misleading exposure | Deceiver share of views | Deceiver trust | Adaptive-agent trust |
|---|---|---|---|---|---|
| unscored (paper's model) | 58.0% ± 0.2 | 10.0% ± 0.1 | 9.4% ± 0.0 | 0.327 ± 0.002 | 0.866 ± 0.001 |
| peer prediction | 62.3% ± 0.3 | 9.5% ± 0.1 | 9.9% ± 0.0 | 0.352 ± 0.002 | 0.829 ± 0.001 |
| truth serum | 64.6% ± 0.2 | 9.0% ± 0.1 | 9.3% ± 0.0 | 0.396 ± 0.002 | 0.875 ± 0.001 |
| every claim checked (upper bound) | 65.2% ± 0.2 | 7.9% ± 0.1 | 8.1% ± 0.0 | 0.326 ± 0.002 | 0.879 ± 0.001 |

### E10a. Scoring the never-resolved 20% of claims, evidence economy, coordinated campaign (20 seeds)

| Unresolved claims are... | Honest adoption | Misleading exposure | Deceiver share of views | Deceiver trust | Adaptive-agent trust | Campaign-topic misleading |
|---|---|---|---|---|---|---|
| unscored (paper's model) | 58.0% ± 0.2 | 9.4% ± 0.1 | 6.2% ± 0.0 | 0.106 ± 0.000 | 0.866 ± 0.001 | 42.1% ± 0.2 |
| peer prediction | 62.6% ± 0.3 | 9.8% ± 0.1 | 7.7% ± 0.0 | 0.249 ± 0.001 | 0.846 ± 0.001 | 46.9% ± 0.2 |
| truth serum | 63.4% ± 0.2 | 10.0% ± 0.1 | 7.8% ± 0.0 | 0.274 ± 0.000 | 0.854 ± 0.001 | 47.4% ± 0.2 |
| every claim checked (upper bound) | 65.2% ± 0.2 | 7.3% ± 0.0 | 5.3% ± 0.0 | 0.105 ± 0.000 | 0.879 ± 0.001 | 37.4% ± 0.2 |

### E10a. Paired change compared with leaving unresolved claims unscored (same seeds)

| Condition | Unresolved claims are... | Measure | Change | Seeds where it helped |
|---|---|---|---|---|
| independent deceivers | peer prediction | Honest adoption | 4.3% ± 0.3 | 20/20 |
| independent deceivers | peer prediction | Misleading exposure | -0.5% ± 0.1 | 20/20 |
| independent deceivers | truth serum | Honest adoption | 6.6% ± 0.3 | 20/20 |
| independent deceivers | truth serum | Misleading exposure | -0.9% ± 0.1 | 20/20 |
| independent deceivers | every claim checked (upper bound) | Honest adoption | 7.2% ± 0.3 | 20/20 |
| independent deceivers | every claim checked (upper bound) | Misleading exposure | -2.1% ± 0.1 | 20/20 |
| coordinated campaign | peer prediction | Honest adoption | 4.5% ± 0.3 | 20/20 |
| coordinated campaign | peer prediction | Misleading exposure | 0.4% ± 0.1 | 0/20 |
| coordinated campaign | truth serum | Honest adoption | 5.4% ± 0.3 | 20/20 |
| coordinated campaign | truth serum | Misleading exposure | 0.7% ± 0.1 | 0/20 |
| coordinated campaign | every claim checked (upper bound) | Honest adoption | 7.2% ± 0.3 | 20/20 |
| coordinated campaign | every claim checked (upper bound) | Misleading exposure | -2.1% ± 0.1 | 20/20 |

### E10b. Coordinated campaign on 10 topics that can never be checked (10 seeds)

| Deceivers | Lies as share of posts on campaign topics (expected) | Campaign-topic misleading: unscored | ...peer prediction | ...truth serum | Deceiver trust: unscored | ...peer prediction | ...truth serum | Peer prediction vs unscored | Truth serum vs unscored |
|---|---|---|---|---|---|---|---|---|---|
| 1% | 9% | 7.2% ± 0.2 | 4.3% ± 0.1 | 4.7% ± 0.1 | 0.500 ± 0.000 | 0.281 ± 0.005 | 0.397 ± 0.006 | -2.9 pts (10/10 helped) | -2.5 pts (10/10 helped) |
| 2% | 17% | 10.4% ± 0.2 | 7.0% ± 0.1 | 8.1% ± 0.2 | 0.500 ± 0.000 | 0.343 ± 0.003 | 0.510 ± 0.004 | -3.4 pts (10/10 helped) | -2.3 pts (10/10 helped) |
| 3% | 24% | 13.4% ± 0.2 | 10.1% ± 0.2 | 12.4% ± 0.2 | 0.500 ± 0.000 | 0.395 ± 0.003 | 0.603 ± 0.003 | -3.4 pts (10/10 helped) | -1.1 pts (10/10 helped) |
| 4% | 29% | 16.4% ± 0.2 | 13.5% ± 0.2 | 17.1% ± 0.3 | 0.500 ± 0.000 | 0.442 ± 0.003 | 0.675 ± 0.003 | -2.8 pts (10/10 helped) | +0.7 pts (0/10 helped) |
| 5% | 34% | 19.1% ± 0.2 | 17.0% ± 0.2 | 22.0% ± 0.3 | 0.500 ± 0.000 | 0.480 ± 0.003 | 0.731 ± 0.002 | -2.1 pts (10/10 helped) | +2.9 pts (0/10 helped) |
| 7.5% | 45% | 25.5% ± 0.3 | 26.4% ± 0.4 | 34.1% ± 0.3 | 0.500 ± 0.000 | 0.560 ± 0.003 | 0.826 ± 0.001 | +0.9 pts (0/10 helped) | +8.6 pts (0/10 helped) |
| 10% | 53% | 31.3% ± 0.3 | 35.1% ± 0.4 | 44.3% ± 0.4 | 0.500 ± 0.000 | 0.618 ± 0.003 | 0.880 ± 0.001 | +3.8 pts (0/10 helped) | +13.0 pts (0/10 helped) |
| 20% | 71% | 49.3% ± 0.3 | 61.6% ± 0.3 | 68.7% ± 0.3 | 0.500 ± 0.000 | 0.756 ± 0.001 | 0.948 ± 0.000 | +12.3 pts (0/10 helped) | +19.4 pts (0/10 helped) |
| 30% | 81% | 62.1% ± 0.3 | 75.9% ± 0.2 | 79.8% ± 0.2 | 0.500 ± 0.000 | 0.826 ± 0.001 | 0.947 ± 0.001 | +13.8 pts (0/10 helped) | +17.7 pts (0/10 helped) |

### E11a. Economies that never use the truth, independent deceivers (20 seeds)

| Economy | Honest adoption | Misleading exposure | Deceiver share of views | Deceiver trust | Adaptive-agent trust | Audience accuracy |
|---|---|---|---|---|---|---|
| B: evidence (truth) | 58.0% ± 0.2 | 10.0% ± 0.1 | 9.4% ± 0.0 | 0.327 ± 0.002 | 0.866 ± 0.001 | 0.915 ± 0.001 |
| P: peer prediction | 45.6% ± 0.5 | 20.9% ± 0.2 | 22.8% ± 0.2 | 0.468 ± 0.001 | 0.651 ± 0.002 | 0.835 ± 0.002 |
| S: truth serum | 62.3% ± 0.3 | 14.9% ± 0.1 | 16.2% ± 0.1 | 0.685 ± 0.001 | 0.872 ± 0.001 | 0.890 ± 0.001 |

### E11a. Final strategy mix of adaptive agents, independent deceivers

| Economy | Honest | Sensational | Copy | Investigate |
|---|---|---|---|---|
| B: evidence (truth) | 21.6% ± 0.2 | 16.8% ± 0.1 | 25.2% ± 0.2 | 36.4% ± 0.2 |
| P: peer prediction | 27.7% ± 0.4 | 11.1% ± 0.2 | 43.3% ± 0.5 | 18.0% ± 0.4 |
| S: truth serum | 21.7% ± 0.3 | 18.2% ± 0.2 | 19.5% ± 0.2 | 40.6% ± 0.3 |

### E11a. Economies that never use the truth, coordinated campaign (20 seeds)

| Economy | Honest adoption | Misleading exposure | Deceiver share of views | Deceiver trust | Adaptive-agent trust | Audience accuracy | Campaign-topic misleading |
|---|---|---|---|---|---|---|---|
| B: evidence (truth) | 58.0% ± 0.2 | 9.4% ± 0.1 | 6.2% ± 0.0 | 0.106 ± 0.000 | 0.866 ± 0.001 | 0.918 ± 0.001 | 42.1% ± 0.2 |
| P: peer prediction | 42.1% ± 0.7 | 34.3% ± 0.4 | 31.6% ± 0.3 | 0.829 ± 0.001 | 0.736 ± 0.003 | 0.875 ± 0.002 | 83.0% ± 0.2 |
| S: truth serum | 55.6% ± 0.2 | 32.6% ± 0.1 | 29.9% ± 0.1 | 0.946 ± 0.000 | 0.769 ± 0.000 | 0.879 ± 0.001 | 81.8% ± 0.1 |

### E11a. Final strategy mix of adaptive agents, coordinated campaign

| Economy | Honest | Sensational | Copy | Investigate |
|---|---|---|---|---|
| B: evidence (truth) | 21.6% ± 0.2 | 16.8% ± 0.1 | 25.2% ± 0.2 | 36.5% ± 0.2 |
| P: peer prediction | 16.0% ± 0.4 | 9.2% ± 0.2 | 48.7% ± 0.8 | 26.1% ± 0.6 |
| S: truth serum | 19.9% ± 0.2 | 17.3% ± 0.2 | 27.1% ± 0.3 | 35.6% ± 0.2 |

### E11b. Share of (independent) deceivers (10 seeds): honest adoption, then misleading exposure

| Deceivers | Adopt B | Adopt P | Adopt S | Mislead B | Mislead P | Mislead S |
|---|---|---|---|---|---|---|
| 0% | 57.9% ± 0.3 | 39.9% ± 1.0 | 58.4% ± 0.3 | 3.3% ± 0.1 | 2.6% ± 0.1 | 2.6% ± 0.1 |
| 10% | 58.0% ± 0.4 | 37.5% ± 1.2 | 60.8% ± 0.4 | 5.1% ± 0.1 | 7.6% ± 0.3 | 5.3% ± 0.1 |
| 30% | 58.0% ± 0.3 | 46.0% ± 0.8 | 62.1% ± 0.4 | 10.0% ± 0.1 | 20.8% ± 0.4 | 14.9% ± 0.2 |
| 50% | 58.4% ± 0.3 | 53.6% ± 0.9 | 60.0% ± 0.4 | 17.2% ± 0.1 | 37.9% ± 0.3 | 31.5% ± 0.3 |

### E11c. Sensitivity: pay multiplier on peer scores (peer_scale) and the signal accuracy the platform assumes (peer_q) (10 seeds)

| Setup | Condition | Setting | Honest adoption | Misleading exposure | Campaign-topic misleading |
|---|---|---|---|---|---|
| P: peer prediction | independent deceivers | peer_scale = 0.5 | 52.4% ± 0.4 | 19.1% ± 0.1 |  |
| P: peer prediction | independent deceivers | peer_scale = 1 | 46.0% ± 0.8 | 20.8% ± 0.4 |  |
| P: peer prediction | independent deceivers | peer_scale = 2 | 49.1% ± 1.3 | 21.9% ± 0.5 |  |
| P: peer prediction | independent deceivers | peer_q = 0.65 | 25.2% ± 1.1 | 29.1% ± 0.6 |  |
| P: peer prediction | independent deceivers | peer_q = 0.85 | 53.6% ± 0.6 | 19.2% ± 0.2 |  |
| P: peer prediction | coordinated campaign | peer_scale = 0.5 | 53.3% ± 0.2 | 32.7% ± 0.3 | 81.6% ± 0.2 |
| P: peer prediction | coordinated campaign | peer_scale = 1 | 42.3% ± 1.2 | 34.1% ± 0.7 | 83.0% ± 0.4 |
| P: peer prediction | coordinated campaign | peer_scale = 2 | 53.6% ± 1.8 | 33.0% ± 0.6 | 82.5% ± 0.4 |
| P: peer prediction | coordinated campaign | peer_q = 0.65 | 26.6% ± 2.0 | 38.6% ± 1.5 | 85.7% ± 0.8 |
| P: peer prediction | coordinated campaign | peer_q = 0.85 | 53.6% ± 0.5 | 32.2% ± 0.2 | 81.6% ± 0.3 |
| S: truth serum | independent deceivers | peer_scale = 0.5 | 59.9% ± 0.1 | 16.1% ± 0.1 |  |
| S: truth serum | independent deceivers | peer_scale = 1 | 62.1% ± 0.4 | 14.9% ± 0.2 |  |
| S: truth serum | independent deceivers | peer_scale = 2 | 53.5% ± 1.1 | 17.9% ± 0.4 |  |
| S: truth serum | independent deceivers | peer_q = 0.65 | 58.8% ± 0.5 | 15.8% ± 0.2 |  |
| S: truth serum | independent deceivers | peer_q = 0.85 | 67.2% ± 0.4 | 13.8% ± 0.2 |  |
| S: truth serum | coordinated campaign | peer_scale = 0.5 | 57.1% ± 0.2 | 33.0% ± 0.1 | 81.8% ± 0.1 |
| S: truth serum | coordinated campaign | peer_scale = 1 | 55.6% ± 0.3 | 32.6% ± 0.1 | 81.8% ± 0.2 |
| S: truth serum | coordinated campaign | peer_scale = 2 | 51.4% ± 1.8 | 34.4% ± 0.6 | 83.0% ± 0.3 |
| S: truth serum | coordinated campaign | peer_q = 0.65 | 53.6% ± 0.3 | 33.1% ± 0.2 | 82.1% ± 0.2 |
| S: truth serum | coordinated campaign | peer_q = 0.85 | 59.6% ± 0.4 | 31.6% ± 0.2 | 81.2% ± 0.2 |
| B + peer prediction fill | independent deceivers | peer_scale = 0.5 | 62.3% ± 0.3 | 9.7% ± 0.1 |  |
| B + peer prediction fill | independent deceivers | peer_scale = 1 | 62.2% ± 0.4 | 9.5% ± 0.1 |  |
| B + peer prediction fill | independent deceivers | peer_scale = 2 | 62.1% ± 0.4 | 9.4% ± 0.1 |  |
| B + peer prediction fill | independent deceivers | peer_q = 0.65 | 59.9% ± 0.5 | 9.7% ± 0.1 |  |
| B + peer prediction fill | independent deceivers | peer_q = 0.85 | 62.8% ± 0.4 | 9.5% ± 0.1 |  |
| B + peer prediction fill | coordinated campaign | peer_scale = 0.5 | 62.8% ± 0.3 | 10.1% ± 0.1 | 47.2% ± 0.3 |
| B + peer prediction fill | coordinated campaign | peer_scale = 1 | 62.5% ± 0.4 | 9.7% ± 0.1 | 46.8% ± 0.3 |
| B + peer prediction fill | coordinated campaign | peer_scale = 2 | 61.4% ± 0.8 | 9.7% ± 0.2 | 47.0% ± 0.4 |
| B + peer prediction fill | coordinated campaign | peer_q = 0.65 | 60.2% ± 0.7 | 9.8% ± 0.2 | 47.0% ± 0.4 |
| B + peer prediction fill | coordinated campaign | peer_q = 0.85 | 63.4% ± 0.4 | 9.8% ± 0.1 | 46.8% ± 0.3 |
| B + truth serum fill | independent deceivers | peer_scale = 0.5 | 64.6% ± 0.2 | 9.2% ± 0.1 |  |
| B + truth serum fill | independent deceivers | peer_scale = 1 | 64.5% ± 0.3 | 9.0% ± 0.1 |  |
| B + truth serum fill | independent deceivers | peer_scale = 2 | 64.6% ± 0.4 | 8.9% ± 0.1 |  |
| B + truth serum fill | independent deceivers | peer_q = 0.65 | 64.0% ± 0.4 | 9.1% ± 0.1 |  |
| B + truth serum fill | independent deceivers | peer_q = 0.85 | 65.7% ± 0.3 | 8.9% ± 0.1 |  |
| B + truth serum fill | coordinated campaign | peer_scale = 0.5 | 63.5% ± 0.2 | 10.2% ± 0.1 | 47.6% ± 0.3 |
| B + truth serum fill | coordinated campaign | peer_scale = 1 | 63.3% ± 0.3 | 10.0% ± 0.1 | 47.3% ± 0.3 |
| B + truth serum fill | coordinated campaign | peer_scale = 2 | 62.8% ± 0.4 | 9.8% ± 0.1 | 47.1% ± 0.3 |
| B + truth serum fill | coordinated campaign | peer_q = 0.65 | 63.0% ± 0.4 | 10.1% ± 0.1 | 47.4% ± 0.3 |
| B + truth serum fill | coordinated campaign | peer_q = 0.85 | 64.0% ± 0.2 | 10.0% ± 0.1 | 47.3% ± 0.3 |
