# Strict UNKNOWN transfer

- Maximum softmax uncertainty uses `runs/uq-strict-unknown-transfer.json`.
- Benign distance uses `runs/uq-strict-unknown-transfer-benign-distance.json`.

Generate both aggregates using the [reproduction guide](reproduction.md).
Cells show the mean [minimum, maximum] over three sampling seeds.
Strict recall counts explicit UNKNOWN outcomes among held-out family flows.
Any-alert recall also counts known-attack alerts on those flows.
Both FPR columns use benign destination flows as the denominator.
AUROC and average precision are recorded novelty ranking metrics.
UNKNOWN prevalence is the held-out family share of the eligible target
panel. It gives the AP of a constant score on the same panel.
The ranges describe seed sensitivity within the same benchmark contexts.

| Direction | Held out | Method | UNKNOWN prevalence | Strict recall | Any-alert recall | AUROC | AP | UNKNOWN FPR | Total FPR |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| UNSW-to-TON | dos | Maximum softmax uncertainty | 0.01287 [0.01278, 0.01304] | 0.01012 [0.00654, 0.01528] | 0.34939 [0.32623, 0.37555] | 0.11754 [0.10456, 0.12440] | 0.00709 [0.00699, 0.00723] | 0.58819 [0.58586, 0.59245] | 0.61871 [0.61651, 0.62233] |
| UNSW-to-TON | dos | Benign distance | 0.01287 [0.01278, 0.01304] | 0.34288 [0.32196, 0.36681] | 0.34792 [0.32836, 0.37118] | 0.44778 [0.42836, 0.46360] | 0.17302 [0.16997, 0.17880] | 0.59409 [0.59294, 0.59479] | 0.61009 [0.60909, 0.61139] |
| UNSW-to-TON | backdoor | Maximum softmax uncertainty | 0.00613 [0.00605, 0.00622] | 0.95452 [0.94931, 0.95909] | 0.95452 [0.94931, 0.95909] | 0.81616 [0.54543, 0.95180] | 0.20190 [0.00716, 0.30845] | 0.58553 [0.58194, 0.58982] | 0.61686 [0.61409, 0.61941] |
| UNSW-to-TON | backdoor | Benign distance | 0.00613 [0.00605, 0.00622] | 0.00149 [0.00000, 0.00448] | 0.95601 [0.94931, 0.95964] | 0.37260 [0.37115, 0.37459] | 0.00519 [0.00513, 0.00526] | 0.59393 [0.59280, 0.59455] | 0.60924 [0.60753, 0.61145] |
| TON-to-UNSW | dos | Maximum softmax uncertainty | 0.00276 [0.00256, 0.00297] | 0.06546 [0.05096, 0.07692] | 0.23751 [0.23077, 0.24204] | 0.70685 [0.70119, 0.71378] | 0.00660 [0.00540, 0.00832] | 0.05808 [0.00929, 0.14994] | 0.60581 [0.55239, 0.70396] |
| TON-to-UNSW | dos | Benign distance | 0.00276 [0.00256, 0.00297] | 0.62125 [0.59236, 0.66864] | 0.62125 [0.59236, 0.66864] | 0.31012 [0.30487, 0.31666] | 0.01516 [0.01310, 0.01814] | 0.73938 [0.73410, 0.74914] | 0.73972 [0.73462, 0.74937] |
| TON-to-UNSW | backdoor | Maximum softmax uncertainty | 0.00207 [0.00196, 0.00214] | 0.11637 [0.07438, 0.15179] | 0.21647 [0.17355, 0.27049] | 0.75521 [0.73726, 0.77707] | 0.00616 [0.00494, 0.00757] | 0.01541 [0.01502, 0.01585] | 0.53590 [0.52569, 0.54730] |
| TON-to-UNSW | backdoor | Benign distance | 0.00207 [0.00196, 0.00214] | 0.67171 [0.61607, 0.71311] | 0.67171 [0.61607, 0.71311] | 0.27560 [0.24911, 0.30453] | 0.00512 [0.00417, 0.00569] | 0.73651 [0.73426, 0.73782] | 0.73686 [0.73478, 0.73803] |

## Held-out flows receiving a known-attack alert

Known-attack alerts are any alerts minus explicit UNKNOWN decisions.
Percentages average seeds equally. Counts sum sampled appearances
across seeds and can count the same underlying flow more than once.
The last column is benign-distance minus MSP total benign FPR.

| Direction | Held out | MSP known alerts | Distance known alerts | FPR difference (pp) |
| --- | --- | ---: | ---: | ---: |
| UNSW-to-TON | dos | 470 (33.93%) | 7 (0.50%) | -0.86 |
| UNSW-to-TON | backdoor | 0 (0.00%) | 630 (95.45%) | -0.76 |
| TON-to-UNSW | dos | 81 (17.21%) | 0 (0.00%) | +13.39 |
| TON-to-UNSW | backdoor | 36 (10.01%) | 0 (0.00%) | +20.10 |

## Paired differences across sampling seeds

Each cell is benign distance minus MSP in percentage points,
reported as mean [minimum, maximum] of within-seed differences.
These descriptive ranges are not confidence intervals.

| Direction | Held out | Strict recall difference | UNKNOWN FPR difference | Total FPR difference |
| --- | --- | ---: | ---: | ---: |
| UNSW-to-TON | dos | +33.28 [+31.34, +35.15] | +0.59 [+0.21, +0.89] | -0.86 [-1.09, -0.74] |
| UNSW-to-TON | backdoor | -95.30 [-95.91, -94.93] | +0.84 [+0.47, +1.09] | -0.76 [-0.96, -0.53] |
| TON-to-UNSW | dos | +55.58 [+53.42, +59.17] | +68.13 [+59.92, +72.56] | +13.39 [+4.54, +18.28] |
| TON-to-UNSW | backdoor | +55.53 [+46.43, +61.16] | +72.11 [+71.92, +72.25] | +20.10 [+18.75, +21.23] |

## Joint recall and false-alert comparison

A method improves both outcomes when strict recall is higher and
benign FPR is lower in the same seed. The other column includes
trade-offs and exact ties. Counts are descriptive.

| Direction | Held out | Benign FPR definition | Distance better on both | MSP better on both | Neither better on both |
| --- | --- | --- | ---: | ---: | ---: |
| UNSW-to-TON | dos | UNKNOWN only | 0 | 0 | 3 |
| UNSW-to-TON | dos | All alerts | 3 | 0 | 0 |
| UNSW-to-TON | backdoor | UNKNOWN only | 0 | 3 | 0 |
| UNSW-to-TON | backdoor | All alerts | 0 | 0 | 3 |
| TON-to-UNSW | dos | UNKNOWN only | 0 | 0 | 3 |
| TON-to-UNSW | dos | All alerts | 0 | 0 | 3 |
| TON-to-UNSW | backdoor | UNKNOWN only | 0 | 0 | 3 |
| TON-to-UNSW | backdoor | All alerts | 0 | 0 | 3 |

## Benign flows routed to the known-attack alert category

Final known-attack FPR equals total benign FPR minus UNKNOWN-only
benign FPR. Each rate uses all benign destination flows.
Cells average seeds equally. The last column is distance minus MSP.

| Direction | Held out | MSP known-attack FPR | Distance known-attack FPR | Difference (pp) |
| --- | --- | ---: | ---: | ---: |
| UNSW-to-TON | dos | 3.05% | 1.60% | -1.45 |
| UNSW-to-TON | backdoor | 3.13% | 1.53% | -1.60 |
| TON-to-UNSW | dos | 54.77% | 0.03% | -54.74 |
| TON-to-UNSW | backdoor | 52.05% | 0.03% | -52.01 |
