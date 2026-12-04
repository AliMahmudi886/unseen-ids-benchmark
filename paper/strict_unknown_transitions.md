# Paired decision transitions

Both scores are evaluated on identically ordered destination samples.
Rates use the entire named cohort within each seed and then average
the three seed-level rates. The columns show selected transitions,
with MSP as the starting decision and distance as the final decision.

| Direction | Held out | Cohort | Known attack to UNKNOWN | UNKNOWN to known attack | No alert to any alert | Any alert to no alert |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| UNSW-to-TON | dos | benign | 3.04% | 1.59% | 0.61% | 1.47% |
| UNSW-to-TON | dos | held_out | 33.93% | 0.50% | 0.07% | 0.22% |
| UNSW-to-TON | backdoor | benign | 3.09% | 1.48% | 0.61% | 1.37% |
| UNSW-to-TON | backdoor | held_out | 0.00% | 95.45% | 0.15% | 0.00% |
| TON-to-UNSW | dos | benign | 54.74% | 0.00% | 18.77% | 5.38% |
| TON-to-UNSW | dos | held_out | 17.21% | 0.00% | 41.55% | 3.17% |
| TON-to-UNSW | backdoor | benign | 52.01% | 0.00% | 21.15% | 1.05% |
| TON-to-UNSW | backdoor | held_out | 10.01% | 0.00% | 46.42% | 0.89% |

## Shared and method-specific failures

For benign flows, failure is any alert. For held-out family flows,
failure is any outcome other than UNKNOWN. Each row partitions its
cohort into four categories. Rates average the three seeds equally.

| Direction | Held out | Cohort | Both fail | MSP only fails | Distance only fails | Neither fails |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| UNSW-to-TON | dos | benign | 60.40% | 1.47% | 0.61% | 37.52% |
| UNSW-to-TON | dos | held_out | 64.99% | 34.00% | 0.72% | 0.29% |
| UNSW-to-TON | backdoor | benign | 60.32% | 1.37% | 0.61% | 37.70% |
| UNSW-to-TON | backdoor | held_out | 4.40% | 0.15% | 95.45% | 0.00% |
| TON-to-UNSW | dos | benign | 55.20% | 5.38% | 18.77% | 20.65% |
| TON-to-UNSW | dos | held_out | 34.70% | 58.75% | 3.17% | 3.37% |
| TON-to-UNSW | backdoor | benign | 52.54% | 1.05% | 21.15% | 25.26% |
| TON-to-UNSW | backdoor | held_out | 31.94% | 56.43% | 0.89% | 10.74% |

## Agreement and union of fixed decisions

Agreement requires both methods to alert and both to label UNKNOWN
for a strict UNKNOWN decision. Union requires either method for
each outcome. Rates average seeds equally. No thresholds are refit.

| Direction | Held out | Rule | Strict UNKNOWN recall | Total benign FPR |
| --- | --- | --- | ---: | ---: |
| UNSW-to-TON | dos | Agreement | 0.29% | 60.40% |
| UNSW-to-TON | dos | Union | 35.01% | 62.48% |
| UNSW-to-TON | backdoor | Agreement | 0.00% | 60.32% |
| UNSW-to-TON | backdoor | Union | 95.60% | 62.30% |
| TON-to-UNSW | dos | Agreement | 3.37% | 55.20% |
| TON-to-UNSW | dos | Union | 65.30% | 79.35% |
| TON-to-UNSW | backdoor | Agreement | 10.74% | 52.54% |
| TON-to-UNSW | backdoor | Union | 68.06% | 74.74% |
