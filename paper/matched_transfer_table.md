# Matched transfer

The source aggregate is `runs/uq-matched-transfer.json`.
Generate it using the [reproduction guide](reproduction.md).
Cells report the
mean and observed range across seeds 17, 31 and 73. These ranges describe
sampling sensitivity and do not estimate independent-capture uncertainty.
AP is average precision. Prevalence is the positive-class fraction.
FPR uses benign flows as its denominator and recall uses attack flows.
Precision uses alerted flows as its denominator. Alerts per 1,000
uses all test flows and reflects this panel's sampled prevalence.
Precision is unavailable if any seed produces no alerts.

| Direction | Test panel | Prevalence | AUROC | AP | FPR | Recall | Precision | Alerts per 1,000 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| UNSW-to-TON | within | 0.09029 [0.08958, 0.09079] | 0.95787 [0.95603, 0.96004] | 0.81729 [0.80825, 0.82297] | 0.01648 [0.01550, 0.01747] | 0.73794 [0.72762, 0.75011] | 0.81647 [0.81032, 0.82198] | 81.62 [79.29, 83.78] |
| UNSW-to-TON | external | 0.41319 [0.41205, 0.41380] | 0.34356 [0.33771, 0.34778] | 0.33947 [0.33800, 0.34173] | 0.61708 [0.61646, 0.61782] | 0.22319 [0.21943, 0.22995] | 0.20296 [0.20063, 0.20688] | 454.33 [452.48, 458.00] |
| TON-to-UNSW | within | 0.81087 [0.80953, 0.81283] | 0.72603 [0.72485, 0.72680] | 0.88650 [0.88593, 0.88728] | 0.05265 [0.05116, 0.05439] | 0.10968 [0.09713, 0.11769] | 0.89893 [0.89184, 0.90259] | 98.89 [88.53, 105.68] |
| TON-to-UNSW | external | 0.05341 [0.05260, 0.05498] | 0.18124 [0.16848, 0.19783] | 0.03195 [0.03013, 0.03286] | 0.60699 [0.59233, 0.61883] | 0.11995 [0.10766, 0.12671] | 0.01102 [0.01000, 0.01177] | 580.98 [566.82, 591.77] |

## Alert burden at common hypothetical prevalences

For each destination fold, hold recall and benign FPR fixed at their
observed values. Reweight attack alerts by prevalence and false alerts
by its complement. Compute ratios per seed before averaging equally.
These scenarios model only a change in class proportions.

| Direction | Hypothetical attack prevalence | Alerts per 1,000 | Precision |
| --- | ---: | ---: | ---: |
| UNSW-to-TON | 1% | 613.14 | 0.36% |
| TON-to-UNSW | 1% | 602.12 | 0.20% |
| UNSW-to-TON | 5% | 597.39 | 1.87% |
| TON-to-UNSW | 5% | 582.64 | 1.03% |
| UNSW-to-TON | 10% | 577.69 | 3.86% |
| TON-to-UNSW | 10% | 558.29 | 2.15% |

## Benign FPR limits for illustrative precision targets

Assume 1% attack prevalence and hold each destination fold's recall
fixed. For prevalence p, recall r and a desired precision q, the
maximum benign FPR is p * r * (1 - q) / ((1 - p) * q).
Cells average the resulting limits across seeds. These are
conditional requirements, with no change to the tested thresholds.

| Direction | Observed benign FPR | FPR limit for 10% precision | FPR limit for 25% precision | FPR limit for 50% precision |
| --- | ---: | ---: | ---: | ---: |
| UNSW-to-TON | 61.71% | 2.029% | 0.676% | 0.225% |
| TON-to-UNSW | 60.70% | 1.090% | 0.363% | 0.121% |

## Uniform alerts at the same alert volume

For each evaluation fold, a uniform sample of the same number of
alerts has expected precision equal to attack prevalence and
expected attack recall equal to the alerted fraction of test flows.
The baseline is analytical and uses test labels only for evaluation.
Precision lift is the mean of per-seed model-to-baseline ratios.

| Direction | Test panel | Model precision | Uniform precision | Model recall | Uniform recall | Precision lift |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| UNSW-to-TON | within | 81.65% | 9.03% | 73.79% | 8.16% | 9.043x |
| UNSW-to-TON | external | 20.30% | 41.32% | 22.32% | 45.43% | 0.491x |
| TON-to-UNSW | within | 89.89% | 81.09% | 10.97% | 9.89% | 1.109x |
| TON-to-UNSW | external | 1.10% | 5.34% | 11.99% | 58.10% | 0.206x |
