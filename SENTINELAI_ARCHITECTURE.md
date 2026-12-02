# SENTINELAI architecture

## Current and proposed shape

Current code is an offline Python 3.12 research package and model scripts, with CSV inputs, ignored local manifests and JSON reports. Tests and CI check local arithmetic and data contracts. See the [audit inventory](COMPREHENSIVE_PROJECT_AUDIT.md). The future pilot is one Python modular monolith, deployed as an API/browser application and a worker from the same package and release against one relational database. Workers execute offline replay and scoring. No model fits in the request path.

```mermaid
flowchart LR
    subgraph External[Authorized producer boundary]
        X[Approved flow exporter or replay operator]
    end
    subgraph App[Application trust boundary]
        A[Authenticate and authorize batch]
        V[Validate and normalize]
        J[Durable job and retry]
        F[Versioned features]
        S[Frozen model and threshold or abstain]
        E[Evidence and detection service]
        R[Analyst review and disposition]
        H[Audit service]
    end
    subgraph Data[Restricted storage boundary]
        O[Encrypted raw object store]
        P[(Relational event case job and audit store)]
        M[Verified model and dataset artifacts]
    end
    X --> A --> V --> J --> F --> S --> E --> R
    V --> O
    V --> P
    J <--> P
    M --> S
    E --> P
    R --> P
    A --> H
    R --> H
    H --> P
```

| Module | Interface and ownership |
|---|---|
| Source registry and intake | Authenticated bounded batch submission with source, idempotency key and schema version. Resolve collector credential to approved tenant/site/source. Return a receipt with accepted/duplicate/quarantine counts through a status endpoint. Enforce payload size, quotas and observed time bounds. |
| Normalization and feature extraction | Pure versioned adapter produces normalized events, missingness and quality flags. Features consume allowlisted fields and emit units and extractor version. Preserve explicit invalid/missing/zero states. Incompatible input routes to abstention or quarantine. |
| Job scheduling | PostgreSQL job/outbox tables using leases, attempt counters, next-attempt timestamps and bounded retries. Submit normalized data reference and job atomically. Worker commits detection and its job acknowledgment in one transaction. |
| Scoring and model registry | Load verified immutable model bundle at startup or controlled promotion. Score by model/feature compatibility with separate attack, novelty and alert fields. Version scaler, feature vocabulary, threshold, provenance, score direction and calibration. Gate activation and permit rollback without rewriting prior results. |
| Evidence and investigation | Case API resolves scoped evidence, stores observations and links, and accepts role-checked dispositions with optimistic concurrency. UI reads from this API and never bypasses authorization. Investigators can request replay under a version without replacing original evidence. |
| Audit and administration | Append actor/service identity, tenant, action, resource, UTC timestamp, policy version, outcome and safe correlation ID. Include failed privileged actions and evidence accesses. Approve source and version changes. Audit access is separately permissioned. |

## Contracts and storage

- **Normalized event** holds tenant/site/source, exporter and schema versions, event and receipt timestamps, source record identifier or stable digest, direction and verified units, flow counters, quality flags, raw-object reference and ingestion receipt. Identity proxies have restricted access and are external to pilot model features. Natural keys are scoped to producer semantics; identical low-dimensional features alone cannot define a duplicate.
- **Feature/score and detection** hold event identity, feature extractor and contract versions, model artifact digest, inference and threshold policy versions, decision and reason codes, score semantics and direction, optional calibrated probability and calibration reference, processing time, and evidence references. Retain pre-decision identifiers for joins; use unique event × policy/model identity to make retries safe.
- **Evidence** is typed and immutable by version, with object digest, field reference, observed value visibility, provenance, event or case link, authorization scope, expiry and transformation lineage. Preserve the fact that evidence expired and resist exporting raw telemetry into audit. A future generated summary is a derivative artifact referencing permitted evidence, never authority.
- **Disposition** is append-only by transition with case ID, previous/current state, actor role, rationale and cited evidence IDs. Entity views use timestamped observed relations; an IP association is not a permanent device identity.
- **Storage** uses relational rows for transactional intent, indexes, read models, version catalogs, case transitions and audit. Encrypted local protected object storage or approved managed equivalent stores bounded raw files and model bundles. Separate research releases, synthetic workspaces and operational telemetry. Store normalized aggregates only when needed and bind them to their provenance. Use restricted database roles and out-of-band audit retention; add tamper-evident external checkpoints if required by the threat model.

## Failures and trust boundaries

Reject unauthorized sources before persistence. Quarantine invalid rows while reconciling partial-batch counts. Durable upload then atomic receipt/job registration; orphaned uploads are reconciled and aged out. Retried jobs use leases and idempotent writes; retry transient failures with bounded backoff and move permanent failures to a restricted dead-letter queue. Replays require reason and actor. Worker schema/version mismatch and stale or missing models fail closed to evidence-backed insufficient evidence. Queue age, rate of rejects, late records, model drift and backlog trigger reviewed warnings. Out-of-order flows retain both times and are marked late; version any future window policy.

Assume single organization/site, offline lab and then restricted staging. Use TLS, private DB connectivity, least-privilege collector credentials and operator identity through approved OIDC after authorization. Test server-side access control, scoped IDs, export controls and rate limits. Maintain secrets outside the repository in a host vault or approved deployment manager with rotation and minimum privileges. Encrypt raw and backups, govern retention per source and purpose and test delete/expiry/restore behavior. Keep identity data separate or pseudonymize locally where authorized. Avoid automatic model deserialization of untrusted artifacts; restrict loaders to signed, allowlisted internally produced artifacts. Provide pinned image/config, protected backup restores and observable rollback to the last approved model, schema and threshold. Establish audit access, retained bounds and legal hold policy with the data owner.

## Technology decisions and escalation criteria

| Candidate | Problem solved and cost | Decision |
|---|---|---|
| Python and scikit-learn | Uses existing models and skills; runtime/serialization and environment drift require explicit tests. | Retain. A small typed API such as FastAPI may be selected at implementation review. |
| PostgreSQL and durable DB jobs | Transactions, scoped queries and retry integrity with one backing service; monitor job contention and vacuum. | Pilot default. Add a dedicated queue when measured latency/recovery SLOs cannot be sustained with workers and indexed job state. |
| Artifact metadata, hashes and immutable objects | Traceable data/model runs with limited registry overhead. | Use tables plus storage initially. Add an external registry only when multi-team promotion/history exceeds this model. |
| Streaming and search | Lower latency and richer search at substantial operation and privacy cost. | Add streaming when exporters require it and batch replay cannot meet measured latency. Add search only after indexed SQL queries fail representative use cases and redaction is enforceable. |
| Graph database | Multi-hop entity pivots and scale; added identity-resolution and sync burden. | SQL edges initially. Add graph storage only after measured slow investigation traversals with validated identity. |
| Deep learning | Representation capacity versus training, drift, explanation and serve costs. | Consider CPU MLP/AE then optional acceleration only on independent evidence of material utility at approved alert budgets. |

## Intelligence boundary and open decisions

A future isolated ingestion module can validate approved STIX/TAXII and curated sources into versioned records with publisher, retrieval time, source confidence, local confidence policy, license, validity/expiry and revocation. External indicators/text are untrusted: validate schemas, deduplicate, sandbox parsing, escape rendering, prevent automatic fetching of embedded URLs, approval-gate export, and make expiry affect match visibility. Cite ATT&CK technique and version as an analyst-reviewed hypothesis linked to observed behavior. Keep uncertain mappings, severity and confidence explicit. Intelligence enrichment cannot authorize incident confirmation or response.

Open decisions include exporter and lawful telemetry scope, model activation budget, blind test owner, case role matrix, retention, recovery targets and deployment ownership. Resolve through the [approval gates](IMPLEMENTATION_ROADMAP.md).
