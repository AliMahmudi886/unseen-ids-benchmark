# Research-to-product mapping

Evidence levels, run protocols and limitations are documented in the [repository audit](COMPREHENSIVE_PROJECT_AUDIT.md). The reuse decisions below apply to behavior, interfaces or offline controls. Product approval and operational validation are separate from implementation readiness.

| Research asset and evidence | Product use and reuse decision | Conditions and claim limits |
|---|---|---|
| SHA-256 manifests and partial-file handling in src/unseen_ids/provenance.py. Both local manifests verified in this audit. | **Direct reuse offline** for release inventory and immutable replay checkpoints. **Adapt** for live acquisition lineage. | Authenticate submitter and authorization scope, commit content and metadata together, and test replace-during-read, path boundaries and retry. A digest proves byte identity relative to a manifest. Source authenticity requires additional provenance. |
| CSV shape and support checks in src/unseen_ids/schema.py and tests/test_schema.py | **Adapt** for a versioned flow adapter and ingestion quality dashboard. | Validate field types, semantics, ranges, timestamps, required fields and bounded inputs. Preserve quarantine reason counts and explicit missingness. |
| Assignment and role validation in src/unseen_ids/splits.py | **Adapt** as a research/validation gate, consuming a separately constructed authorized split manifest. | Derive capture, device and campaign provenance independently; validate time embargoes, domain-role restrictions, ambiguous mappings and label-blind duplicate clusters. Passing the existing validator only checks the assignments it receives. |
| Five shared NetFlow features and standardized logistic regression in scripts/temporal_pilot.py and scripts/matched_transfer.py | **Adapt** as a simple, inspectable baseline retrained and frozen on pilot-domain data. Historical weights and thresholds stay **research only**. | Verify exporter direction, units and feature availability. Audit conditional calibration and source-to-site shift. Six matched runs document high cross-dataset false alert burden, so the historical benchmark model is ineligible for real alerts. |
| Fixed score threshold and source-benign order statistics in temporal and strict scripts | **Adapt** decision policy into a versioned artifact with replay, healthy-domain checks and an explicit alert budget. | Require independent calibration episodes and a blind target. Separate reliability calibration from operating threshold. Budget is estimated on a designated population and shifts with context. |
| Pooled and worst-group helpers in calibration.py and paired counters in evaluation.py | **Direct reuse offline** as tested primitive behavior. **Further validation** for any live use. | Harmonize group/sample IDs, prove provenance and rare-group support, verify conservative pooled control and paired intervals under the frozen protocol. Tests establish arithmetic, while no empirical product benefit is established. |
| MSP and Ledoit–Wolf distance in scripts/strict_unknown_transfer.py | **Research only** until a defensible held-out family and benign atypical evaluation. Possible shadow diagnostics. | Unknown score is not a class probability. Record score orientation, held-out support and separate UNKNOWN rejection, any alert and benign FPR. Same-name taxonomies need validation. |
| Brier/ECE in temporal_pilot.py and aggregate JSON evidence | **Adapt** for score reliability monitoring when a calibrated probability is exposed. | Use population prevalence, reliability plots and counts, version recalibration and abstain when calibration evidence is insufficient. A low average ECE cannot demonstrate tail or subgroup safety. |
| Transfer and single-feature ablation results | **Research only** as stress fixtures and negative controls. | Use to justify gating new domains and a product drift test. Feature effects vary by direction and are neither feature-selection evidence for a new site nor causal explanations. |
| No implemented attribution validation, event-group join, incident confirmation, live latency or security controls | **Further validation** before claims or integration. | Validate explanations against stored observations and analyst labels. Test provenance, idempotency, privacy, role checks and recovery independently. |

Allowed initial product claims after workflow tests are limited to what was demonstrated, such as replayable evidence and auditable analyst workflow. Model performance claims must name the validated source, period, feature contract, threshold, categories, denominators and uncertainty. Keep historical benchmark outputs and future validation artifacts separated as described in the [roadmap](IMPLEMENTATION_ROADMAP.md).

### Queue interpretation from the paired novelty analysis

A withheld-family flow can be routed to the known-attack queue or receive
UNKNOWN depending on the score. The synthetic review should retain the
detector outcome and analyst disposition as separate fields. Product
validation should measure both queue-specific recall and total benign alert
burden before selecting a routing policy.
[Paired exploratory results](paper/strict_unknown_table.md#held-out-flows-receiving-a-known-attack-alert)
