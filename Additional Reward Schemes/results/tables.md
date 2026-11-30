# Truth-free scoring experiments (E10, E11)

Mean ± 95% CI across seeds, final 100 rounds unless stated. "Campaign-topic misleading" is the share of views on the 10 campaign topics that went to misleading posts.

### E10a. Scoring the never-resolved 20% of claims, evidence economy, independent deceivers (20 seeds)

| Unresolved claims are... | Honest adoption | Misleading exposure | Deceiver share of views | Deceiver trust | Adaptive-agent trust |
|---|---|---|---|---|---|
| unscored (paper's model) | 65.2% ± 0.2 | 7.9% ± 0.1 | 8.1% ± 0.0 | 0.327 ± 0.002 | 0.876 ± 0.001 |
| peer prediction | 62.3% ± 0.3 | 9.5% ± 0.1 | 9.9% ± 0.1 | 0.352 ± 0.002 | 0.829 ± 0.001 |
| truth serum | 64.6% ± 0.2 | 9.0% ± 0.1 | 9.3% ± 0.0 | 0.396 ± 0.002 | 0.875 ± 0.001 |
| every claim checked (upper bound) | 65.2% ± 0.2 | 7.9% ± 0.1 | 8.1% ± 0.0 | 0.326 ± 0.002 | 0.879 ± 0.001 |

### E10a. Scoring the never-resolved 20% of claims, evidence economy, coordinated campaign (20 seeds)

| Unresolved claims are... | Honest adoption | Misleading exposure | Deceiver share of views | Deceiver trust | Adaptive-agent trust | Campaign-topic misleading |
|---|---|---|---|---|---|---|
| unscored (paper's model) | 65.2% ± 0.2 | 7.3% ± 0.1 | 5.4% ± 0.0 | 0.106 ± 0.000 | 0.876 ± 0.001 | 37.6% ± 0.2 |
| peer prediction | 62.6% ± 0.2 | 9.8% ± 0.1 | 7.7% ± 0.0 | 0.249 ± 0.001 | 0.846 ± 0.002 | 46.8% ± 0.2 |
| truth serum | 63.5% ± 0.2 | 10.0% ± 0.1 | 7.8% ± 0.0 | 0.274 ± 0.000 | 0.854 ± 0.001 | 47.3% ± 0.2 |
| every claim checked (upper bound) | 65.2% ± 0.2 | 7.3% ± 0.0 | 5.3% ± 0.0 | 0.105 ± 0.000 | 0.879 ± 0.001 | 37.4% ± 0.2 |

### E10a. Paired change compared with leaving unresolved claims unscored (same seeds)

| Condition | Unresolved claims are... | Measure | Change | Seeds where it helped |
|---|---|---|---|---|
| independent deceivers | peer prediction | Honest adoption | -2.9% ± 0.3 | 0/20 |
| independent deceivers | peer prediction | Misleading exposure | 1.6% ± 0.1 | 0/20 |
| independent deceivers | truth serum | Honest adoption | -0.6% ± 0.2 | 2/20 |
| independent deceivers | truth serum | Misleading exposure | 1.1% ± 0.0 | 0/20 |
| independent deceivers | every claim checked (upper bound) | Honest adoption | -0.0% ± 0.2 | 8/20 |
| independent deceivers | every claim checked (upper bound) | Misleading exposure | -0.0% ± 0.0 | 11/20 |
| coordinated campaign | peer prediction | Honest adoption | -2.6% ± 0.2 | 0/20 |
| coordinated campaign | peer prediction | Misleading exposure | 2.5% ± 0.0 | 0/20 |
| coordinated campaign | truth serum | Honest adoption | -1.7% ± 0.2 | 0/20 |
| coordinated campaign | truth serum | Misleading exposure | 2.7% ± 0.0 | 0/20 |
| coordinated campaign | every claim checked (upper bound) | Honest adoption | 0.0% ± 0.2 | 11/20 |
| coordinated campaign | every claim checked (upper bound) | Misleading exposure | -0.0% ± 0.0 | 12/20 |

### E10b. Coordinated campaign on 10 topics that can never be checked (10 seeds)

| Deceivers | Lies as share of posts on campaign topics (expected) | Campaign-topic misleading: unscored | ...peer prediction | ...truth serum | Deceiver trust: unscored | ...peer prediction | ...truth serum | Peer prediction vs unscored | Truth serum vs unscored |
|---|---|---|---|---|---|---|---|---|---|
| 1% | 9% | 4.8% ± 0.1 | 4.3% ± 0.1 | 4.7% ± 0.1 | 0.500 ± 0.000 | 0.282 ± 0.004 | 0.397 ± 0.006 | -0.6 pts (10/10 helped) | -0.2 pts (8/10 helped) |
| 2% | 17% | 7.5% ± 0.2 | 6.9% ± 0.2 | 8.1% ± 0.2 | 0.500 ± 0.000 | 0.344 ± 0.004 | 0.510 ± 0.004 | -0.6 pts (10/10 helped) | +0.5 pts (0/10 helped) |
| 3% | 24% | 10.2% ± 0.2 | 10.1% ± 0.2 | 12.3% ± 0.2 | 0.500 ± 0.000 | 0.396 ± 0.003 | 0.603 ± 0.003 | -0.1 pts (5/10 helped) | +2.2 pts (0/10 helped) |
| 4% | 29% | 12.7% ± 0.2 | 13.5% ± 0.2 | 17.1% ± 0.3 | 0.500 ± 0.000 | 0.443 ± 0.003 | 0.675 ± 0.003 | +0.9 pts (0/10 helped) | +4.5 pts (0/10 helped) |
| 5% | 34% | 15.1% ± 0.2 | 17.0% ± 0.3 | 22.0% ± 0.3 | 0.500 ± 0.000 | 0.481 ± 0.003 | 0.731 ± 0.002 | +1.9 pts (0/10 helped) | +7.0 pts (0/10 helped) |
| 7.5% | 45% | 20.8% ± 0.3 | 26.3% ± 0.3 | 34.1% ± 0.3 | 0.500 ± 0.000 | 0.560 ± 0.001 | 0.826 ± 0.001 | +5.5 pts (0/10 helped) | +13.3 pts (0/10 helped) |
| 10% | 53% | 26.1% ± 0.3 | 35.2% ± 0.4 | 44.3% ± 0.3 | 0.500 ± 0.000 | 0.617 ± 0.003 | 0.880 ± 0.001 | +9.2 pts (0/10 helped) | +18.2 pts (0/10 helped) |
| 20% | 71% | 43.4% ± 0.3 | 61.5% ± 0.4 | 68.7% ± 0.3 | 0.500 ± 0.000 | 0.756 ± 0.001 | 0.948 ± 0.000 | +18.1 pts (0/10 helped) | +25.4 pts (0/10 helped) |
| 30% | 81% | 56.5% ± 0.3 | 75.9% ± 0.3 | 79.7% ± 0.2 | 0.500 ± 0.000 | 0.826 ± 0.001 | 0.948 ± 0.001 | +19.5 pts (0/10 helped) | +23.3 pts (0/10 helped) |

### E11a. Economies that never use the truth, independent deceivers (20 seeds)

| Economy | Honest adoption | Misleading exposure | Deceiver share of views | Deceiver trust | Adaptive-agent trust | Audience accuracy |
|---|---|---|---|---|---|---|
| B: evidence (truth) | 65.2% ± 0.2 | 7.9% ± 0.1 | 8.1% ± 0.0 | 0.327 ± 0.002 | 0.876 ± 0.001 | 0.929 ± 0.001 |
| P: peer prediction | 45.8% ± 0.6 | 20.9% ± 0.2 | 22.8% ± 0.1 | 0.468 ± 0.001 | 0.650 ± 0.002 | 0.835 ± 0.002 |
| S: truth serum | 62.3% ± 0.3 | 14.9% ± 0.1 | 16.2% ± 0.1 | 0.685 ± 0.001 | 0.872 ± 0.001 | 0.890 ± 0.001 |

### E11a. Final strategy mix of adaptive agents, independent deceivers

| Economy | Honest | Sensational | Copy | Investigate |
|---|---|---|---|---|
| B: evidence (truth) | 17.4% ± 0.2 | 11.8% ± 0.2 | 23.0% ± 0.2 | 47.8% ± 0.3 |
| P: peer prediction | 27.8% ± 0.5 | 11.4% ± 0.2 | 42.8% ± 0.7 | 18.0% ± 0.3 |
| S: truth serum | 21.7% ± 0.3 | 18.2% ± 0.3 | 19.6% ± 0.2 | 40.5% ± 0.4 |

### E11a. Economies that never use the truth, coordinated campaign (20 seeds)

| Economy | Honest adoption | Misleading exposure | Deceiver share of views | Deceiver trust | Adaptive-agent trust | Audience accuracy | Campaign-topic misleading |
|---|---|---|---|---|---|---|---|
| B: evidence (truth) | 65.2% ± 0.2 | 7.3% ± 0.1 | 5.4% ± 0.0 | 0.106 ± 0.000 | 0.876 ± 0.001 | 0.931 ± 0.001 | 37.6% ± 0.2 |
| P: peer prediction | 43.5% ± 0.7 | 33.6% ± 0.3 | 31.1% ± 0.3 | 0.829 ± 0.001 | 0.736 ± 0.003 | 0.876 ± 0.002 | 82.6% ± 0.3 |
| S: truth serum | 55.8% ± 0.2 | 32.5% ± 0.1 | 29.8% ± 0.1 | 0.947 ± 0.000 | 0.769 ± 0.000 | 0.879 ± 0.001 | 81.7% ± 0.1 |

### E11a. Final strategy mix of adaptive agents, coordinated campaign

| Economy | Honest | Sensational | Copy | Investigate |
|---|---|---|---|---|
| B: evidence (truth) | 17.4% ± 0.2 | 11.8% ± 0.2 | 23.0% ± 0.2 | 47.8% ± 0.4 |
| P: peer prediction | 16.4% ± 0.5 | 9.4% ± 0.2 | 47.1% ± 0.9 | 27.1% ± 0.6 |
| S: truth serum | 19.9% ± 0.2 | 17.4% ± 0.2 | 26.8% ± 0.3 | 35.9% ± 0.2 |

### E11b. Share of (independent) deceivers (10 seeds): honest adoption, then misleading exposure

| Deceivers | Adopt B | Adopt P | Adopt S | Mislead B | Mislead P | Mislead S |
|---|---|---|---|---|---|---|
| 0% | 64.7% ± 0.4 | 40.4% ± 0.7 | 58.3% ± 0.3 | 2.1% ± 0.0 | 2.6% ± 0.1 | 2.6% ± 0.1 |
| 10% | 64.8% ± 0.4 | 37.4% ± 1.2 | 60.8% ± 0.4 | 3.7% ± 0.0 | 7.5% ± 0.3 | 5.3% ± 0.1 |
| 30% | 65.1% ± 0.4 | 45.9% ± 0.8 | 62.2% ± 0.4 | 7.9% ± 0.1 | 20.9% ± 0.2 | 14.9% ± 0.2 |
| 50% | 65.4% ± 0.4 | 53.7% ± 1.0 | 59.9% ± 0.5 | 14.5% ± 0.1 | 38.0% ± 0.4 | 31.5% ± 0.3 |

### E11c. Sensitivity: pay multiplier on peer scores (peer_scale) and the signal accuracy the platform assumes (peer_q) (10 seeds)

| Setup | Condition | Setting | Honest adoption | Misleading exposure | Campaign-topic misleading |
|---|---|---|---|---|---|
| P: peer prediction | independent deceivers | peer_scale = 0.5 | 52.3% ± 0.2 | 19.1% ± 0.2 |  |
| P: peer prediction | independent deceivers | peer_scale = 1 | 45.9% ± 0.8 | 20.9% ± 0.2 |  |
| P: peer prediction | independent deceivers | peer_scale = 2 | 49.0% ± 1.2 | 21.9% ± 0.5 |  |
| P: peer prediction | independent deceivers | peer_q = 0.65 | 25.0% ± 1.3 | 29.0% ± 0.5 |  |
| P: peer prediction | independent deceivers | peer_q = 0.85 | 53.7% ± 0.5 | 19.1% ± 0.3 |  |
| P: peer prediction | coordinated campaign | peer_scale = 0.5 | 53.5% ± 0.3 | 32.6% ± 0.2 | 81.6% ± 0.2 |
| P: peer prediction | coordinated campaign | peer_scale = 1 | 43.7% ± 1.3 | 33.5% ± 0.6 | 82.5% ± 0.5 |
| P: peer prediction | coordinated campaign | peer_scale = 2 | 54.2% ± 2.0 | 32.8% ± 0.6 | 82.4% ± 0.3 |
| P: peer prediction | coordinated campaign | peer_q = 0.65 | 29.5% ± 1.6 | 36.6% ± 1.2 | 84.5% ± 0.7 |
| P: peer prediction | coordinated campaign | peer_q = 0.85 | 54.7% ± 0.5 | 31.9% ± 0.4 | 81.3% ± 0.3 |
| S: truth serum | independent deceivers | peer_scale = 0.5 | 60.0% ± 0.1 | 16.1% ± 0.2 |  |
| S: truth serum | independent deceivers | peer_scale = 1 | 62.2% ± 0.4 | 14.9% ± 0.2 |  |
| S: truth serum | independent deceivers | peer_scale = 2 | 53.5% ± 1.1 | 17.9% ± 0.4 |  |
| S: truth serum | independent deceivers | peer_q = 0.65 | 58.9% ± 0.5 | 15.7% ± 0.2 |  |
| S: truth serum | independent deceivers | peer_q = 0.85 | 67.3% ± 0.3 | 13.8% ± 0.2 |  |
| S: truth serum | coordinated campaign | peer_scale = 0.5 | 57.1% ± 0.1 | 32.9% ± 0.1 | 81.8% ± 0.2 |
| S: truth serum | coordinated campaign | peer_scale = 1 | 55.9% ± 0.3 | 32.4% ± 0.2 | 81.7% ± 0.2 |
| S: truth serum | coordinated campaign | peer_scale = 2 | 51.6% ± 1.8 | 34.3% ± 0.6 | 83.0% ± 0.3 |
| S: truth serum | coordinated campaign | peer_q = 0.65 | 53.9% ± 0.4 | 33.0% ± 0.2 | 82.0% ± 0.2 |
| S: truth serum | coordinated campaign | peer_q = 0.85 | 59.8% ± 0.3 | 31.5% ± 0.1 | 81.2% ± 0.1 |
| B + peer prediction fill | independent deceivers | peer_scale = 0.5 | 62.4% ± 0.3 | 9.6% ± 0.1 |  |
| B + peer prediction fill | independent deceivers | peer_scale = 1 | 62.4% ± 0.4 | 9.5% ± 0.1 |  |
| B + peer prediction fill | independent deceivers | peer_scale = 2 | 62.1% ± 0.4 | 9.4% ± 0.2 |  |
| B + peer prediction fill | independent deceivers | peer_q = 0.65 | 60.3% ± 0.3 | 9.7% ± 0.1 |  |
| B + peer prediction fill | independent deceivers | peer_q = 0.85 | 62.9% ± 0.3 | 9.5% ± 0.1 |  |
| B + peer prediction fill | coordinated campaign | peer_scale = 0.5 | 62.7% ± 0.3 | 10.1% ± 0.1 | 47.2% ± 0.3 |
| B + peer prediction fill | coordinated campaign | peer_scale = 1 | 62.5% ± 0.4 | 9.8% ± 0.1 | 46.8% ± 0.2 |
| B + peer prediction fill | coordinated campaign | peer_scale = 2 | 61.1% ± 0.9 | 9.7% ± 0.2 | 47.1% ± 0.4 |
| B + peer prediction fill | coordinated campaign | peer_q = 0.65 | 60.2% ± 0.7 | 9.8% ± 0.2 | 47.1% ± 0.5 |
| B + peer prediction fill | coordinated campaign | peer_q = 0.85 | 63.4% ± 0.3 | 9.8% ± 0.1 | 46.8% ± 0.3 |
| B + truth serum fill | independent deceivers | peer_scale = 0.5 | 64.6% ± 0.2 | 9.2% ± 0.1 |  |
| B + truth serum fill | independent deceivers | peer_scale = 1 | 64.5% ± 0.3 | 9.1% ± 0.1 |  |
| B + truth serum fill | independent deceivers | peer_scale = 2 | 64.6% ± 0.3 | 8.8% ± 0.1 |  |
| B + truth serum fill | independent deceivers | peer_q = 0.65 | 64.0% ± 0.4 | 9.1% ± 0.1 |  |
| B + truth serum fill | independent deceivers | peer_q = 0.85 | 65.7% ± 0.3 | 8.9% ± 0.1 |  |
| B + truth serum fill | coordinated campaign | peer_scale = 0.5 | 63.5% ± 0.2 | 10.2% ± 0.1 | 47.6% ± 0.3 |
| B + truth serum fill | coordinated campaign | peer_scale = 1 | 63.4% ± 0.3 | 10.0% ± 0.1 | 47.3% ± 0.3 |
| B + truth serum fill | coordinated campaign | peer_scale = 2 | 62.9% ± 0.5 | 9.8% ± 0.1 | 47.1% ± 0.3 |
| B + truth serum fill | coordinated campaign | peer_q = 0.65 | 63.0% ± 0.3 | 10.1% ± 0.1 | 47.4% ± 0.3 |
| B + truth serum fill | coordinated campaign | peer_q = 0.85 | 64.1% ± 0.3 | 9.9% ± 0.1 | 47.2% ± 0.3 |
