# Paired single-feature removal

Source aggregate: `runs/uq-matched-transfer-ablation.json`.
Each cell is mean [minimum, maximum] across three within-seed
differences in percentage points. Differences are removal minus
full-feature baseline on the destination panel.

Joint improvements count seeds with higher AUROC and lower benign FPR.
| Direction | Removed feature | AUROC difference | AP difference | Recall difference | Benign FPR difference | Joint improvements |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| UNSW-to-TON | FLOW_DURATION_MILLISECONDS | -5.91 [-6.23, -5.38] | -0.72 [-0.81, -0.60] | +22.98 [+22.29, +23.37] | -2.61 [-2.65, -2.52] | 0/3 |
| UNSW-to-TON | IN_BYTES | -1.75 [-1.95, -1.62] | -1.21 [-1.34, -1.11] | -1.32 [-1.60, -1.16] | -0.96 [-0.98, -0.94] | 0/3 |
| UNSW-to-TON | IN_PKTS | -10.74 [-11.02, -10.59] | -4.04 [-4.14, -3.96] | -2.24 [-2.75, -1.45] | -0.31 [-0.57, +0.11] | 0/3 |
| UNSW-to-TON | OUT_BYTES | +2.98 [+2.60, +3.47] | +1.13 [+0.97, +1.43] | +2.61 [+2.35, +2.96] | -5.95 [-7.70, -2.50] | 3/3 |
| UNSW-to-TON | OUT_PKTS | -11.67 [-12.12, -11.28] | -4.14 [-4.50, -3.89] | -4.17 [-4.34, -4.08] | -0.65 [-0.78, -0.52] | 0/3 |
| TON-to-UNSW | FLOW_DURATION_MILLISECONDS | +11.30 [+11.01, +11.71] | +0.49 [+0.45, +0.54] | +5.29 [+3.32, +9.00] | -13.44 [-17.34, -10.06] | 3/3 |
| TON-to-UNSW | IN_BYTES | -0.26 [-0.58, +0.14] | +0.17 [+0.15, +0.18] | -0.18 [-0.35, -0.06] | -0.35 [-1.08, +0.58] | 0/3 |
| TON-to-UNSW | IN_PKTS | -1.18 [-2.59, -0.36] | +0.41 [+0.22, +0.74] | -0.02 [-0.51, +0.67] | -9.18 [-9.68, -8.90] | 0/3 |
| TON-to-UNSW | OUT_BYTES | +1.23 [+0.28, +1.79] | +0.06 [-0.02, +0.14] | +6.71 [+6.59, +6.93] | +10.51 [+9.11, +11.90] | 0/3 |
| TON-to-UNSW | OUT_PKTS | +0.42 [-0.42, +0.97] | +0.00 [-0.08, +0.07] | +2.57 [+2.15, +3.20] | +8.03 [+6.75, +9.18] | 0/3 |
