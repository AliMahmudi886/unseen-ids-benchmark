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
