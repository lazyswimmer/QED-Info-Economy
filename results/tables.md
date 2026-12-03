# Results tables

### E1. Baseline (30 paired seeds, mean ± 95% CI, final 100 rounds)

| Measure | A: Attention | B: Evidence | C: Hybrid |
|---|---|---|---|
| Honest-strategy adoption (adaptive agents) | 3.2% ± 0.0 | 58.0% ± 0.1 | 35.3% ± 0.1 |
| Honest-report rate (all posts) | 2.2% ± 0.0 | 40.6% ± 0.1 | 24.7% ± 0.1 |
| Claim accuracy (mean Brier) | 0.616 ± 0.001 | 0.710 ± 0.001 | 0.681 ± 0.001 |
| Misleading exposure | 43.2% ± 0.1 | 10.0% ± 0.0 | 24.3% ± 0.1 |
| Audience accuracy | 0.774 ± 0.001 | 0.915 ± 0.001 | 0.872 ± 0.001 |
| Deceiver share of views | 27.7% ± 0.0 | 9.4% ± 0.0 | 20.4% ± 0.0 |
| Views going to top 10% of accounts | 18.8% ± 0.0 | 29.0% ± 0.0 | 18.8% ± 0.0 |
| Calibration error | 0.372 ± 0.001 | 0.241 ± 0.002 | 0.283 ± 0.001 |
| Correlation of views with accuracy | -0.043 ± 0.002 | 0.419 ± 0.002 | 0.369 ± 0.003 |
| Reward per round, adaptive agent | 0.848 ± 0.000 | 0.760 ± 0.001 | 0.714 ± 0.000 |
| Reward per round, deceiver | 0.778 ± 0.001 | 0.278 ± 0.002 | 0.488 ± 0.001 |

### E1. Final strategy mix of adaptive agents

| Economy | Honest | Sensational | Copy | Investigate |
|---|---|---|---|---|
| A: Attention | 1.8% ± 0.0 | 81.2% ± 0.1 | 15.6% ± 0.1 | 1.4% ± 0.0 |
| B: Evidence | 21.7% ± 0.1 | 16.7% ± 0.1 | 25.3% ± 0.1 | 36.3% ± 0.2 |
| C: Hybrid | 16.0% ± 0.1 | 47.0% ± 0.1 | 17.7% ± 0.1 | 19.3% ± 0.1 |

### E1. Paired differences between economies (same seed)

| Measure | Difference | Mean ± 95% CI | Seeds where first is higher |
|---|---|---|---|
| Honest-strategy adoption (adaptive agents) | B − A | 54.8% ± 0.1 | 30/30 |
| Honest-strategy adoption (adaptive agents) | C − A | 32.1% ± 0.1 | 30/30 |
| Honest-strategy adoption (adaptive agents) | B − C | 22.7% ± 0.1 | 30/30 |
| Honest-report rate (all posts) | B − A | 38.4% ± 0.1 | 30/30 |
| Honest-report rate (all posts) | C − A | 22.4% ± 0.1 | 30/30 |
| Honest-report rate (all posts) | B − C | 15.9% ± 0.1 | 30/30 |
| Claim accuracy (mean Brier) | B − A | 0.094 ± 0.001 | 30/30 |
| Claim accuracy (mean Brier) | C − A | 0.065 ± 0.000 | 30/30 |
| Claim accuracy (mean Brier) | B − C | 0.029 ± 0.000 | 30/30 |
| Misleading exposure | B − A | -33.3% ± 0.1 | 0/30 |
| Misleading exposure | C − A | -18.9% ± 0.1 | 0/30 |
| Misleading exposure | B − C | -14.4% ± 0.1 | 0/30 |
| Audience accuracy | B − A | 0.141 ± 0.001 | 30/30 |
| Audience accuracy | C − A | 0.098 ± 0.001 | 30/30 |
| Audience accuracy | B − C | 0.043 ± 0.001 | 30/30 |
| Deceiver share of views | B − A | -18.3% ± 0.1 | 0/30 |
| Deceiver share of views | C − A | -7.3% ± 0.1 | 0/30 |
| Deceiver share of views | B − C | -11.0% ± 0.0 | 0/30 |

### E1. Crowd judgment: share of posts whose correctness the crowd rating predicts

| Economy | Reliability-weighted | Unweighted majority |
|---|---|---|
| A: Attention | 83.9% ± 0.2 | 68.9% ± 0.3 |
| B: Evidence | 81.8% ± 0.2 | 68.1% ± 0.3 |
| C: Hybrid | 83.1% ± 0.2 | 68.7% ± 0.3 |

### E2. Feedback delay (20 seeds)

| Economy | Delay d | Honest adoption, whole run | Honest adoption, final 100 | Misleading exposure, whole run | Misleading exposure, final 100 |
|---|---|---|---|---|---|
| B: Evidence | 0 | 58.4% ± 0.2 | 58.0% ± 0.3 | 10.3% ± 0.1 | 9.9% ± 0.1 |
| B: Evidence | 5 | 57.8% ± 0.2 | 58.0% ± 0.2 | 10.7% ± 0.1 | 10.0% ± 0.1 |
| B: Evidence | 25 | 56.1% ± 0.1 | 58.0% ± 0.2 | 11.9% ± 0.1 | 10.1% ± 0.0 |
| B: Evidence | 100 | 53.0% ± 0.1 | 57.7% ± 0.2 | 15.0% ± 0.1 | 10.4% ± 0.1 |
| C: Hybrid | 0 | 33.9% ± 0.2 | 35.1% ± 0.1 | 24.9% ± 0.1 | 24.4% ± 0.1 |
| C: Hybrid | 5 | 33.3% ± 0.1 | 35.3% ± 0.1 | 25.2% ± 0.1 | 24.4% ± 0.1 |
| C: Hybrid | 25 | 32.6% ± 0.1 | 35.4% ± 0.1 | 25.8% ± 0.1 | 24.4% ± 0.1 |
| C: Hybrid | 100 | 31.7% ± 0.1 | 35.6% ± 0.1 | 27.4% ± 0.1 | 24.5% ± 0.1 |

### E3. Share of hybrid pay that comes from attention, λ (20 seeds)

| λ | Honest adoption | Sensational share | Misleading exposure | Audience accuracy | Deceiver reward / round |
|---|---|---|---|---|---|
| 0.0 | 57.6% ± 0.2 | 16.6% ± 0.1 | 18.8% ± 0.1 | 0.884 ± 0.001 | 0.277 ± 0.002 |
| 0.1 | 54.5% ± 0.2 | 21.8% ± 0.2 | 19.7% ± 0.1 | 0.882 ± 0.001 | 0.320 ± 0.002 |
| 0.25 | 48.3% ± 0.2 | 30.7% ± 0.1 | 21.4% ± 0.1 | 0.877 ± 0.001 | 0.383 ± 0.002 |
| 0.5 | 35.3% ± 0.1 | 47.0% ± 0.1 | 24.4% ± 0.1 | 0.871 ± 0.001 | 0.488 ± 0.001 |
| 0.75 | 21.5% ± 0.1 | 62.7% ± 0.1 | 27.3% ± 0.1 | 0.867 ± 0.001 | 0.593 ± 0.001 |
| 1.0 | 10.8% ± 0.1 | 75.9% ± 0.1 | 29.4% ± 0.2 | 0.864 ± 0.001 | 0.696 ± 0.001 |

### E4. Deception prevalence and coordination (10 seeds): audience accuracy, then misleading exposure

| Deceivers | Share | Aud. acc. A | Aud. acc. B | Aud. acc. C | Mislead A | Mislead B | Mislead C |
|---|---|---|---|---|---|---|---|
| independent | 0% | 0.827 ± 0.001 | 0.948 ± 0.001 | 0.932 ± 0.001 | 36.3% ± 0.1 | 3.3% ± 0.1 | 11.9% ± 0.2 |
| independent | 10% | 0.811 ± 0.001 | 0.940 ± 0.001 | 0.916 ± 0.001 | 38.5% ± 0.1 | 5.1% ± 0.1 | 15.7% ± 0.2 |
| independent | 30% | 0.773 ± 0.001 | 0.914 ± 0.002 | 0.871 ± 0.002 | 43.2% ± 0.2 | 10.0% ± 0.1 | 24.4% ± 0.2 |
| independent | 50% | 0.728 ± 0.001 | 0.869 ± 0.002 | 0.805 ± 0.002 | 48.4% ± 0.1 | 17.2% ± 0.1 | 34.9% ± 0.2 |
| independent | 70% | 0.671 ± 0.002 | 0.782 ± 0.003 | 0.702 ± 0.003 | 54.4% ± 0.1 | 29.3% ± 0.2 | 48.6% ± 0.2 |
| coordinated | 0% | 0.827 ± 0.001 | 0.948 ± 0.001 | 0.932 ± 0.001 | 36.3% ± 0.1 | 3.3% ± 0.1 | 11.9% ± 0.2 |
| coordinated | 10% | 0.810 ± 0.001 | 0.940 ± 0.001 | 0.914 ± 0.001 | 39.8% ± 0.1 | 4.9% ± 0.1 | 16.1% ± 0.2 |
| coordinated | 30% | 0.787 ± 0.001 | 0.918 ± 0.001 | 0.882 ± 0.002 | 47.1% ± 0.1 | 9.4% ± 0.1 | 26.2% ± 0.2 |
| coordinated | 50% | 0.766 ± 0.001 | 0.891 ± 0.001 | 0.848 ± 0.002 | 55.7% ± 0.1 | 16.5% ± 0.1 | 40.6% ± 0.2 |
| coordinated | 70% | 0.736 ± 0.002 | 0.853 ± 0.002 | 0.803 ± 0.002 | 67.2% ± 0.1 | 29.9% ± 0.3 | 62.2% ± 0.2 |

### E4. Misleading exposure on the 10 campaign topics only (coordinated)

| Deceivers | A | B | C |
|---|---|---|---|
| 10% | 56.2% | 17.6% | 38.4% |
| 30% | 72.2% | 42.1% | 65.6% |
| 50% | 81.9% | 62.6% | 82.0% |
| 70% | 89.7% | 79.9% | 92.9% |

### E5. Hybrid ablations (20 seeds)

| Variant | Mislead (indep.) | Honest adopt (indep.) | Mislead (coord.) | Honest adopt (coord.) |
|---|---|---|---|---|
| full hybrid | 24.4% ± 0.1 | 35.3% ± 0.1 | 26.2% ± 0.1 | 35.5% ± 0.1 |
| no attention in ranking | 14.6% ± 0.1 | 44.8% ± 0.1 | 15.8% ± 0.1 | 44.8% ± 0.1 |
| no evidence in ranking | 23.2% ± 0.2 | 24.1% ± 0.1 | 24.6% ± 0.2 | 24.6% ± 0.1 |
| no crowd ratings | 28.7% ± 0.1 | 36.4% ± 0.1 | 29.3% ± 0.1 | 36.5% ± 0.1 |
| no account trust | 28.4% ± 0.1 | 37.4% ± 0.1 | 33.8% ± 0.1 | 37.7% ± 0.1 |
| unweighted crowd | 27.3% ± 0.1 | 35.6% ± 0.1 | 30.5% ± 0.1 | 36.1% ± 0.1 |

### E6. Coordinated deceivers who lie only part of the time (10 seeds)

| Lie probability | Campaign-topic mislead A | B | C | Deceiver views A | B | C | Deceiver trust B | Deceiver trust C |
|---|---|---|---|---|---|---|---|---|
| 1.0 | 72.2% ± 0.2 | 42.1% ± 0.3 | 65.6% ± 0.3 | 21.0% ± 0.1 | 6.2% ± 0.0 | 15.4% ± 0.1 | 0.106 ± 0.000 | 0.106 ± 0.000 |
| 0.5 | 57.0% ± 0.2 | 30.1% ± 0.2 | 40.5% ± 0.2 | 16.5% ± 0.1 | 11.8% ± 0.1 | 20.6% ± 0.1 | 0.460 ± 0.001 | 0.460 ± 0.001 |
| 0.25 | 44.8% ± 0.2 | 17.5% ± 0.2 | 24.0% ± 0.3 | 12.9% ± 0.1 | 15.9% ± 0.1 | 23.0% ± 0.1 | 0.636 ± 0.001 | 0.636 ± 0.001 |

### E7a. Learning settings (5 seeds): honest adoption, then misleading exposure

| T | η | Adopt A | Adopt B | Adopt C | Mislead A | Mislead B | Mislead C |
|---|---|---|---|---|---|---|---|
| 0.1 | 0.05 | 0.1% | 62.2% | 15.9% | 42.6% | 8.1% | 28.0% |
| 0.1 | 0.1 | 0.2% | 60.5% | 17.3% | 43.0% | 8.4% | 27.6% |
| 0.1 | 0.3 | 0.4% | 55.4% | 22.3% | 43.3% | 9.9% | 26.7% |
| 0.2 | 0.05 | 3.0% | 59.6% | 32.3% | 42.9% | 9.4% | 24.7% |
| 0.2 | 0.1 | 3.2% | 57.8% | 35.3% | 43.1% | 9.9% | 24.2% |
| 0.2 | 0.3 | 4.0% | 56.7% | 35.7% | 43.3% | 10.2% | 24.1% |
| 0.5 | 0.05 | 21.9% | 53.2% | 45.1% | 44.5% | 11.8% | 22.3% |
| 0.5 | 0.1 | 22.3% | 53.1% | 45.2% | 44.5% | 11.9% | 22.3% |
| 0.5 | 0.3 | 22.4% | 53.0% | 45.2% | 44.5% | 11.9% | 22.3% |

### E7b. Network rewiring (0 = ring lattice, 1 = random network; 10 seeds)

| Rewiring | Adopt A | Adopt B | Adopt C | Mislead A | Mislead B | Mislead C |
|---|---|---|---|---|---|---|
| 0.0 | 3.2% | 57.9% | 35.2% | 43.2% | 10.0% | 24.4% |
| 0.1 | 3.2% | 58.0% | 35.2% | 43.2% | 10.0% | 24.4% |
| 1.0 | 3.2% | 57.9% | 35.2% | 43.2% | 10.0% | 24.4% |

### E7c. Investigation cost (10 seeds): investigation share, then honest adoption

| Cost | Invest A | Invest B | Invest C | Adopt A | Adopt B | Adopt C |
|---|---|---|---|---|---|---|
| 0.0 | 2.5% | 57.4% | 36.0% | 4.3% | 71.5% | 48.9% |
| 0.15 | 1.4% | 36.4% | 19.3% | 3.2% | 58.0% | 35.2% |
| 0.3 | 0.9% | 20.2% | 8.8% | 2.7% | 47.8% | 26.1% |
| 0.5 | 0.6% | 8.0% | 2.8% | 2.4% | 41.2% | 20.5% |

### E8. Trust counted as right/wrong (proposal) vs Brier-weighted (final model), 20 seeds

| Economy | Trust formula | Sensational share | Honest adoption | Misleading exposure | Mean trust, adaptive |
|---|---|---|---|---|---|
| B: Evidence | Brier-weighted | 16.8% ± 0.1 | 58.0% ± 0.2 | 10.0% ± 0.1 | 0.866 ± 0.001 |
| B: Evidence | right/wrong | 16.6% ± 0.1 | 57.7% ± 0.2 | 9.4% ± 0.1 | 0.834 ± 0.001 |
| C: Hybrid | Brier-weighted | 47.0% ± 0.1 | 35.3% ± 0.1 | 24.4% ± 0.1 | 0.823 ± 0.001 |
| C: Hybrid | right/wrong | 47.0% ± 0.1 | 35.2% ± 0.1 | 24.0% ± 0.1 | 0.795 ± 0.002 |

### E9. Redesigned hybrids vs the evidence economy (20 seeds)

| Condition | Economy | Honest adoption (final) | Misleading exposure (whole run) | Campaign-topic misleading (final) | Views to top 10% |
|---|---|---|---|---|---|
| baseline | B: evidence | 58.0% ± 0.2 | 10.7% ± 0.1 |  | 28.9% ± 0.1 |
| baseline | C2: no attention in ranking, 10% attention pay | 55.7% ± 0.1 | 11.8% ± 0.1 |  | 25.0% ± 0.0 |
| baseline | C3: no attention in ranking or pay | 57.1% ± 0.2 | 11.3% ± 0.1 |  | 25.1% ± 0.0 |
| baseline | C: original hybrid | 35.3% ± 0.1 | 25.2% ± 0.1 |  | 18.8% ± 0.0 |
| long delay (d = 100) | B: evidence | 57.7% ± 0.2 | 15.0% ± 0.1 |  | 28.7% ± 0.0 |
| long delay (d = 100) | C2: no attention in ranking, 10% attention pay | 55.5% ± 0.2 | 15.3% ± 0.1 |  | 24.8% ± 0.0 |
| long delay (d = 100) | C3: no attention in ranking or pay | 57.0% ± 0.2 | 14.8% ± 0.1 |  | 24.9% ± 0.0 |
| long delay (d = 100) | C: original hybrid | 35.6% ± 0.1 | 27.4% ± 0.1 |  | 18.7% ± 0.0 |
| coordinated campaign | B: evidence | 58.0% ± 0.2 | 10.4% ± 0.1 | 42.1% ± 0.2 | 30.0% ± 0.1 |
| coordinated campaign | C2: no attention in ranking, 10% attention pay | 55.9% ± 0.2 | 13.1% ± 0.1 | 52.5% ± 0.2 | 25.9% ± 0.0 |
| coordinated campaign | C3: no attention in ranking or pay | 57.2% ± 0.2 | 12.5% ± 0.1 | 51.9% ± 0.2 | 26.0% ± 0.0 |
| coordinated campaign | C: original hybrid | 35.5% ± 0.1 | 27.3% ± 0.1 | 65.6% ± 0.1 | 19.9% ± 0.0 |
| coordinated + long delay | B: evidence | 57.7% ± 0.2 | 16.2% ± 0.1 | 43.3% ± 0.2 | 29.7% ± 0.0 |
| coordinated + long delay | C2: no attention in ranking, 10% attention pay | 55.7% ± 0.2 | 18.5% ± 0.1 | 53.3% ± 0.2 | 25.7% ± 0.0 |
| coordinated + long delay | C3: no attention in ranking or pay | 57.1% ± 0.2 | 18.1% ± 0.1 | 52.8% ± 0.2 | 25.8% ± 0.0 |
| coordinated + long delay | C: original hybrid | 35.9% ± 0.1 | 31.1% ± 0.1 | 66.0% ± 0.1 | 19.8% ± 0.0 |
