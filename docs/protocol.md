# Experimental protocol v0.1
Proposed before inspecting model outcomes.

**Primary hypothesis.** At a nominal 1% source benign total alert budget, a source worst-group calibration threshold lowers mean target benign alert FPR by at least 0.5 percentage points relative to pooled calibration while macro strict UNKNOWN recall declines by at most 5 percentage points under joint family and domain shift. Average equally over eligible directions and then families, averaging seeds within fold. These proposed margins require freezing before confirmatory analysis. Require both claims to be supported by one-sided paired intervals or report inconclusive. With inadequate independent group support, report descriptively.

Train a known-class MLP encoder and fit source-only temperature scaling. Score novelty by energy and benign-only anomaly scoring, with score fusion exploratory and selected using inner source proxy holdouts. Freeze all scores and known-attack decisions before threshold comparison. Total alert is known-attack gate OR novelty score strictly above threshold. Allocate residual false alert budget after accounting for the fixed gate. For each source benign group use the least threshold respecting that budget; take the maximum across eligible groups. Keep ties. Predeclare minimum group support (initial proposal 1,000 benign observations in each of at least three independently defined source calibration groups). Report unsupported folds and fixed-gate budget failures. Worst-group thresholding makes FPR mechanically nonincreasing for fixed scores. The scientific question is how material the reduction is, whether recall remains acceptable, and whether a conservative pooled comparator performs similarly. A source-side budget conveys no target guarantee.

| Protocol | Planned evaluation |
|---|---|
| A | Grouped closed-set on native and shared representations |
| B | Hold out one entire family from every fitted or tuned source partition; use benign and known controls in the grouped test |
| C | Open-set comparison of MSP, energy, anomaly and fusion on shared scores, folds and backbones where applicable |
| D | Directional binary transfer, then joint shift using confirmed crosswalks. Require at least two eligible directed transfers. Match feature tier and training budget in same-domain references |
| E | Forward-time splits with an embargo where metadata supports them, plus label-blind benign measurement corruption and missingness |
| F | Reduce training groups to 10%, 25%, 50%, 100% and vary training priors. Preserve natural test prevalence and show separate prevalence sensitivity |
| G | Paired ablation on calibration, score, feature tier and pooled/equal-weight/worst-group thresholds |
| H | CPU batch-one p50/p95, fixed-batch throughput, peak RSS in isolated processes, fit time and model size |

Define binary alert and strict UNKNOWN separately. A/B/D report accuracy, precision, recall, macro/weighted/per-class F1, confusion, binary AUROC, average precision, benign FPR and attack FNR. C/D/G also report unknown AUROC/AP, strict unknown recall, any-alert recall and known rejection. Calibration uses 15 equal-width reliability bins and ECE, known-only multiclass Brier and binary attack Brier where probability semantics exist, with coverage and denominators. Publish missing-class or undefined metrics as unavailable. H includes preprocessing and scoring in timing.

Use seeds 17, 31 and 73, training-only fitted preprocessing and nuisance-path exclusion, label-blind duplicate/co-location audits, explicit conflict quarantine, source training/model selection/probability calibration/alert calibration/test partitions and zero target access for primary fitting. Feature fingerprints alone are ambiguous for low-dimensional traffic. Document capture, device and chronological provenance before selecting a grouping strategy. Record per-fold support and shared split IDs. Use paired cluster bootstrap with capture/event clusters, per-direction results, and Holm adjustment for secondary model comparisons. Treat seeds as repeated runs. Prevent pseudo-replication and publish missing evaluation cells.

Study both classifier and novelty explanations using SHAP, grouped permutation and IG where applicable. Use source-only backgrounds, compare top-k overlap, rank/sign consistency and model randomization. Sample correct predictions, false positives, false negatives, unknowns, and high- and low-confidence cases under fixed rules. Explain model dependence, with no causal attribution.

For each run save resolved config, input and split hashes, code revision, seeds, environment, timing, RSS, checkpoint, private predictions, aggregate metrics and underlying plot data. Generate manuscript tables directly from verified aggregate outputs.

## Confirmatory group eligibility

The local UQ inputs support temporal partitioning and endpoint overlap
audits. Current artifact inventory contains the two NetFlow releases and
their feature dictionaries, with no companion original UNSW or TON event
and capture files under the raw-data root. Neither release provides a
per-flow capture or event identifier. Both recorded temporal splits share
endpoints across training and internal test. The status of independent
groups for the primary comparison is therefore unavailable in both
directions.

Before fitting group thresholds, freeze a release-specific crosswalk from
original capture manifests and event metadata to the NetFlow derivatives.
Record timestamp conventions, tuple direction and match tolerances. Audit
unique, ambiguous and unmatched joins by source, family and benign status.
Attack event matches alone provide no benign calibration grouping. Use
capture or independently documented collection units for benign flows,
verify disjointness and duplicate co-location across roles, and report group
support after exclusions. If these conditions cannot be established, leave
the primary comparison unestimated and retain the temporal experiments as
exploratory evidence.

### Publisher metadata acquisition order

The official UNSW-NB15 catalog identifies UNSW-NB15_GT.csv and
UNSW-NB15_LIST_EVENTS.csv. The official TON_IoT catalog identifies the
SecurityEvents_GroundTruth_datasets folder and describes timestamped
security events. Acquire and inventory those metadata assets first.
Obtain capture names, time coverage and collection-unit provenance
separately. The NetFlow v3 paper documents conversion and label assignment
but the local release CSVs lack per-flow capture identifiers.

| Candidate asset | Verification before use |
| --- | --- |
| UNSW-NB15 event and ground-truth tables | Hash original files, read field definitions and establish the timestamp convention and expected event coverage. |
| TON_IoT network ground truth | Identify the network subset, hash originals and verify how the event intervals relate to the derivative release. |
| Original capture inventory for both releases | Obtain capture boundaries and evidence that each proposed benign group represents a distinct collection unit. Where overlap or group lineage remains ambiguous, leave those folds ineligible. |

Sources [UNSW-NB15 catalog](https://research.unsw.edu.au/projects/unsw-nb15-dataset),
[TON_IoT catalog](https://research.unsw.edu.au/projects/toniot-datasets),
and [NetFlow v3 conversion methodology](https://arxiv.org/html/2503.04404v3#S4.SS2).
The source catalogs were checked on 2026-12-02. Artifact contents and join
coverage were not verified in this step.

See the [capture provenance pilot](capture_provenance.md) for the
acquisition order, local record contract and verified fallback inventory.
