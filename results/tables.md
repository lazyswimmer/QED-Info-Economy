# Results tables

### E1. Baseline (30 paired seeds, mean ± 95% CI, final 100 rounds)

| Measure | A: Attention | B: Evidence | C: Hybrid |
|---|---|---|---|
| Honest-strategy adoption (adaptive agents) | 3.2% ± 0.0 | 65.2% ± 0.2 | 36.7% ± 0.1 |
| Honest-report rate (all posts) | 2.2% ± 0.0 | 45.7% ± 0.1 | 25.7% ± 0.1 |
| Claim accuracy (mean Brier) | 0.616 ± 0.001 | 0.720 ± 0.001 | 0.683 ± 0.001 |
| Misleading exposure | 43.2% ± 0.1 | 7.9% ± 0.0 | 23.9% ± 0.1 |
| Audience accuracy | 0.774 ± 0.001 | 0.929 ± 0.001 | 0.875 ± 0.001 |
| Deceiver share of views | 27.7% ± 0.0 | 8.1% ± 0.0 | 20.1% ± 0.0 |
| Views going to top 10% of accounts | 18.8% ± 0.0 | 27.0% ± 0.1 | 18.7% ± 0.0 |
| Calibration error | 0.372 ± 0.001 | 0.234 ± 0.002 | 0.282 ± 0.002 |
| Correlation of views with accuracy | -0.043 ± 0.002 | 0.457 ± 0.002 | 0.378 ± 0.003 |
| Reward per round, adaptive agent | 0.848 ± 0.000 | 0.777 ± 0.001 | 0.712 ± 0.000 |
| Reward per round, deceiver | 0.778 ± 0.001 | 0.278 ± 0.002 | 0.486 ± 0.001 |

### E1. Final strategy mix of adaptive agents

| Economy | Honest | Sensational | Copy | Investigate |
|---|---|---|---|---|
| A: Attention | 1.8% ± 0.0 | 81.2% ± 0.1 | 15.6% ± 0.1 | 1.4% ± 0.0 |
| B: Evidence | 17.5% ± 0.2 | 11.8% ± 0.1 | 23.0% ± 0.2 | 47.8% ± 0.3 |
| C: Hybrid | 14.8% ± 0.1 | 46.8% ± 0.1 | 16.5% ± 0.1 | 21.9% ± 0.1 |

### E1. Paired differences between economies (same seed)

| Measure | Difference | Mean ± 95% CI | Seeds where first is higher |
|---|---|---|---|
| Honest-strategy adoption (adaptive agents) | B − A | 62.0% ± 0.2 | 30/30 |
| Honest-strategy adoption (adaptive agents) | C − A | 33.5% ± 0.1 | 30/30 |
| Honest-strategy adoption (adaptive agents) | B − C | 28.6% ± 0.2 | 30/30 |
| Honest-report rate (all posts) | B − A | 43.4% ± 0.1 | 30/30 |
| Honest-report rate (all posts) | C − A | 23.4% ± 0.1 | 30/30 |
| Honest-report rate (all posts) | B − C | 20.0% ± 0.1 | 30/30 |
| Claim accuracy (mean Brier) | B − A | 0.103 ± 0.001 | 30/30 |
| Claim accuracy (mean Brier) | C − A | 0.067 ± 0.000 | 30/30 |
| Claim accuracy (mean Brier) | B − C | 0.037 ± 0.000 | 30/30 |
| Misleading exposure | B − A | -35.3% ± 0.1 | 0/30 |
| Misleading exposure | C − A | -19.3% ± 0.1 | 0/30 |
| Misleading exposure | B − C | -16.0% ± 0.1 | 0/30 |
| Audience accuracy | B − A | 0.156 ± 0.001 | 30/30 |
| Audience accuracy | C − A | 0.101 ± 0.001 | 30/30 |
| Audience accuracy | B − C | 0.055 ± 0.000 | 30/30 |
| Deceiver share of views | B − A | -19.6% ± 0.1 | 0/30 |
| Deceiver share of views | C − A | -7.6% ± 0.1 | 0/30 |
| Deceiver share of views | B − C | -12.0% ± 0.0 | 0/30 |

### E1. Crowd judgment: share of posts whose correctness the crowd rating predicts

| Economy | Reliability-weighted | Unweighted majority |
|---|---|---|
| A: Attention | 83.9% ± 0.2 | 68.9% ± 0.3 |
| B: Evidence | 81.9% ± 0.2 | 68.1% ± 0.3 |
| C: Hybrid | 83.1% ± 0.2 | 68.7% ± 0.3 |

### E2. Feedback delay (20 seeds)

| Economy | Delay d | Honest adoption, whole run | Honest adoption, final 100 | Misleading exposure, whole run | Misleading exposure, final 100 |
|---|---|---|---|---|---|
| B: Evidence | 0 | 64.5% ± 0.3 | 66.2% ± 0.3 | 8.6% ± 0.1 | 7.6% ± 0.1 |
| B: Evidence | 5 | 63.4% ± 0.3 | 65.2% ± 0.2 | 9.1% ± 0.1 | 7.9% ± 0.1 |
| B: Evidence | 25 | 60.3% ± 0.2 | 63.7% ± 0.1 | 10.7% ± 0.1 | 8.5% ± 0.0 |
| B: Evidence | 100 | 55.1% ± 0.1 | 62.4% ± 0.1 | 14.4% ± 0.1 | 9.1% ± 0.0 |
| C: Hybrid | 0 | 34.9% ± 0.2 | 36.4% ± 0.2 | 24.6% ± 0.1 | 24.0% ± 0.1 |
| C: Hybrid | 5 | 33.8% ± 0.2 | 36.7% ± 0.1 | 24.9% ± 0.1 | 24.0% ± 0.1 |
| C: Hybrid | 25 | 32.5% ± 0.1 | 37.1% ± 0.1 | 25.7% ± 0.1 | 24.0% ± 0.1 |
| C: Hybrid | 100 | 31.2% ± 0.1 | 36.6% ± 0.1 | 27.5% ± 0.1 | 24.2% ± 0.1 |

### E3. Share of hybrid pay that comes from attention, λ (20 seeds)

| λ | Honest adoption | Sensational share | Misleading exposure | Audience accuracy | Deceiver reward / round |
|---|---|---|---|---|---|
| 0.0 | 64.7% ± 0.2 | 11.7% ± 0.2 | 16.9% ± 0.1 | 0.896 ± 0.001 | 0.277 ± 0.002 |
| 0.1 | 60.9% ± 0.2 | 17.3% ± 0.2 | 18.0% ± 0.1 | 0.892 ± 0.001 | 0.319 ± 0.002 |
| 0.25 | 53.0% ± 0.1 | 27.8% ± 0.1 | 20.1% ± 0.1 | 0.885 ± 0.001 | 0.381 ± 0.002 |
| 0.5 | 36.7% ± 0.1 | 46.8% ± 0.1 | 24.0% ± 0.1 | 0.874 ± 0.001 | 0.486 ± 0.001 |
| 0.75 | 21.0% ± 0.1 | 63.7% ± 0.1 | 27.3% ± 0.1 | 0.867 ± 0.001 | 0.592 ± 0.001 |
| 1.0 | 10.8% ± 0.1 | 75.9% ± 0.1 | 29.4% ± 0.2 | 0.864 ± 0.001 | 0.696 ± 0.001 |

### E4. Deception prevalence and coordination (10 seeds): audience accuracy, then misleading exposure

| Deceivers | Share | Aud. acc. A | Aud. acc. B | Aud. acc. C | Mislead A | Mislead B | Mislead C |
|---|---|---|---|---|---|---|---|
| independent | 0% | 0.827 ± 0.001 | 0.957 ± 0.001 | 0.935 ± 0.001 | 36.3% ± 0.1 | 2.1% ± 0.0 | 11.5% ± 0.1 |
| independent | 10% | 0.811 ± 0.001 | 0.950 ± 0.001 | 0.918 ± 0.001 | 38.5% ± 0.1 | 3.7% ± 0.0 | 15.3% ± 0.1 |
| independent | 30% | 0.773 ± 0.001 | 0.929 ± 0.002 | 0.874 ± 0.002 | 43.2% ± 0.2 | 7.9% ± 0.1 | 24.0% ± 0.2 |
| independent | 50% | 0.728 ± 0.001 | 0.889 ± 0.002 | 0.809 ± 0.002 | 48.4% ± 0.1 | 14.5% ± 0.1 | 34.5% ± 0.2 |
| independent | 70% | 0.671 ± 0.002 | 0.807 ± 0.003 | 0.706 ± 0.003 | 54.4% ± 0.1 | 25.8% ± 0.2 | 48.1% ± 0.2 |
| coordinated | 0% | 0.827 ± 0.001 | 0.957 ± 0.001 | 0.935 ± 0.001 | 36.3% ± 0.1 | 2.1% ± 0.0 | 11.5% ± 0.1 |
| coordinated | 10% | 0.810 ± 0.001 | 0.950 ± 0.001 | 0.917 ± 0.001 | 39.8% ± 0.1 | 3.5% ± 0.1 | 15.7% ± 0.2 |
| coordinated | 30% | 0.787 ± 0.001 | 0.931 ± 0.002 | 0.885 ± 0.002 | 47.1% ± 0.1 | 7.3% ± 0.1 | 25.7% ± 0.2 |
| coordinated | 50% | 0.766 ± 0.001 | 0.905 ± 0.001 | 0.851 ± 0.002 | 55.7% ± 0.1 | 13.7% ± 0.1 | 40.0% ± 0.2 |
| coordinated | 70% | 0.736 ± 0.002 | 0.869 ± 0.002 | 0.807 ± 0.002 | 67.2% ± 0.1 | 25.8% ± 0.2 | 61.4% ± 0.2 |

### E4. Misleading exposure on the 10 campaign topics only (coordinated)

| Deceivers | A | B | C |
|---|---|---|---|
| 10% | 56.2% | 14.7% | 38.0% |
| 30% | 72.2% | 37.6% | 65.2% |
| 50% | 81.9% | 58.2% | 81.8% |
| 70% | 89.7% | 76.8% | 92.7% |

### E5. Hybrid ablations (20 seeds)

| Variant | Mislead (indep.) | Honest adopt (indep.) | Mislead (coord.) | Honest adopt (coord.) |
|---|---|---|---|---|
| full hybrid | 24.0% ± 0.1 | 36.7% ± 0.1 | 25.7% ± 0.1 | 36.9% ± 0.1 |
| no attention in ranking | 13.9% ± 0.1 | 47.3% ± 0.1 | 15.0% ± 0.1 | 47.4% ± 0.1 |
| no evidence in ranking | 23.1% ± 0.2 | 23.5% ± 0.1 | 24.6% ± 0.2 | 24.2% ± 0.1 |
| no crowd ratings | 27.9% ± 0.1 | 38.4% ± 0.1 | 28.4% ± 0.1 | 38.5% ± 0.1 |
| no account trust | 27.8% ± 0.2 | 39.2% ± 0.1 | 33.1% ± 0.1 | 39.6% ± 0.1 |
| unweighted crowd | 26.8% ± 0.1 | 37.2% ± 0.1 | 29.9% ± 0.1 | 37.9% ± 0.1 |

### E6. Coordinated deceivers who lie only part of the time (10 seeds)

| Lie probability | Campaign-topic mislead A | B | C | Deceiver views A | B | C | Deceiver trust B | Deceiver trust C |
|---|---|---|---|---|---|---|---|---|
| 1.0 | 72.2% ± 0.2 | 37.6% ± 0.3 | 65.2% ± 0.3 | 21.0% ± 0.1 | 5.4% ± 0.1 | 15.2% ± 0.1 | 0.106 ± 0.000 | 0.106 ± 0.000 |
| 0.5 | 57.0% ± 0.2 | 27.7% ± 0.3 | 40.3% ± 0.2 | 16.5% ± 0.1 | 10.2% ± 0.1 | 20.3% ± 0.1 | 0.460 ± 0.001 | 0.460 ± 0.001 |
| 0.25 | 44.8% ± 0.2 | 16.2% ± 0.2 | 23.9% ± 0.2 | 12.9% ± 0.1 | 13.9% ± 0.1 | 22.7% ± 0.1 | 0.636 ± 0.001 | 0.636 ± 0.001 |

### E7a. Learning settings (5 seeds): honest adoption, then misleading exposure

| T | η | Adopt A | Adopt B | Adopt C | Mislead A | Mislead B | Mislead C |
|---|---|---|---|---|---|---|---|
| 0.1 | 0.05 | 0.1% | 62.0% | 22.5% | 42.6% | 8.5% | 26.7% |
| 0.1 | 0.1 | 0.2% | 62.9% | 23.4% | 43.0% | 8.1% | 26.4% |
| 0.1 | 0.3 | 0.4% | 65.0% | 28.9% | 43.3% | 7.1% | 25.2% |
| 0.2 | 0.05 | 3.0% | 68.1% | 31.4% | 42.9% | 7.3% | 24.8% |
| 0.2 | 0.1 | 3.2% | 65.1% | 36.7% | 43.1% | 7.9% | 23.8% |
| 0.2 | 0.3 | 4.0% | 63.6% | 38.9% | 43.3% | 8.2% | 23.4% |
| 0.5 | 0.05 | 21.9% | 55.4% | 45.9% | 44.5% | 11.0% | 22.0% |
| 0.5 | 0.1 | 22.3% | 55.0% | 46.2% | 44.5% | 11.1% | 22.0% |
| 0.5 | 0.3 | 22.4% | 55.1% | 46.2% | 44.5% | 11.1% | 22.0% |

### E7b. Network rewiring (0 = ring lattice, 1 = random network; 10 seeds)

| Rewiring | Adopt A | Adopt B | Adopt C | Mislead A | Mislead B | Mislead C |
|---|---|---|---|---|---|---|
| 0.0 | 3.2% | 65.1% | 36.6% | 43.2% | 7.9% | 23.9% |
| 0.1 | 3.2% | 65.1% | 36.7% | 43.2% | 7.9% | 24.0% |
| 1.0 | 3.2% | 65.2% | 36.7% | 43.2% | 7.9% | 24.0% |

### E7c. Investigation cost (10 seeds): investigation share, then honest adoption

| Cost | Invest A | Invest B | Invest C | Adopt A | Adopt B | Adopt C |
|---|---|---|---|---|---|---|
| 0.0 | 2.5% | 72.0% | 42.0% | 4.3% | 81.2% | 53.1% |
| 0.15 | 1.4% | 47.8% | 21.9% | 3.2% | 65.1% | 36.7% |
| 0.3 | 0.9% | 25.7% | 8.8% | 2.7% | 51.0% | 25.3% |
| 0.5 | 0.6% | 8.3% | 2.2% | 2.4% | 42.1% | 19.2% |

### E8. Trust counted as right/wrong (proposal) vs Brier-weighted (final model), 20 seeds

| Economy | Trust formula | Sensational share | Honest adoption | Misleading exposure | Mean trust, adaptive |
|---|---|---|---|---|---|
| B: Evidence | Brier-weighted | 11.8% ± 0.2 | 65.2% ± 0.2 | 7.9% ± 0.1 | 0.876 ± 0.001 |
| B: Evidence | right/wrong | 11.7% ± 0.2 | 64.7% ± 0.2 | 7.4% ± 0.1 | 0.846 ± 0.002 |
| C: Hybrid | Brier-weighted | 46.8% ± 0.1 | 36.7% ± 0.1 | 24.0% ± 0.1 | 0.823 ± 0.001 |
| C: Hybrid | right/wrong | 46.8% ± 0.1 | 36.5% ± 0.1 | 23.5% ± 0.1 | 0.795 ± 0.002 |

### E9. Redesigned hybrids vs the evidence economy (20 seeds)

| Condition | Economy | Honest adoption (final) | Misleading exposure (whole run) | Campaign-topic misleading (final) | Views to top 10% |
|---|---|---|---|---|---|
| baseline | B: evidence | 65.2% ± 0.2 | 9.1% ± 0.1 |  | 27.0% ± 0.1 |
| baseline | C2: no attention in ranking, 10% attention pay | 61.9% ± 0.2 | 10.6% ± 0.1 |  | 24.5% ± 0.0 |
| baseline | C3: no attention in ranking or pay | 63.9% ± 0.3 | 10.0% ± 0.1 |  | 24.5% ± 0.0 |
| baseline | C: original hybrid | 36.7% ± 0.1 | 24.9% ± 0.1 |  | 18.7% ± 0.0 |
| long delay (d = 100) | B: evidence | 62.4% ± 0.1 | 14.4% ± 0.1 |  | 27.3% ± 0.0 |
| long delay (d = 100) | C2: no attention in ranking, 10% attention pay | 59.5% ± 0.1 | 14.9% ± 0.1 |  | 24.4% ± 0.0 |
| long delay (d = 100) | C3: no attention in ranking or pay | 61.4% ± 0.1 | 14.4% ± 0.1 |  | 24.4% ± 0.0 |
| long delay (d = 100) | C: original hybrid | 36.6% ± 0.1 | 27.5% ± 0.1 |  | 18.7% ± 0.0 |
| coordinated campaign | B: evidence | 65.2% ± 0.2 | 8.7% ± 0.1 | 37.6% ± 0.2 | 27.8% ± 0.1 |
| coordinated campaign | C2: no attention in ranking, 10% attention pay | 62.2% ± 0.2 | 11.8% ± 0.1 | 49.7% ± 0.2 | 25.3% ± 0.0 |
| coordinated campaign | C3: no attention in ranking or pay | 64.2% ± 0.2 | 11.2% ± 0.1 | 48.8% ± 0.2 | 25.2% ± 0.0 |
| coordinated campaign | C: original hybrid | 36.9% ± 0.1 | 27.1% ± 0.1 | 65.3% ± 0.2 | 19.8% ± 0.0 |
| coordinated + long delay | B: evidence | 62.4% ± 0.1 | 15.6% ± 0.1 | 40.6% ± 0.1 | 28.2% ± 0.0 |
| coordinated + long delay | C2: no attention in ranking, 10% attention pay | 59.9% ± 0.1 | 18.1% ± 0.1 | 51.6% ± 0.2 | 25.2% ± 0.0 |
| coordinated + long delay | C3: no attention in ranking or pay | 61.7% ± 0.1 | 17.6% ± 0.1 | 50.9% ± 0.2 | 25.2% ± 0.0 |
| coordinated + long delay | C: original hybrid | 37.1% ± 0.1 | 31.1% ± 0.1 | 65.8% ± 0.1 | 19.8% ± 0.0 |
