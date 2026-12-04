# Trustworthy AI for Unseen Cyberattack Detection Under Cross-Dataset Distribution Shift

*A Reproducible Benchmark of Open-Set Recognition, Anomaly Detection, Explainability, and Model Calibration in Heterogeneous Network Environments*

**Research draft with exploratory results**

## Abstract
A network intrusion detector can meet a source alert budget and still fail when transferred to another network. We evaluated five-feature logistic baselines on the University of Queensland NetFlow v3 derivatives of UNSW-NB15 and TON_IoT using chronological source partitions, matched sampling budgets, identical exact-row deduplication policies, and three sampling seeds. In two-direction binary transfer, mean target AUROC was 0.344 for UNSW-to-TON and 0.181 for TON-to-UNSW. At thresholds selected for a nominal 1% benign alert budget in each source, mean target benign false-alert rates were 61.71% and 60.70%, respectively. Exploratory family-withholding experiments also showed that high strict UNKNOWN recall could coincide with rejection of benign destination flows. These results characterize two benchmark contexts under a frozen source-only protocol. Independent capture groups remain unverified, so the proposed pooled versus worst-group calibration hypothesis is still open.

## Introduction
Closed-set discrimination within one benchmark supplies limited evidence about operating behavior in another environment. Recent unauthorized access to France's FICOBA register and a separate FBI-assisted disruption of compromised routers illustrate the policy relevance of cyber defense. Those incidents motivate the study and supply no study observations. [DGFiP](https://www.impots.gouv.fr/actualite/acces-illegitimes-au-fichier-national-des-comptes-bancaires-ficoba) · [US DOJ](https://www.justice.gov/opa/pr/justice-department-conducts-court-authorized-disruption-dns-hijacking-network-controlled)

## Related Work
Standardized flow features enable directional comparisons across network benchmarks. Sarhan et al. assess common features, and Jin and Lee investigate threshold transfer and operating behavior. Younas evaluates calibrated hybrid abstention with family withholding. Guo et al. and Ovadia et al. motivate separate measurement of confidence calibration under shift. See the linked literature review for primary sources and scope.

## Research Gap
We investigate the incremental value of calibrating to independently defined benign capture groups when both the traffic environment and attack family change. The comparison freezes the backbone and scores and introduces a conservative pooled control to distinguish a group-aware decision from general threshold conservatism.

## Problem Formulation
For a source-fit score s(x), a fixed known-attack gate a(x), and threshold t, a record produces an alert when a(x) is true or s(x) exceeds t. Unknown recall concerns strict novelty rejection for the held-out attack family. Benign alert FPR includes both components of the gate.

## Methodology
Fit all transformations, scores and calibrators on independent source partitions. Use grouped or chronological splits where provenance permits. Compare pooled, equal-group and worst-group thresholds on identical scores and publish paired intervals over appropriate held-out groups.

## Experimental Setup
CICIoT2023, TON_IoT and UNSW-NB15 are candidate releases. The reported exploratory experiments use UQ NF-UNSW-NB15-v3 and NF-ToN-IoT-v3. Their feature dictionaries matched byte-for-byte, while capture-group provenance and cross-domain label equivalence remain unresolved. The primary hypothesis, margins and evaluation plans appear in the [protocol](../docs/protocol.md).

## Results
An exploratory binary temporal baseline used the UQ NF-UNSW-NB15-v3 derivative (A11964). A seed-17 5% Bernoulli sample yielded 56,593 January training flows and 61,838 February test flows. Logistic regression using five log-transformed, training-standardized flow statistics achieved ROC-AUC 0.94968 and average precision 0.77610 at a test attack prevalence of 8.91%. At a fixed 0.5 threshold, benign false alert rate was 0.12605% and attack recall was 32.59528% (3,714 missed attacks). The pilot evaluates one temporal contrast. The primary joint family/domain experiment remains pending.

### Temporal pilot sensitivity to exact duplicates

Dropping 14,815 excess exact CSV rows before retaining the seed-17 sample yielded 56,402 January training flows and 61,231 February test flows. At the same operating point, AUROC was 0.95274, average precision was 0.79842 at 9.00% test prevalence, benign FPR was 0.14537%, and attack recall was 33.03%. The two samples contain different retained rows. Exact-row deduplication and temporal separation do not establish the independence of sessions or devices.

### Temporal transfer of a source-calibrated threshold

Using the deduplicated pilot, we fitted on Jan 22 and selected a strict alert threshold of 0.1428577 using 1,981 benign Jan 23 flows and a nominal 1% calibration budget. The realized source rate was 0.959%. On the same frozen model and February test records, the calibrated threshold yielded 76.19% attack recall and 1.852% benign FPR, compared with 33.90% recall and 0.145% benign FPR at 0.5. The source budget did not hold in this observed February sample.

In the same temporal pilot, the source-calibrated threshold detected 1,032 of 1,851 Exploits and 18 of 67 Analysis records. Exploits accounted for 819 of 1,312 residual misses. The Worms estimate (5 of 6 detected) has a small denominator. These are binary alert counts stratified by the publisher family labels.

### Exploratory temporal family holdout

We selected Exploits after examining the previous pilot's error breakdown. Excluding that family from all source roles removed 5,622 eligible deduplicated records before sampling. The holdout model alerted on 203 of 1,851 February Exploits at threshold 0.5 and on 1,033 at the threshold fitted to January benign traffic. February benign FPR at the calibrated threshold was 1.829%. This post hoc, single-release analysis measures binary alerts on a held-out family. It supplies no unknown-class rejection or cross-dataset evidence.

### All nine temporal family holdouts

The full exploratory suite withheld each publisher attack family in turn using the same deduplicated February evaluation sample and seed 17. Macro recall of the excluded family was 31.52% at the fixed 0.5 threshold and 75.43% with individual thresholds calibrated under the nominal 1% January benign FPR budget. February benign FPR with source calibration ranged from 1.83% to 1.90%, exceeding the source budget in every fold. Calibrated recall ranged from 17/67 (25.37%) for Analysis to 86/86 for Shellcode. Worms contributed only six test records and therefore has the same macro weight despite substantially lower support. These runs share the same source and target time windows and are not independent replications.

### Sensitivity to row sampling

Across seeds 17, 31, and 73 (27 family–seed runs), mean macro held-out-family recall was 29.15% at the fixed 0.5 threshold and 73.39% under source calibration. Source benign FPR stayed at or below 1% in every run, while February benign FPR was 1.65–1.90%. Different seeds change the sampled rows within the same acquisition periods. Their variation measures sampling sensitivity and supplies no independent domain replication.

The uncalibrated attack probabilities in the source-threshold temporal pilot had February Brier score 0.04358 and binary probability ECE 0.04460 with 15 equal-width bins on 61,231 sampled flows. Selecting an alert threshold does not alter the probabilities.

### Exploratory UNSW-to-TON_IoT transfer

The UQ NetFlow v3 releases supplied byte-identical feature dictionaries. The frozen January UNSW model and benign-only UNSW threshold were applied to a 0.25% Bernoulli sample of TON_IoT (seed 17, 68,578 flows). Before scoring, all 27,520,260 target data rows passed width, timestamp-order and binary/family-label consistency checks. Target AUROC was 0.32005 and AP was 0.31365 at attack prevalence 39.05%. At the frozen source threshold, target benign FPR was 65.99% and attack recall was 24.43%. The corresponding same-release February figures were AUROC 0.95284, FPR 1.85%, and recall 76.19%. No target-side score orientation or threshold was fitted. Target sampling preserved row multiplicity. We report one directional binary transfer without independent target capture groups or withheld-family rejection.

### Exploratory TON_IoT-to-UNSW transfer

We trained the same five-feature logistic regression on 82,510 sampled TON_IoT flows from 23–25 April 2019 UTC, calibrated on 10,697 benign flows from 26 April, and withheld 53 flows crossing the role boundaries before sampling. The realized benign calibration rate was 0.963%. On the 27–29 April within-release test (30,745 sampled flows), AUROC was 0.88631. The source-frozen threshold yielded 2.23% benign FPR and 12.41% attack recall. On the UNSW target sample (70,939 flows, seed 17), AUROC was 0.20119 and AP 0.03176 at 5.33% attack prevalence. The frozen threshold yielded 66.15% benign FPR and 15.04% attack recall. Both transfer directions showed AUROC below 0.5 and extensive false alerts. The two directions have different source time blocks, source sample sizes and deduplication policies. They are directional exploratory stress tests with row-level sampling and no confirmed independent capture groups.

### Matched deduplication and sampling across directions

We removed repeated complete CSV lines within each release using 128-bit BLAKE2b fingerprints before sampling, retaining the first occurrence and ignoring line endings. There were 14,815 excess records in UNSW and 1,816,137 in TON_IoT. Each direction used 50,000 training flows, 1,500 benign source calibration flows and 60,000 external test flows for each of seeds 17, 31 and 73. The five features and source-only 1% calibration rule were shared. Mean external AUROC was 0.34356 (range 0.33771–0.34778) for UNSW-to-TON and 0.18124 (0.16848–0.19783) for TON-to-UNSW. Mean external FPR and attack recall were respectively 61.71% and 22.32% for UNSW-to-TON, and 60.70% and 11.99% for TON-to-UNSW. The observed directions and seeds share benchmark contexts; their ranges describe sampling sensitivity. The full comparison includes source test results, attack prevalence and average precision. [Matched-transfer table](matched_transfer_table.md)

The publisher describes retaining original timestamps and merging multiple capture exports into release CSVs. Neither distributed archive includes a per-flow capture or event identifier. After deduplication and exclusion of flows crossing temporal role boundaries, training and local test contained 38 shared endpoint addresses in UNSW and 889 in TON_IoT. The temporal blocks are therefore not endpoint-disjoint. Endpoint overlap is observable, while physical-device, capture and campaign independence remain unverified. Complete-line deduplication retains near-duplicates and records that differ in label. [NetFlow v3 conversion methodology](https://arxiv.org/html/2503.04404v3#S4.SS2)

At the frozen source threshold, mean destination alert precision was
20.30% for UNSW-to-TON and 1.10% for TON-to-UNSW. The sampled target
panels produced 454 and 581 alerts per 1,000 flows, respectively. These
rates summarize sampling seeds equally and reflect the different attack
prevalences of the two panels. They quantify alert burden in the benchmark.

![Stacked bars comparing 454 alerts per 1,000 flows for UNSW-to-TON with 581 for TON-to-UNSW. False alerts dominate both bars.](figures/alert_burden.svg)

*Figure 1. Destination alert burden in matched binary transfer. Stacked
segments show mean attack and false alerts per 1,000 destination flows
at the frozen source threshold. Whiskers show the observed minimum and
maximum total alert rate across three sampling seeds. Precision labels
average seed-level precision. The sampled target prevalences differ.*

As a prevalence sensitivity analysis, we held target recall and benign FPR
fixed per seed and reweighted the two class proportions. At a hypothetical
1% attack prevalence, UNSW-to-TON yielded 613.14 alerts per 1,000 flows at
0.36% precision, and TON-to-UNSW yielded 602.12 at 0.20%. The ordering of
total alert volume reversed relative to the sampled panels, while both
directions retained a high alert burden. This calculation models class
proportions alone and assumes unchanged conditional error rates.
[Common-prevalence sensitivity table](matched_transfer_table.md#alert-burden-at-common-hypothetical-prevalences)

![Two panels comparing alert volume and alert precision at 1%, 5%, and 10% hypothetical attack prevalence in both transfer directions.](figures/alert_burden_common_prevalence.svg)

*Figure 2. Destination alert burden and precision at common hypothetical
attack prevalences. The left panel shows total alerts per 1,000 flows.
The right panel shows the percentage of alerts attributed to attack flows.
Each point averages three seeds at the frozen source threshold after
reweighting the destination class proportions.*

At 1% hypothetical attack prevalence, a precision of 25% would require
benign FPR at or below 0.676% for UNSW-to-TON and 0.363% for TON-to-UNSW
if their observed destination recall were maintained. These conditional
limits quantify the gap from the observed FPR above 60% in both directions.
A threshold change could alter recall as well as FPR. The 25% value is
illustrative and does not specify a deployment acceptance target.
[Conditional FPR limits](matched_transfer_table.md#benign-fpr-limits-for-illustrative-precision-targets)

We also computed a uniform-selection reference with the same number of
destination alerts in each seed. Its expected precision was the sampled
attack prevalence, and its expected recall was the alerted fraction of all
flows. The transferred model recovered 22.32% and 11.99% of attacks in
the two directions, compared with expected recalls of 45.43% and 58.10%
for uniform selection. The reference uses the model's observed alert
volume for evaluation and provides an equal-volume comparison on each
target panel. As an internal control, we applied the same reference to
the chronological source test panels. Mean per-seed precision ratios
relative to uniform selection were 9.043 for UNSW and 1.109 for TON_IoT.
For external transfer the ratios fell below one in both directions
(0.491 and 0.206, respectively). This contrast describes the evaluated
panels at their frozen thresholds; their class proportions and traffic
contexts differ.
[Uniform selection reference](matched_transfer_table.md#uniform-alerts-at-the-same-alert-volume)

![Precision relative to equal-volume random selection drops from 9.043 to 0.491 for UNSW-to-TON and from 1.109 to 0.206 for TON-to-UNSW.](figures/uniform_alert_comparison.svg)

*Figure 3. Model precision relative to expected precision from uniform
selection at the same alert count. Each point is the mean of three
seed-level ratios. The dashed line marks parity with the random reference.
The horizontal axis is logarithmic. Each reference uses its own test panel.*

### Single-feature removal under matched transfer

For each direction and seed, we refitted and recalibrated five leave-one-feature-out models using the same rows as the full-feature baseline. All 30 ablations and six baseline reruns yielded external AUROC below 0.5. Removing duration in TON-to-UNSW improved mean AUROC from 0.18124 to 0.29422 and reduced mean benign FPR from 60.70% to 47.26%. In UNSW-to-TON, the same removal reduced AUROC from 0.34356 to 0.28442 while increasing recall at the calibrated threshold from 22.32% to 45.30% at 59.10% benign FPR. Removing OUT_BYTES yielded the highest observed ablation mean AUROC in UNSW-to-TON (0.37340). Across all three paired UNSW-to-TON seeds, removing OUT_BYTES improved AUROC by 2.60 to 3.47 percentage points and lowered benign FPR by 2.50 to 7.70 points. In the reverse direction, removing OUT_BYTES raised benign FPR by 9.11 to 11.90 points. These retrospective sensitivity checks characterize the tested feature subsets. [Full paired ablation results](transfer_ablation_table.md) No ablation was selected for deployment from target metrics.

In each direction, one feature removal improved both destination AUROC
and benign FPR in all three seeds. These removals were OUT_BYTES for
UNSW-to-TON and flow duration for TON-to-UNSW. The six full-feature
reruns reproduced the original destination metrics exactly, with a
maximum absolute threshold difference of 5.21 × 10⁻¹³. This verification
covers the archived destination outputs.

### Exploratory strict unknown-family transfer

We withheld DoS or Backdoor by shared publisher label and trained a logistic model on benign flows and the remaining source attacks pooled. The target panel retained benign traffic and the two shared labels; other target labels were excluded from this analysis. The known-attack alert gate used a nominal 0.5% benign source budget. Maximum-softmax uncertainty supplied an explicit UNKNOWN decision and used the residual budget up to 1% total benign source alerts. Thresholds used only the separate benign source time block.

Across three seeds, strict UNKNOWN recall in UNSW-to-TON was 1.01% for DoS and 95.45% for Backdoor, with corresponding total target benign FPRs of 61.87% and 61.69%. The UNKNOWN-only benign FPR for the latter was 58.55%. In TON-to-UNSW, strict recall was 6.55% for DoS and 11.64% for Backdoor, with total benign FPRs of 60.58% and 53.59%. All 12 source calibration runs respected the nominal total benign FPR budget. These publisher-name mappings remain provisional, and temporal blocks do not establish independent capture or event groups. The original ground-truth/event files were not acquired, so this pilot does not test the primary group-aware hypothesis. The conditions for establishing independent benign and attack groups are recorded in the [confirmatory protocol](../docs/protocol.md#confirmatory-group-eligibility).

### Benign-distance novelty comparator

We replaced maximum-softmax uncertainty with squared Mahalanobis distance in log-transformed feature space, using Ledoit–Wolf covariance shrinkage fitted only to benign source training flows. The known-attack gate, samples and source budget were shared with the 12 strict-UNKNOWN runs. Under TON-to-UNSW transfer, distance increased strict recall from 6.55% to 62.12% for DoS and from 11.64% to 67.17% for Backdoor, while UNKNOWN-only benign FPR reached 73.94% and 73.65%. In UNSW-to-TON, the distance score increased strict DoS recall to 34.29% and reduced Backdoor recall to 0.15%. For Backdoor in UNSW-to-TON, any-alert recall remained near 95.6% with both scores while strict UNKNOWN recall fell from 95.45% to 0.15%. Across the three samples, the distance method produced 630 known-attack alert appearances for held-out Backdoor flows, compared with zero for maximum-softmax uncertainty. These counts can include repeated underlying flows. In the reverse direction, distance increased total benign false-alert rates by 13.39 percentage points for DoS and 20.10 for Backdoor. Any-alert recall therefore obscures differences in the outcome assigned to held-out families, and improved strict recall can carry a higher benign alert burden. This is an exploratory score comparison under two benchmark shifts, without independent event-group validation. [Strict UNKNOWN results by direction, family and scoring method](strict_unknown_table.md)

Across the eligible target samples, the held-out family prevalence ranged
from 0.21% to 1.29% across direction-family means. We report prevalence as
the constant-score AP baseline for each target panel. For TON-to-UNSW
Backdoor, MSP reached mean AUROC 0.75521, while mean AP was 0.00616
against a prevalence baseline of 0.00207. This ranking result should be
read alongside the frozen-threshold outcomes and the high total benign
false-alert rate. AP comparisons across panels must account for the
different positive-class fractions.

![Grouped bars comparing strict UNKNOWN recall, UNKNOWN-only false alerts and total false alerts for MSP and benign distance across both transfer directions and held-out families.](figures/strict_unknown_tradeoff.svg)

*Figure 4. Paired novelty scoring under cross-dataset transfer. Recall is
the proportion of held-out family flows explicitly labeled UNKNOWN.
Both false-positive rates use benign destination flows as their
denominator. Total FPR includes UNKNOWN and known-attack alerts.
Bars average three seeds and whiskers show the observed minimum and
maximum across those seeds. The whiskers describe sampling sensitivity.*

Within each direction and family, the sign of the paired difference
between distance and MSP was consistent across the three seeds for
strict recall, UNKNOWN-only benign FPR and total benign FPR. In
TON-to-UNSW, strict recall gains ranged from 53.42 to 59.17 percentage
points for DoS and 46.43 to 61.16 for Backdoor. Total benign FPR
increased by 4.54 to 18.28 and 18.75 to 21.23 points, respectively.
These ranges describe sampling sensitivity within the evaluated
releases. [Paired seed differences](strict_unknown_table.md#paired-differences-across-sampling-seeds)

![Paired differences between benign distance and MSP in explicit UNKNOWN recall and both benign false-positive rates, by transfer direction and held-out family.](figures/strict_unknown_paired.svg)

*Figure 5. Paired differences in percentage points, computed as benign
distance minus MSP within each seed. Points mark the mean. Whiskers
mark the observed minimum and maximum across seeds 17, 31 and 73.
The dashed line marks no difference. Recall uses held-out family flows,
and both false-positive rates use benign destination flows.*

At the evaluated thresholds, distance improved strict DoS recall and
reduced total benign FPR in all three UNSW-to-TON seeds. UNKNOWN-only
benign FPR nevertheless increased in each of those seeds. For Backdoor
in the same direction, MSP improved strict recall and reduced
UNKNOWN-only benign FPR in all seeds, while distance had lower total
benign FPR. In TON-to-UNSW, both families showed a recall versus FPR
trade-off under either false-alert definition.
[Joint recall and false-alert comparison](strict_unknown_table.md#joint-recall-and-false-alert-comparison)

The final alert categories are mutually exclusive because UNKNOWN takes
precedence over the known-attack gate. Subtracting UNKNOWN-only benign
FPR from total benign FPR therefore recovers false alerts assigned to the
known-attack category. In TON-to-UNSW, this rate fell from 54.77% to 0.03%
for DoS and from 52.05% to 0.03% for Backdoor under the distance score.
At the same time, UNKNOWN-only benign FPR rose by 68.13 and 72.11
percentage points, respectively. These aggregate changes quantify a
redistribution of alert load between categories. A paired replay resolves which decisions changed within each sampled panel.
[Known-attack false-alert rates](strict_unknown_table.md#benign-flows-routed-to-the-known-attack-alert-category)

![Stacked bars separating false UNKNOWN and known-attack alerts per 1,000 benign destination flows for both scores, families and directions.](figures/strict_unknown_benign_routing.svg)

*Figure 6. False alerts by final decision category per 1,000 benign
destination flows. Bar segments average seed-level rates and sum to total
benign FPR on this scale. Labels show rounded totals. Each panel refers
to the corresponding held-out family experiment.*

### Paired decisions on the same destination flows

We reran both scores on the same ordered destination samples and
aggregated the paired outcomes separately for benign and held-out flows.
All 24 score records matched the archived metrics within the replay
tolerance, and decision-matrix margins matched the archived alert rates.
In TON-to-UNSW, 54.74% of benign DoS-panel flows and 52.01% of benign
Backdoor-panel flows moved from known-attack alert to UNKNOWN. In
addition, 18.77% and 21.15%, respectively, moved from no alert to an
alert. For the held-out Backdoor cohort in UNSW-to-TON, 95.45% moved
from UNKNOWN to known-attack alert. These are averages of seed-level
rates using the entire named cohort as the denominator.
[Paired decision transition table](strict_unknown_transitions.md)

![Eight transition matrices for benign and held-out destination flows comparing MSP and benign-distance decisions.](figures/strict_unknown_transitions.svg)

*Figure 7. MSP decisions are rows and benign-distance decisions are
columns. The upper panels show benign flows and the lower panels show
held-out family flows. Each cell is averaged across three seeds after
normalizing by the entire cohort in each seed. Diagonal cells represent
agreement. All panels use a common color scale.*

The paired decisions also identify errors shared by both scores. In the
two UNSW-to-TON panels, both scores alerted on approximately 60% of
benign flows. In TON-to-UNSW, shared benign alert rates were 55.20%
for the DoS panel and 52.54% for the Backdoor panel. For held-out DoS
in UNSW-to-TON, 64.99% of flows received an outcome other than UNKNOWN
under both scores. The overlap shows how often switching scores leaves
the evaluated error intact.
[Shared and method-specific failures](strict_unknown_transitions.md#shared-and-method-specific-failures)

As an exploratory combination of frozen decisions, we required both
scores to alert (agreement) or allowed either score to alert (union).
The same rule combined the explicit UNKNOWN decisions. Agreement
yielded 0.00% to 10.74% strict recall and 52.54% to 60.40% benign FPR
across the four direction-family means. Union yielded 35.01% to 95.60%
strict recall and 62.30% to 79.35% benign FPR. These results characterize
two fixed decision rules on the sampled panels. Neither score was refitted
and no threshold was selected on destination data.
[Agreement and union results](strict_unknown_transitions.md#agreement-and-union-of-fixed-decisions)

![Strict UNKNOWN recall and total benign false-positive rate for MSP, benign distance, agreement and union in four transfer panels.](figures/strict_unknown_combinations.svg)

*Figure 8. Operating points for the individual scores and their fixed
decision combinations. Each point averages three seeds on the same
destination samples. The horizontal axis measures alerts among benign
flows and the vertical axis measures explicit UNKNOWN decisions among
held-out family flows.*

### Feature-removal sensitivity across directions

![Paired changes in destination AUROC and benign false-positive rate after removing each feature.](figures/transfer_ablation.svg)

*Figure 9. Destination changes after removing one feature and refitting
and recalibrating on source data. Points show the mean difference
relative to the full-feature model. Whiskers show the observed minimum
and maximum over three paired seeds. Both panels report percentage
points, with zero indicating parity with the full-feature model.*

### Same-host replay checks

We reran the UNSW temporal logistic pilot with exact-row deduplication and source calibration on Python 3.12.0, using the observed package versions recorded in [the replay requirements](requirements-replay.txt). Nine saved result fields matched the reference, including sample sizes and confusion counts, AUROC, average precision, Brier score, ECE and the source calibration result. Floating-point comparisons used an absolute tolerance of 10^-12 for scalar metrics. The replay used the original local release and an isolated output directory. We also reran matched binary transfer from the full local CSVs in both directions for all three seeds. The six records matched the frozen audit counts, confusion matrices and metrics at the same tolerance. The rerun emitted an additional null omitted-feature field for each full-feature baseline. We reran both strict UNKNOWN scores from the full local CSVs. All 24 records reproduced their audit counts, thresholds and metrics at the same tolerance. The MSP rerun added the novelty score name, which was implicit in its reference file. Rendering the fresh aggregates reproduced the strict UNKNOWN table exactly. The transfer checks used the existing host environment. We separately installed the pinned wheels in a new Python 3.12.0 virtual environment on the same host, verified dependency consistency, and replayed the deduplicated UNSW temporal pilot. All 22 shared substantive fields matched at the same tolerance. The current script uses a general scope label and records the source separately. In that fresh environment we also reran all six binary transfer and all 24 strict UNKNOWN records. They matched the frozen aggregates at the same tolerance after the metadata differences described above were accounted for, and both Markdown tables matched exactly. A same-host replay of all 30 single-feature removals and six full-feature runs from the complete local releases reproduced the saved aggregate exactly, including floating-point values. The regenerated ablation table matched line for line and Figure 9 matched byte for byte. Independent replication and capture-group validation remain outstanding. See the [transfer reproduction procedure](reproduction.md).

## Discussion
The frozen source thresholds produced substantially more benign alerts
on the destination releases than the source calibration budget allowed.
At the observed alert counts, the transferred classifiers also recovered
fewer attacks than expected from uniform selection on each destination
panel. The paired open-set analysis shows that switching novelty scores
changes both the number of alerts and their assignment to UNKNOWN or
known attack. Agreement between scores retained a high shared benign
alert rate in all four direction-family comparisons.

The planned worst-group threshold is at least as conservative as its
individual group constraints on fixed scores. Measuring its effect
relative to pooled conservative controls requires eligible independent
capture groups. Table entries and seed ranges in this study describe
performance on the available benchmark panels.

### Research question coverage

| Question | Results available | Open evaluation |
| --- | --- | --- |
| RQ1. Unseen-family detection | [Temporal family holdouts](#all-nine-temporal-family-holdouts) and explicit UNKNOWN outcomes for two publisher labels | Deep-model and independent capture-group comparisons |
| RQ2. Cross-dataset shift | [Matched transfer](matched_transfer_table.md) in both directions | External replication and additional environments |
| RQ3. Open-set and anomaly scoring | [MSP and benign distance](strict_unknown_table.md) at frozen source thresholds | Broader anomaly baselines and confirmatory evaluation |
| RQ4. Explanation reliability | Feature-removal sensitivity under transfer | Direct evaluation of explanation stability and faithfulness |
| RQ5. Confidence calibration | [Temporal Brier and ECE](#sensitivity-to-row-sampling) and source alert threshold transfer | Probability reliability under cross-dataset shift |
| RQ6. Operational trade-offs | [Alert volume and precision](matched_transfer_table.md) across the studied panels | Comparative latency, resource use and analyst workload |
| RQ7. Decision combinations | [Agreement and union of frozen decisions](strict_unknown_transitions.md#agreement-and-union-of-fixed-decisions) | Trained hybrid comparisons on independent groups |

## Threats to Validity
Collection practice, grouping, ground-truth rules, overlapping traffic and exporter differences can affect the estimates. Restrict conclusions to independently audited folds and avoid treating seeds as independent replications.

## Limitations
Held-out benchmark attack families are a retrospective proxy for novelty. Group-wise source constraints provide no general guarantee for target populations.

## Conclusion
In both transfer directions, a source-calibrated 1% benign alert budget
was followed by a destination benign false-alert rate above 60% in the
matched binary experiments. Under joint domain and held-out family shift,
explicit UNKNOWN recall depended on the scoring rule, family and direction.
The paired results show how much of the alert burden the two scores share
and how changing the score redistributes alerts. The primary comparison
of pooled and worst-group calibration remains open pending capture
provenance and independent group support.

## References
See [BibTeX](references.bib) and the [structured review](../docs/literature_review.md).
