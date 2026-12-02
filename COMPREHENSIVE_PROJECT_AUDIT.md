# SENTINELAI repository audit

Audit date 2026-12-02. Inspected clean checkout at `78155ec`. No applicable AGENTS.md was found in the repository or its workspace ancestors. CONTRIBUTING.md requires data-free checks and keeps datasets, private manifests, predictions and checkpoints outside Git. No Git remote was listed.

## Inventory and evidence conventions

**Observed by inspection.** The checkout had 28 tracked files. README.md, PROJECT_STATUS.md, data/README.md, results/README.md and docs/{feasibility,literature_review,protocol,roadmap}.md describe the work. paper/manuscript.md and paper/references.bib contain the draft and bibliographic record. Four scripts under scripts/ run and aggregate research. src/unseen_ids/ contains provenance, schema, split validation, calibration and paired evaluation. Four unittest files cover local contracts. pyproject.toml defines a standard-library package and CLI; .github/workflows/contracts.yml defines data-free Python 3.12 checks. No notebooks, checked-in experiment configuration directory, trained model bundle, frontend, API, database or production deployment were found. No documentation or notebook execution was needed.

**Observed by inspection.** Local ignored data/manifests/ contains release hashes and an UNSW schema report. data/raw/uq-nf-{unsw-nb15,ton-iot}-v3/ contains the original archives, extracted NetFlow CSVs, feature dictionaries and BagIt metadata. runs/ contains 42 JSON outputs, including seed-specific outputs. results/README.md is an index placeholder. This audit inspected release inventory, aggregate evidence, script and test entry points; it did not disclose raw records, re-extract archives, review every byte semantically or repeat full model fits. Original event files and CICIoT2023 artifacts are not available in the audited project tree, so capture joins and a third dataset were unverified. No operational telemetry, cloud environment or credentials were used.

Each finding below is marked **Reproduced in this audit**, **Recorded in the repository**, **Observed by inspection**, or **Inferred or unverified**. Run paths are local and ignored, so a Git checkout alone cannot open them.

## Research question and the meaning of unseen

**Observed by inspection.** docs/protocol.md and paper/manuscript.md propose testing whether source worst-group benign thresholding reduces mean target benign alert FPR by at least 0.5 percentage points relative to pooled thresholding, with strict unknown recall loss no greater than 5 points, at a nominal 1% source benign total-alert budget. Proposed contributions include audited directional and family-shift comparisons, a paired group-calibration protocol, and exploratory explanation stability. docs/literature_review.md makes novelty provisional. The worst-group threshold is mechanically conservative on identical scores; relative recall, alert burden and conservative pooled controls determine practical value. No confirmatory result or validated novel detector is established.

| Meaning of unseen | Actual boundary and interpretation |
|---|---|
| Temporal | `scripts/temporal_pilot.py:run` and `scripts/matched_transfer.py:load` put later source traffic in an evaluation role, cutting flows that straddle source role boundaries. UNSW fits before 2015-01-23 UTC, benign calibration follows until 2015-02-01, and February is test in the calibrated version. TON fits before 2019-04-26, calibrates on benign April 26, and tests locally from April 27. Windows may reuse endpoints and campaigns. |
| Withheld publisher family | `temporal_pilot.py:run` excludes one family from source training/calibration before fitting. Known and withheld attacks appear in later UNSW test data. Binary alert recall on withheld attacks measures firing of an attack alert. It does not measure explicit UNKNOWN rejection. Exploits was chosen first after examining prior errors; later sweeps covered nine labels. |
| Unseen domain | Matched binary transfer fits source model and scaler and freezes a source-benign threshold before destination scoring; the external target sample comes from the other full release. No family is necessarily withheld. |
| Joint shift and strict UNKNOWN | `strict_unknown_transfer.py:run_fold` withholds DoS or Backdoor by label from source fitting, pools other source attacks, uses benign source calibration only, and scores a target panel of benign plus those two labels. UNKNOWN requires the novelty gate to fire. The test approximates unseen family plus benchmark shift. Semantic equivalence by name has not been verified and other target labels are excluded. |
| Confirmatory group/domain shift | docs/protocol.md calls for audited independent capture/event groups, separate selection and probability/alert-calibration roles, target isolation and confirmed labels. Local typed split/calibration utilities exist, but the experiment scripts use temporal exploratory roles and do not call the group validators or paired calibration utilities. |

**Observed by inspection.** README.md, results/README.md and the manuscript abstract still describe results as pending. The manuscript Results section and PROJECT_STATUS.md record actual exploratory outcomes. The planned MLP, energy score, temperature scaling, group comparison and explanation checks differ from the implemented logistic baseline and its uncertainty/distance comparators. No live zero-day or unseen-entity generalization claim follows.

## Pipeline and recorded results

**Observed by inspection.** `provenance.py` records SHA-256, path, size, version/date and detects partial files. `schema.py` checks CSV width, header, empty-cell counts and optional expected rows. The two UQ NF v3 derivatives have 2,365,424 and 27,520,260 flows respectively. Refer to `data/manifests/uq-nf-unsw-nb15-v3.json`, `data/manifests/uq-nf-ton-iot-v3.json` and PROJECT_STATUS.md, “TON_IoT acquisition verified.” These differ from the original UNSW releases and CICIoT2023.

**Observed by inspection.** `scripts/temporal_pilot.py` selects inbound/outbound bytes and packets plus duration; it uses log1p and fits StandardScaler and logistic regression only on source training. It compares a fixed 0.5 threshold with a strict greater-than score order statistic at a nominal 1% benign source alert budget. In matched transfer, `load` deduplicates complete lines via BLAKE2b-128 before sampling, then chooses matched source training (50,000), benign calibration (1,500) and external test (60,000). Seeds are 17, 31 and 73. The strict UNKNOWN script uses a nominal 0.5% known-alert allowance, then assigns residual budget to rejection using 1 minus maximum probability or squared Mahalanobis distance with Ledoit–Wolf fitted on source benign training. The gates are evaluated separately and as a union; rejection takes precedence in the three-way output. Earlier one-seed transfer runs used different sampling and deduplication policies.

| Recorded in the repository | Result and protocol |
|---|---|
| `runs/uq-temporal-pilot-probability-reliability.json`; manuscript Results | Brier 0.04358 and binary ECE 0.04460 (15 bins) on 61,231 February rows. These are measurements of raw model probabilities; alert threshold fitting is separate. |
| `runs/uq-temporal-family-holdouts-multiseed.json`; manuscript “Sensitivity to row sampling” | 27 binary family/seed runs. Mean macro held-out-family recall 29.15% fixed and 73.39% source-calibrated. February benign FPR 1.65–1.90% under source calibration. |
| `runs/uq-matched-transfer.json`; manuscript “Matched deduplication” | Mean target AUROC 0.34356 / 0.18124, total benign FPR 61.71% / 60.70%, attack recall 22.32% / 11.99%, UNSW→TON and reverse respectively. These are three seeds on the same pair of domains. |
| `runs/uq-matched-transfer-ablation.json` | All 30 leave-one-feature-out runs and six controls had target AUROC below 0.5. Removing duration changes performance differently by direction. |
| `runs/uq-strict-unknown-transfer.json`, `runs/uq-strict-unknown-transfer-benign-distance.json` | 12 runs per novelty score. MSP strict Backdoor recall 95.45% UNSW→TON accompanied by 58.55% benign UNKNOWN FPR. Distance increases TON→UNSW recall for both tested labels with benign UNKNOWN FPR over 73%. See the manuscript's two open-set subsections. |

Saved outputs additionally include ROC-AUC, average precision, threshold confusion counts, false alerts, recall, and per-family counts where applicable. Independent cluster intervals, operational latency, analyst precision, attribution stability and the full protocol metric grid are pending.

## Verification and reproducibility

**Reproduced in this audit.** Windows Python 3.12.0. With `$env:PYTHONPATH='src'` and `$env:PYTHONDONTWRITEBYTECODE='1'`, `py -3.12 -B -m unittest discover -s tests -v` passed 17 tests. `py -3.12 -B scripts/summarize_family_holdouts.py runs runs/seed-31 runs/seed-73` re-aggregated 27 saved results to 0.291541 and 0.733924 macro means. This recomputed aggregates from JSON and did not retrain. `git check-ignore data/manifests/uq-nf-ton-iot-v3.json runs/uq-matched-transfer.json` confirmed both exclusions. Both release manifests verified eight locally inventoried assets each using the commands below.

```powershell
$env:PYTHONPATH='src'
py -3.12 -B -m unseen_ids.provenance verify data/raw/uq-nf-unsw-nb15-v3 data/manifests/uq-nf-unsw-nb15-v3.json
py -3.12 -B -m unseen_ids.provenance verify data/raw/uq-nf-ton-iot-v3 data/manifests/uq-nf-ton-iot-v3.json
```

**Observed by inspection.** .venv had NumPy 2.5.5, scikit-learn 1.7.2, SciPy 1.18.1, joblib 1.6.0, threadpoolctl 3.8.0 and cloudpickle 3.1.3. pyproject.toml intentionally declares no model dependencies. The observed environment is not a lockfile. Local matrices can be replayed using the exact licensed CSV bytes, versioned scripts and fresh output paths. For example, with `$u` and `$t` set to the NF-UNSW-NB15-v3.csv and NF-ToN-IoT-v3.csv under their documented extracted data directories, and `$scratch` a new temporary directory:

```powershell
.venv\Scripts\python.exe -B scripts/matched_transfer.py $u $t (Join-Path $scratch 'matched.json')
.venv\Scripts\python.exe -B scripts/matched_transfer.py $u $t (Join-Path $scratch 'ablation.json') --ablate-one
.venv\Scripts\python.exe -B scripts/strict_unknown_transfer.py $u $t (Join-Path $scratch 'msp.json') --score msp
.venv\Scripts\python.exe -B scripts/strict_unknown_transfer.py $u $t (Join-Path $scratch 'distance.json') --score distance
.venv\Scripts\python.exe -B scripts/temporal_pilot.py $u (Join-Path $scratch 'heldout.json') --deduplicate --source-calibration --hold-out-family Exploits --seed 17
```

**Inferred or unverified.** Exact fresh-checkout numerical reproduction is unverified. A clean replay needs access under publisher terms, matching asset digests/row order, a locked model environment and revision per historical result. Run full scans only with approved resource budget and new output directories; scripts use write_text and can overwrite an existing destination. No model fits were rerun in this audit because bounded contract, hash and aggregate checks establish the audit minimum and full replays scan both large releases. No existing notebook, deployment or CI execution was available locally or authorized remotely. Group confirmation is blocked by original event/capture lineage and benign acquisition metadata. Next check is to acquire authorized originals, perform an independently audited flow/event join with coverage and ambiguities, and independently establish benign block provenance.

## Ranked findings

| Impact | Finding, evidence and next verification |
|---|---|
| Critical | **Recorded.** Severe cross-domain ranking and alert failure even with matched budgets and duplicate removal. Use a fresh operational validation gate, no historical operating threshold. See matched transfer results above. |
| Critical | **Observed and unverified.** Release CSVs lack per-flow capture/event identifiers. Recorded train/test endpoint overlaps are 38 in UNSW and 889 in TON. IP is a proxy for an endpoint and cannot establish device identity. Temporal ordering and distinct release timestamps do not prove session/campaign independence. Verify event matching with time units, tuple direction and ambiguity counts, and establish separate benign acquisition groups before group inference. |
| High | **Observed.** Whole-line duplicate keys include timestamps and labels, preserving label conflicts and near duplicates. Temporal pilot hashes parsed rows and can sample before retaining first occurrences, while matched loader hashes raw lines before sampling. No all-role near-duplicate clusters or campaign co-location. Audit label-blind identities and quarantine disagreements; preserve historical behavior in an immutable replay. |
| High | **Observed.** Fixed five-feature allowlist excludes explicit addresses/ports/timestamps, but directionality, exporter semantics, class-dependent collection and flow effects can proxy environment or labels. Byte-identical dictionaries support comparison and do not establish equal measurement or family semantics. Compare field units, exporters, missingness and matched benign profiles. |
| High | **Observed.** Historical pilots fit scaling and thresholds at source; inspected paths show no target threshold fit. Repeated target diagnostics, post hoc family choice and ablations make this pair exploratory for future selection. Reserve a fresh blind target and freeze threshold, sign, score and feature tier beforehand. Bernoulli and capped sampling alter class and group support; report denominators and natural-prevalence sensitivity. |
| High | **Observed.** Group calibrator and validator are disconnected from scripts. Validator trusts externally supplied assignments including group and duplicate IDs, permits source TEST rows alongside target TEST, and does not check chronology or group support. Calibrator trusts that inputs are source benign, and requires supplied group support. Separate authentic manifest construction from these checks and test complete roles and fixed-gate infeasibility. |
| Medium | **Observed.** Scripts duplicate threshold and logistic logic, use hard-coded releases/roles and have inconsistent run provenance. Matched reader splits bytes by comma and uses a set growing with release size, suitable only after release-specific validation. There is no packaged typed production interface, artifact registry, performance benchmark or full report provenance. Add robust parsing, versioned manifests and repeatable run envelopes in an approved phase. |
| Medium | **Observed.** Documentation is stale in several locations, CI covers data-free contracts only, and there is no product threat model or access-control evidence. Preserve documents here and reconcile status under an approved follow-up. |

Reuse dispositions are in [Research-to-product mapping](RESEARCH_TO_PRODUCT_MAPPING.md). Product acceptance and operational evidence are defined in [Product requirements](SENTINELAI_PRODUCT_REQUIREMENTS.md).
