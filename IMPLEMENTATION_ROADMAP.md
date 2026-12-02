# SENTINELAI implementation roadmap

This is a proposal for a separately approved implementation phase. Preserve the research checkout, original assets and outputs. No product implementation is authorized by this document.

## Planning assumptions and estimates

Person-weeks are aggregate engineering effort for two engineers (one backend/platform and one research/full-stack), with a fractional security reviewer, data owner and analyst available for decisions and adjudication. This assumes one authorized exporter, one site, an existing identity provider, one deployment environment plus staging, and no new capture tool development. Approvals, access, capture and label turnaround are elapsed-time dependencies outside these effort ranges. Estimates cover feature, test and documentation work. Scope change, poor label coverage, multisite data acquisition, infrastructure restrictions, retention and audit review, licensing, or missed latency budgets can materially increase effort.

| Priority and milestone | Dependencies and outputs | Acceptance and approval gate | Person-weeks |
|---|---|---|---:|
| P0 Research preservation and authorization | Immutable replay manifests, command/environment record, dataset licenses; confirm exporter, allowed fields, oversight, grouping and labeled evidence ownership | Sign source authorization/data handling, lock historical evidence, run approved clean replay in scratch, freeze product evaluation design and ownership | 1–2 |
| P0 Ingestion and evidence foundations | Versioned flow adapter, validation/normalization, provenance, storage and durable replay jobs | Integration tests for valid/invalid/burst inputs, replay idempotency, protected sample evidence and reconciliation | 2–3 |
| P0 Analyst investigation and frontend | Intake fixture, evidence API, overview, events/replay, detections/unknown queue, investigation, dispositions and audit views | Document evidence and triage playbook; execute 100-case evidence trace and scoped permissions tests; synthetic workflow signoff | 2–4 |
| P0 Security, performance and deployment | Data sampling rules, application threat model, role policy, deployment strategy, backup, monitoring and incident ownership | Security review and staging signoff; negative authorization tests, fault-injection/restore, workload rehearsal and rollback documentation | 2–4 |
| P0 Model baseline and activation gate | Adequate independent annotated cohorts, neutral split/holdout evidence, models and calibrated policy; no test outcomes seen during selection | Reproduce benchmark in locked environment, execute independent validation, review false alerts/unknowns and sign shadow activation or remain synthetic/offline | 3–5 |
| P1 Broader data and detection | Pilot validation plus approvals per source. Additional exporter then authorized DNS/host sources, simple rules, tree models, unsupervised anomaly comparisons, time windows and drift monitoring | New source contracts and privacy review; gated prospective replication, load and accuracy regression; model and data cards | 5–9 |
| P1 SOC investigation, intelligence and frontend | Acquisition/licensing approval for curated intelligence and STIX/TAXII; versioned evidence, entity pivots, deployment ownership | Provenance, confidence, expiry and adversarial input fixtures; review ATT&CK mapping; broader dashboard including live events only with approved streaming, model performance, data quality, health, audit and configuration | 5–9 |
| P1 Production hardening and rollout | Stable pilot, measured capacity, ownership/SLOs, tenant boundaries chosen | Security/regression review, retention, reliability exercises, rollback drills, protected release and external operational signoff | 5–9 |
| P2 Conditional research/platform scale | Independent value and capacity evidence | Separate scope estimates for graph storage, high-rate streaming, large search, deeper models and AI summaries; require their own gates | Not included |

**First defensible pilot: 10–18 person-weeks.** This includes an independently evaluated candidate, workflow and controls, and a documented go/no-go for activating model alerts. A workflow-only synthetic or replay demonstration may arrive before the scientific gate. If evidence is insufficient, the pilot can still demonstrate the workflow and activation remains pending.

**Broader production readiness: 25–45 person-weeks total**, including the pilot, of which 15–27 are incremental. This covers the stated P1 scope and assumes pilot architecture and authorized site access remain usable. It excludes vendor/procurement delays, major migration, P2, and time for additional acquisition/labels after failed statistical gates. Estimates are engineering effort, and calendar duration depends on staff availability and gate dependencies.

## Execution and publication sequence

1. Preserve and annotate historical runs and obtain independent benign/attack lineage. Acquire event artifacts only under authorization. Build the new validation split and version policy independently from the historical tests. Document controls and confirm eligible groups before interpreting intervals.
2. Begin ingestion and investigation architecture in staging with synthetic data. Keep prediction/alert and disposition permissions separate. Start the dashboard with views supported by actual replay, job and case outputs. Pair implementation with schema, API and operator docs.
3. Enforce security, access and recovery gates before authorized staging replay. Apply model gates to the frozen blind target; compare with approved rules and publish reviewed aggregates only. Run shadow monitoring before real analyst alerts. Unknown output has its own gate and needs benign unusual labels.
4. Add intelligence and more telemetry only after written source and licensing approvals. Base entity relationships on approved observations, and escalate to time-series or graph methods only with measured improvements and validated identities. Test version changes and rollback throughout.
5. Production release requires a scoped launch decision, signoffs from security, data owner, validation lead and operations, and a documented go/no-go. External integrations and publication permissions are separate approvals.

## Decisions for the owner

- Approve the implementation phase and its environment, team and budget.
- Approve the first telemetry exporter/site, data access, label owner, blind evaluation owner, retention and permitted identifiers.
- Approve pilot alert/latency/recovery budgets, analyst roles, confirmation authority, and criteria to move from synthetic to offline, shadow and real analyst alerts.
- Approve the architecture baseline, trust boundary, identity provider and deployment/incident ownership. Approve new telemetry, intelligence, external integrations and publication separately.

## Recommended delivery path and stop points

1. **Approve a local synthetic workflow first.** Use a single-organization, single-site profile with one versioned flow CSV, deterministic fixture decisions and a seeded local role matrix. Deliver one end-to-end slice: upload → validation receipt → normalized event → scored fixture → evidence review → recorded analyst disposition → audit replay. Run on a loopback-only development environment. Use the same PostgreSQL transaction semantics intended for staging so retry and audit behavior are exercised early.
2. **Authorize offline real-data replay separately.** Validate exporter equivalence and labeling evidence with the data owner. Map field units and direction, review quarantine, check duplicate identity and group provenance, and sign off redaction and retention. Use one operator-uploaded capture export before considering collector credentials or continuous intake.
3. **Run an independent model evaluation.** Freeze an evaluation manifest and planned thresholds before opening the blind test. Start with a simple analyst rule, a constant/no-alert control and standardized logistic regression. Keep UNKNOWN as a separate outcome with its own acceptance gate. If group provenance is inadequate, retain descriptive results and collect additional acquisitions.
4. **Approve shadow operation after the validation gate.** Test configurable alert suppression, queue load, recovery and model rollback without notifying incident responders. Review per-slice alert burden and errors with an analyst. Use an explicit stop condition if telemetry quality or scope drifts.
5. **Authorize limited analyst-facing operation separately.** Stage to one approved site and only to named analysts. Release gated functionality by version. Broader telemetry, live integrations, threat intelligence and AI summaries follow separate product and security decisions.

### First implementation package for later approval

| Work item | Owner role | Done when |
|---|---|---|
| P0.1 Workspace separation and fixtures | Platform engineer | Product work is isolated from historical scripts and artifacts. A reproducible fixture covers valid/invalid rows, replay, stale versions, UNKNOWN, scoped access and disposition. |
| P0.2 Upload and normalize | Platform engineer | One source profile and file contract are versioned. Every submitted row reconciles, and replay cannot duplicate a previously persisted event. |
| P0.3 Evidence and deterministic scoring | Research engineer | Fixture decisions are visibly synthetic. Every decision references the exact input, feature and policy versions. Missing evidence yields abstention. |
| P0.4 Investigation and audit | Full-stack engineer and analyst | Authorized analyst can review a case and document a disposition. A reviewer role alone can confirm an incident. Unauthorized transitions are denied and auditable. |
| P0.5 Recovery rehearsal and handoff | Platform engineer and security reviewer | Fault-injection and backup/restore checks pass under the agreed pilot load. Runbook covers a stuck job, invalid batch, expired evidence, model rollback and disabling alert routing. |

Proposed first package effort is **4–7 person-weeks**, included in the 10–18 person-week pilot estimate. It assumes synthetic data, one developer environment, no managed identity integration at this stage, and no new capture tool. It delivers workflow evidence. The separately authorized real-data evaluation and shadow operation are still required for operational evidence.

### Decision register

| Decision | My recommendation | Approval timing |
|---|---|---|
| Product and research boundary | Use a separate product workspace or sibling directory, with the research revision and reviewed aggregates referenced read-only. Move experiment logic only when a specific adapter or test warrants it. | Before P0.1 |
| Pilot deployment | Python modular monolith, PostgreSQL, protected local evidence directory and a database-backed worker. Local role fixtures for the demo, approved OIDC for staging. | Before P0.1 for local defaults; staging identity before offline real replay |
| Operator interface | Prioritize upload status, event evidence, detections, investigation and audit. Defer live SOC dashboards until there is an approved live source. | Before P0.2 |
| Pilot data | Synthetic fixtures first. Then one approved NetFlow/IPFIX exporter offline, with documented field semantics. Acquisition owner supplies scope, allowed identifiers and a retention schedule before upload. | Before real-data replay |
| Model and labels | Baseline logistic regression plus an analyst rule. Hold provenance, probability calibration and alert threshold to separate gates. Freeze model activation metrics with an independent evaluation owner. | Before blind evaluation |
| Incident and access | Analysts can triage and annotate; designated reviewers confirm. Service accounts ingest only approved sources. Keep history and evidence access scoped. | Before workflow signoff |
| Production release | Approve explicit data-boundary, staffing and rollback policies plus privacy/security and validation signoff. Keep integrations and publication separately approved. | Before shadow or analyst-facing rollout, as applicable |

### Risk and fallback register

| Trigger | Recommended fallback | Exit evidence |
|---|---|---|
| Independent capture evidence is missing or the event join is ambiguous | Continue synthetic workflow and exploratory analysis. Pause confirmatory claims and get capture/session provenance, including benign groups. | Coverage, unmatched and ambiguous records reported by cohort, verified split assignments |
| Alert burden exceeds the signed budget on the blind set | Keep model outputs in offline research or approved shadow mode. Investigate with a separate development cohort. | Fresh blind cohort meets the frozen activation criteria |
| Exporter or schema changes, or valid fields disappear | Quarantine or abstain and retain safe reason codes. Revalidate new feature semantics and version model compatibility. | Replay fixtures and compatibility checks pass |
| User role or evidence scope test fails | Block staging promotion. Remediate and rerun the full allow/deny matrix and audit trail tests. | Zero unauthorized actions on the approved matrix |
| Recovery drill shows lost, duplicated, or unaccounted events | Keep replay-only; audit receipt, transaction and lease behavior. | Reconciled inputs and repeatable recovery within the signed targets |

Keep the five planning documents together. The [product requirements](SENTINELAI_PRODUCT_REQUIREMENTS.md) own measurable gates and the [architecture](SENTINELAI_ARCHITECTURE.md) owns interfaces and trust boundaries. This roadmap owns decisions, owners, dependencies and sequencing.
