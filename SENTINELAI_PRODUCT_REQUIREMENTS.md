# SENTINELAI product requirements

## Scope and users

SENTINELAI assists authorized analysts with passive detection and evidence review. A collector service submits only to assigned sources. A read-only reviewer can inspect permitted cases. Analysts triage and annotate. An authorized incident reviewer may confirm an incident. Administrators manage roles, source configuration and version approvals. Auditors read scoped audit history. Administrative permissions alone do not authorize incident confirmation.

The first pilot is single-organization, single-site, and based on bounded file or batch replay of authorized NetFlow/IPFIX exports from one lab or monitored segment. Start with one documented exporter, metadata only, and the five flow statistics used in the research. The workflow is submission → schema/authorization validation → normalization → versioned feature computation → optional scoring and queued detection → evidence review → analyst disposition → audit and replay. Flow summaries match the closest available feature contract and avoid payload ingestion. Compatibility with the selected exporter must still be shown.

The strongest reusable model *design* is standardized log1p logistic regression, with source-fit preprocessing and a benign-calibrated alert threshold. No historical model or threshold passes a deployment gate. Before a model is approved, demonstrate the full workflow using labeled synthetic fixtures or authorized offline replay with deterministic rules and clearly marked test alerts. Keep synthetic records/results physically or logically isolated and visually labeled; disable any pilot alert routing to real response systems. After the statistical and operational gates pass, use shadow mode before analyst-facing operational alerts. No automated blocking, containment or offensive action.

## Decision vocabulary

| Platform result | Meaning |
|---|---|
| Known-threat candidate | A validated detector or evidence rule matched a known behavior category, accompanied by basis and uncertainty. |
| Unseen-pattern candidate | A versioned rejection rule flags a pattern outside the detector's accepted classes. A research withheld family is defined by a frozen label and split manifest. Live input generally has no such ground truth and should be displayed as a candidate. |
| Suspicious anomaly | A detector flagged a deviation against its reference population. May coexist with other score signals. |
| Benign unusual behavior | An analyst-reviewed benign deviation with supporting evidence. The detector may flag unusual behavior, but the analyst records this disposition. |
| Insufficient evidence | Required fields, compatible model, context or lineage are missing; route to quality review or abstain and record the reason. |
| No finding | Pipeline ran and produced no alert. It makes no claim that traffic was benign. |

Record detector decision, scores, uncertainty and evidence independently of mutable case status. Dispositions include pending, escalated, benign unusual, false positive, insufficient evidence, and confirmed incident. Confirmation requires an authorized reviewer, rationale and cited evidence. Every correction appends a transition with actor and time. Future AI summaries must cite accessible stored evidence handles per material claim, distinguish observations from inferences, and abstain on missing evidence. User-facing text cannot change the detector output or confirm incidents.

## Pilot acceptance gates

These are proposed targets to approve with the data owner and operational lead. Test on a protected staging environment and declared reference load of one site, 100 flows/second sustained for 30 minutes and short 2x bursts. The pre-model workflow gate applies to synthetic and authorized records. Detection criteria apply only to an independently labeled blind test.

| Area | Measurable proposed acceptance |
|---|---|
| Ingestion and data quality | 100% of authorized test records reconcile as accepted, duplicate or explicitly rejected/quarantined. Replaying a batch twice creates zero duplicate normalized records and zero duplicate detections for the same decision version. Malformed, expired, wrong-source and incompatible fixtures receive documented reason codes. |
| Provenance and replay | Every sampled detection resolves to authorized source, immutable input digest/record pseudonym, schema and feature versions, model/score and threshold versions, decision time and evidence. Replay 100% of a 100-case fixture and reproduce decisions within a declared numeric tolerance. |
| Evidence and explanation | Every claim in the 100-case review fixture has a resolvable scoped reference; zero unsupported facts in this fixture. Missing or expired evidence yields an explicit explanation limitation. Validate known false positives, false negatives, unknowns and input failures with analyst review. |
| Access and disposition | All deny/allow cases in an approved role × action × case-scope matrix pass through API and UI. Zero successful cross-scope reads or incident confirmations by unauthorized roles. Every authorized transition has actor, UTC timestamp, reason and evidence; concurrent updates preserve history and return a conflict or idempotent response. |
| Latency and recovery | At reference load, p95 receipt-to-detection under 5 seconds for eligible records and all accepted records accounted for after burst/drain. Demonstrate crash-after-commit redelivery without duplicate state, restore with RPO ≤15 minutes and RTO ≤4 hours. Measure occurrence-to-receipt separately. |
| Statistical activation | Proposed per approved operational slice: upper one-sided 95% cluster bound on benign total-alert FPR ≤1%, lower bound on known-attack alert recall ≥70%, lower bound on alert precision ≥50%, and alert volume within the staffing plan. Minimum group and event support pre-specified by the evaluation lead. Unknown remains shadow unless specifically approved and supported against benign unusual controls with its own recall/false-rejection gate. Insufficient support or failed gate means only the workflow may be demonstrated. |

## Separate product validation protocol

Preserve historical scripts, input digests, environments, split conventions and outputs in a benchmark record. Product validation has its own manifest and dataset. Collect authorized target-domain traffic, adjudicated events, device/site identity, exporter/version, incident timelines and labeled atypical benign periods such as maintenance, backups and onboarding. Split at the highest linked acquisition unit available, such as site/capture/campaign, grouping all same-episode duplicate clusters and excluding flows crossing a predeclared embargo. Lock an untouched later interval at a second capture/site where feasible, with access controlled by an evaluator. Freeze the cutoff only once target collection and coverage are understood, prior to examining test outcomes. If site replication is unavailable, state that scope explicitly and withhold claims of unseen sites.

Fit transforms and models on train. Select model/features using inner grouped, forward validation only. Use separate probability-calibration and benign alert-calibration roles; never tune score sign, crosswalk, threshold or operating point on the blind test. Keep capture identities and timestamps out of model features unless specifically validated. Apply label-blind exact and near-duplicate controls before splitting, group verified duplicates, and quarantine label conflicts. Confirm transfer feature units and label equivalence. If adaptation uses target data, mark it as a different arm and reserve an untouched target partition.

| Evaluation slice | Baseline and comparison | Data and reporting |
|---|---|---|
| Known attacks and atypical benign | No-alert/constant ranking control, simple approved rules, logistic, a small tree ensemble if justified | Adjudicated attack/benign events and a deliberately sampled benign unusual slice. Report natural prevalence separately. |
| Later periods and unseen entities | Frozen baseline versus approved source validation alternatives | Later complete groups and verified device/site IDs. Disjoint groups and cohort drift. Missing entity provenance makes that test unavailable. |
| Held-out families and cross-dataset shift | Same-feature logistic plus MSP and benign distance novelty arms, with pooled and conservative controls | Family verified absent from all fitting roles, shared taxonomy, known controls, separately held destination and source-only threshold. Strict UNKNOWN and any-alert recall separately. |
| Reliability and operations | Raw vs source-calibrated probabilities, fixed and capacity-aware source thresholds, profiling without changing decisions | Brier/ECE with fixed bins/counts and reliability curves, threshold sensitivity and burden, ablations of nuisance features, late/missing observations and load. |

Report precision as TP/alerts, recall as TP/all labeled positives, F1 on compatible operating points, false alert rate as FP/labeled benign, FNR as FN/labeled attack, per-class confusion and support, PR-AUC as average precision and ROC-AUC only with both classes and report prevalence. Open set uses truly eligible held-out positives for strict rejection and labeled benign for unknown false rejection. Separate flow-level and incident/case-level policies and denominators; report alerts per hour, coverage/abstention, end-to-end p50/p95 latency and peak memory. Where supported, use paired cluster bootstrap over independent held-out acquisitions for intervals and report variation over seeds descriptively. Without enough clusters, report descriptive results and collect more data. Require independent replication before broad claims. Use ablation or corrupted-input tests to gate claimed feature necessity and robustness.

## UI priorities

Pilot: overview with data freshness, ingestion and alert counts, authorized recent events/replay, detections, unknown-pattern queue, investigations and dispositions, data quality, system/job health, audit logs and restricted source/configuration. Show model performance only for evaluated releases with denominators and dates. A real streaming live-events view needs a validated streaming source. Entity relationships start with scoped observed connections and time range. Intelligence and a broad SOC dashboard follow approved evidence-backed data and workflows. See the [architecture](SENTINELAI_ARCHITECTURE.md) and [delivery gates](IMPLEMENTATION_ROADMAP.md).
