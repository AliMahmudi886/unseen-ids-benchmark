# Project status

## Phase 1 — initial feasibility and protocol complete

- Reviewed three official datasets and related primary research. Recorded resource estimates and access risks.
- Ranked three contributions and selected paired group-aware calibration. Hypothesis, margins and proposed gate are in docs/protocol.md.
- Started the English manuscript and BibTeX on day one.
- No measured detector results.

## Phase 2 — started

- CIC form displayed a server error. TON_IoT and UNSW-NB15 linked folders redirected to Microsoft sign-in. No original files or checksums are available yet.
- Added initial local inventory and split validation contracts. Official asset profiling and transfer compatibility remain unresolved.
- Next: acquire approved network artifacts and terms, verify release hashes, reconstruct group provenance, implement release-specific adapters and determine eligible transfer folds. Treat UQ derivatives as a separate option.
- No configured GitHub remote. Public release, full experiments, final paper and research presentation remain pending.
- Verification: 11 synthetic tests passed with Python 3.12. Editable install succeeded. CLI inventory, verification and CSV inspection passed on temporary data, and verification rejected a modified file. Git ignore checks covered raw, processed, runs and results.

## Follow-up in D:\Projects\Unseen-IDS-Research

- Preserved the original checkout and cloned its Git history to the new project location.
- Implemented empirical pooled and worst-group threshold fitting on identical source benign scores. Three additional tests cover tied scores, fixed alert budgets and insufficient support. All 14 tests passed in the new checkout.
- Found alternate institutional catalog records for [TON_IoT](https://doi.org/10.26190/5d7ac9bfe8487) and [UNSW-NB15](https://researchdata.edu.au/the-unsw-nb15-dataset/1957529). Catalog metadata does not establish file access or which terms apply to a particular file. No primary files acquired.
- Next: obtain the network files and their group/ground-truth metadata, then verify release and run eligibility checks. No remote or empirical detector results.

## Official folders visible on mobile

- User-provided screenshots confirm top-level listings for TON_IoT and UNSW-NB15 in the official UNSW SharePoint site on mobile. TON_IoT shows processed data, ground truth, descriptions and a README. UNSW-NB15 shows CSV Files, Reports and a README.
- Repeat desktop HTTP checks timed out for TON_IoT and returned HTTP 403 for UNSW-NB15. No file bytes or checksums obtained. The screenshots are external evidence and are not tracked.
- Prioritize TON_IoT processed network tables and accompanying event/feature metadata, and UNSW-NB15 CSVs and reports. Verify file-level access before claiming acquisition.

## Desktop VPN retest

- Connected an existing OpenVPN Connect profile and verified the Connected state and active Windows adapter. Both official UNSW SharePoint folder requests returned HTTP 403 with the VPN active. The TON_IoT project landing page timed out in the desktop browser. No original files acquired.

## Browser verification and paired target metrics

- The official TON_IoT OneDrive folder loaded in the in-app desktop browser as a guest. Processed_Network_dataset lists 23 items, including Network_dataset_1.csv (displayed as 140 MB). Selected that file and attempted the site Download control. No browser download event or matching local file was verified. No release hash or full-data assertion.
- Implemented paired target counts with explicit denominators for benign alert FPR and strict held-out-family recall. Kept any-alert counts independent. All 16 synthetic tests passed. No empirical model scores.

## Acquisition follow-up and incomplete-file guard

- The earlier browser download remains incomplete at 25,404,962 bytes. Its header is consistent with a TON_IoT network CSV. This is download diagnostic evidence only.
- Reopened the official OneDrive folder and located Train_Test_datasets/Train_Test_Network_dataset/train_test_network.csv (displayed size 28.5 MB). Requested its download through OneDrive. No completed file was observed in Windows Downloads. A supplied sample can support ingestion checks before group provenance is established.
- Inventory now rejects temporary download suffixes, including uppercase variants. All 17 synthetic tests passed, and the intended raw dataset path is covered by Git ignore. No complete source asset, checksum, training run or model result was recorded.

## 2026-12-01 — UQ access and CSV completeness checks

- Confirmed UQ's official NF-UNSW-NB15-v3 delivery page lists open access, a commercial-use restriction, and temporal metadata. The download remained on the redirect screen without a verified file. Legacy direct CSV URLs for the two v3 datasets returned 404. The UQ derivative remains a separate candidate track.
- Added optional exact asset row-count validation to the streaming CSV checker to catch cleanly truncated files when a verified count is available. The 17 existing tests and an isolated matching/mismatching row count check passed.
- No complete asset acquired or model run recorded.

## 2026-12-01 — Alternate UNSWorks acquisition route

- Resolved the public UNSWorks dataset records for TON_IoT (DOI 10.26190/5d7ac9bfe8487) and UNSW-NB15 (DOI 10.26190/5d7ac5b1e8485). The repository API reported one bundle per record but returned an empty public bundle listing for each. No downloadable dataset attachment was exposed by that route.
- The official CICIoT2023 download form still displayed a server error. The intended raw-data directory has no complete release. The requested real-data pilot remains pending acquisition, asset validation, and group-provenance checks.

## 2026-12-01 — UQ archive validated and temporal pilot completed

- Found the user-downloaded UQ NF-UNSW-NB15-v3 archive A11964. ZIP CRC and embedded SHA-1 payload/tag manifests passed. Archived and extracted copies were inventoried under ignored paths, and all eight assets passed SHA-256 manifest verification. CSV shape and publisher row count passed (2,365,424 data rows, 55 columns).
- Executed the exploratory temporal logistic regression in scripts/temporal_pilot.py on a 5% Bernoulli sample per chronological partition (seed 17). Training contained 56,593 sampled flows from January, and testing contained 61,838 from February. ROC-AUC 0.94968, AP 0.77610, benign FPR 0.12605%, attack recall 32.59528% at threshold 0.5. Local JSON: runs/uq-temporal-pilot.json.
- This is a binary, single-release pilot without a capture-group or family holdout. Next: verify event grouping and duplicate provenance, and obtain the companion TON_IoT release for a separately identified cross-domain experiment.

## 2026-12-01 — UQ companion data and duplicate sensitivity

- Requested the official NF-ToN-IoT-v3 archive from UQ RDM. The page reached its redirect screen. A complete companion archive has not been verified on disk.
- Audited all 2,365,424 NF-UNSW-NB15-v3 rows. Found 14,815 excess exact rows and zero reversed timestamps or disagreements between the binary label and the benign family indicator. The timestamp split excluded zero boundary-crossing flows. Local audit: runs/uq-nb15-integrity-audit.json.
- Added reproducible exact-row deduplication to the temporal pilot and reran it (seed 17, 56,402 train, 61,231 test). ROC-AUC 0.95274, AP 0.79842, attack recall 33.031% and benign FPR 0.14537% at 0.5. Local JSON: runs/uq-temporal-pilot-deduplicated.json. Session independence and family/domain holdouts remain pending.

## 2026-12-01 — Monitored UQ companion transfer

- Retried the official NF-ToN-IoT-v3 Download control. The UQ tab reached the redirect state. A new browser partial appeared in Windows Downloads at 69,171 bytes. Its size and modification time did not change across observations 25 seconds apart. No complete ZIP was found. The partial was not imported or used for validation or evaluation.

## Source-only temporal threshold pilot

- TON_IoT partial remained at 69,171 bytes at recheck. No complete archive observed.
- Refit the deduplicated binary pilot on Jan 22, selected an alert threshold using 1,981 benign Jan 23 flows at a nominal 1% FPR, and scored 61,231 February flows. Two flows crossing the training/calibration boundary were excluded.
- At the same frozen model, threshold 0.5 gave 0.14537% February benign FPR and 33.902% attack recall. The source-calibrated threshold 0.1428577012 gave 0.95911% source benign FPR, 1.85208% February benign FPR and 76.18875% February attack recall. Output: runs/uq-temporal-pilot-source-calibration.json. Single temporal contrast, not the primary family/domain protocol.

## Per-family errors and companion transfer recheck

- Extended the temporal pilot to emit aggregate detections by publisher attack family. Family totals reconcile with the prior frozen run: 5,510 attacks, 1,868 fixed-threshold detections and 4,198 source-calibrated detections.
- Exploits remained the largest source of calibrated misses (819 of 1,312). Analysis had 18 of 67 detected, and Worms had only six test records. Family numbers describe binary alerts, not family classification or unknown-family rejection.
- The companion UQ download partial reached 192,887,484 bytes but had not changed since 10:27 local time at the 12:11 recheck. No verified complete archive.

## Exploratory temporal family holdout

- Selected Exploits after observing its large contribution to residual errors in the prior pilot. Removed 5,622 deduplicated Exploits records from January source eligibility before model fitting or calibration (300 sampled training rows). Kept the same 61,231 February test rows.
- The holdout model alerted on 203 of 1,851 Exploits at 0.5 and 1,033 at the source-calibrated threshold 0.08334. February benign FPR at the calibrated threshold was 1.82875%. This measures binary alerting on a withheld family within one dataset, with one seed. Output: runs/uq-temporal-pilot-holdout-exploits.json.
- The TON_IoT partial remained at 192,887,484 bytes. No completed companion release was located.

## Complete exploratory nine-family sweep

- Ran the remaining eight publisher-family holdouts and aggregated all nine verified runs. Every fold had 61,231 February rows and seed 17. Source benign FPR met the nominal 1% budget in all folds; February benign FPR with those thresholds was 1.83–1.90%.
- Macro held-out-family binary recall was 31.52% at 0.5 and 75.43% with source-calibrated thresholds. Results are descriptive because of the single release, shared temporal blocks and rare-family support. Summary: runs/uq-temporal-family-holdouts-summary.json.
- The latest completed Downloads archive is still the identical UNSW duplicate. No complete TON_IoT release observed.

## Sampling sensitivity across three seeds

- Completed all 18 additional family holdouts for seeds 31 and 73. Verified 27 result files across three seeds. Mean macro held-out-family recall was 29.15% fixed and 73.39% source-calibrated. All source benign FPRs were at or below 1%; all February benign FPRs exceeded that budget (1.65–1.90%). Shared periods and overlapping samples preclude treating the 27 runs as independent.
- Extended the CLI to accept a seed and summarize multiple seed folders. Output: runs/uq-temporal-family-holdouts-multiseed.json. All 17 tests passed; the multi-seed aggregator ran on the real outputs.
- No complete TON_IoT archive appeared in Downloads. Cross-dataset and group-aware calibration experiments remain pending.

## Probability reliability and release identity recheck

- Verified the publisher catalog's NF-ToN-IoT-v3 link resolves to UQ RDM record 343e2e8c-6e6e-4a0c-813d-a46acea1b7f4, distinct from UNSW archive A11964. No matching complete TON_IoT archive in Downloads.
- Computed February Brier score 0.0435843 and 15-bin binary attack-probability ECE 0.0446014 on 61,231 flows. Verified the reliability-bin denominators reconcile with the test size. These describe probability reliability on the frozen exploratory UNSW pilot. Output: runs/uq-temporal-pilot-probability-reliability.json.

## Companion release download retry

- Opened official UQ RDM record 343e2e8c-6e6e-4a0c-813d-a46acea1b7f4 again. The browser displayed Loading dataset details throughout the retry and did not expose DOWNLOAD FILE. No new transfer could be confirmed.
- Downloads still contains the validated UNSW archive and its identical duplicate; no completed TON_IoT archive was detected. No new cross-dataset metrics.

## 2026-12-01 — TON_IoT acquisition verified

- Identified the completed UQ NF-ToN-IoT-v3 archive in Downloads (417,476,635 bytes). All ZIP members passed CRC; all entries covered by the publisher SHA-1 manifests matched. The ZIP SHA-256 is b3b6256e970a8986d87716edea4bfd436d68f04058bf5c26cf67e6d839c83698. Local provenance verification passed for all eight stored files. Publisher feature dictionaries matched byte-for-byte across the two v3 releases.
- Ran the exploratory binary UNSW-to-TON_IoT transfer. The whole target CSV passed width, timestamp-order and label consistency checks (27,520,260 rows). At the source-frozen threshold, target FPR 65.98875%, recall 24.42968%, AUROC 0.32005 and AP 0.31365 on 68,578 sampled flows. Output: runs/uq-unsw-to-ton-transfer.json.
- Verified all 17 tests, reconciled confusion counts, and checked Git exclusions for raw data and private results. Reverse transfer and capture-group/strict unknown evaluation remain pending.

## Reverse-direction NetFlow v3 pilot

- Counted all 27,520,260 TON_IoT flow starts across seven UTC dates. Trained on April 23–25, calibrated with benign April 26, tested locally on April 27–29 and externally on UNSW. Seed 17; source and target row multiplicity retained. Excluded 53 source flows crossing role boundaries.
- Reverse transfer on 70,939 UNSW flows: AUROC 0.20119, AP 0.03176, benign FPR 66.14995%, and attack recall 15.03700% at the source threshold. Source calibration FPR was 0.96289%; same-release temporal AUROC was 0.88631. Outputs: runs/uq-ton-to-unsw-transfer.json and runs/ton-utc-day-counts.json.
- Reconciled denominators, ran all 17 tests, and verified raw data and run files remain ignored. Next: verify event grouping and deduplication policy, rerun directional controls across seeds, then evaluate strict held-out-family and group-aware calibration.

## Matched bidirectional transfer and group provenance audit

- Both NetFlow v3 archives lack per-flow capture or event identifiers. The publisher describes merging capture outputs and labeling by timestamps and 5-tuples. Original UNSW event tables provide a candidate join, but the join and benign group independence remain unverified. The temporal partitions share 38 endpoint addresses in UNSW and 889 in TON_IoT between train and local test.
- Deduplicated both complete releases before sampling using the same full CSV-line key. Removed 14,815 excess rows in UNSW and 1,816,137 in TON_IoT. No release timestamp overlap. Excluded 2 and 53 flows crossing source role boundaries, respectively.
- Completed six matched-budget transfer runs, directions UNSW-to-TON and TON-to-UNSW with seeds 17, 31, 73. Per run: 50,000 source training, 1,500 benign source calibration and 60,000 external test flows. Mean external AUROC 0.34356 and 0.18124, mean benign FPR 61.71% and 60.70%, and mean attack recall 22.32% and 11.99% respectively.
- Checked all six confusion matrices and sample budgets, ran all 17 tests, and verified Git exclusions. Output: runs/uq-matched-transfer.json. Independent capture grouping and the primary strict unknown evaluation remain unresolved.

## Single-feature removal under matched transfer

- Ran 30 leave-one-feature-out refits plus the six full-feature controls, using identical sampled rows and source-only threshold recalibration. Baseline metrics reproduced within 1e-12 and confusion counts matched exactly.
- All target AUROC values remained below 0.5. Removing duration helped TON-to-UNSW ranking but hurt UNSW-to-TON ranking. Removing OUT_BYTES had the highest observed UNSW-to-TON mean ablation AUROC (0.37340). This is exploratory sensitivity, without target-based feature selection.
- Output: runs/uq-matched-transfer-ablation.json. All 17 tests passed. Capture independence and strict unknown-family comparisons are unresolved.

## Event-file provenance check for the open-set pilot

- The UQ archives have no original event tables or row-level capture identifiers. The upstream publishers list UNSW-NB15_GT.csv, UNSW-NB15_LIST_EVENTS.csv and TON_IoT's SecurityEvents_GroundTruth_datasets. No matching local files were found. The official UNSW SharePoint browser page and TON_IoT request timed out in this pass.
- A capture/event join and independent benign group assignment therefore remain unverified. Event tables describe attack events; benign group provenance must also be established before worst-group calibration. Existing temporal roles are used for the exploratory strict-UNKNOWN experiment.
- Completed 12 strict UNKNOWN temporal folds (two directions, DoS and Backdoor, seeds 17/31/73). The initially considered known-family-only model lacked sampled Backdoor source support, so remaining source attack classes were pooled as known attacks. The target panel includes benign and the two shared labels. All 12 met the source total-alert budget and reconciled strict versus any-alert counts. Output: runs/uq-strict-unknown-transfer.json.
- Strict recall means: UNSW-to-TON DoS 1.01%, Backdoor 95.45%; TON-to-UNSW DoS 6.55%, Backdoor 11.64%. Target total benign FPR remained 53.59%–61.87% across the four direction/family means. All 17 tests passed. Group-confirmatory evaluation remains open.

## 2026-12-02 — Paired benign-distance novelty comparison

- Ran 12 matched strict-UNKNOWN folds with squared Mahalanobis novelty distance and source-benign Ledoit-Wolf fitting. Verified sample counts, known attack gate thresholds, and per-fold source total alert FPR at or below 1% against the MSP run. Output: runs/uq-strict-unknown-transfer-benign-distance.json.
- In TON-to-UNSW, strict recall increased on both held-out labels but UNKNOWN-only benign FPR exceeded 73% for both. In UNSW-to-TON, DoS recall rose to 34.29% while Backdoor recall fell to 0.15%. No comparator selected using target metrics.
- All 17 tests passed. Original event files and independent capture groups are still unverified.

## Parallel SENTINELAI and publication work

- Started the approved synthetic intake increment in the separate local SENTINELAI workspace. These fixture tests do not contribute efficacy evidence to the research manuscript.
- Updated the paper abstract and setup against recorded exploratory evidence. Before journal submission, pin a replay environment, verify original capture/event and benign group provenance or narrow the paper's claim, add a genuinely independent evaluation, and reconcile tables and references against frozen outputs. A negative-transfer benchmark framing is viable for further development if the group-aware hypothesis remains untestable, subject to a novelty and replication review.

## Synthetic persistence and historical replay

- SENTINELAI now supports transactional synthetic persistence through a local SQLite reference adapter while the local Docker engine is unavailable. Replayed the same fixture twice (two inserts, then zero); conflict rollback left only the original batch and events. Five local tests passed. PostgreSQL integration, role checks and durable case history remain pending.
- Recomputed the UNSW seed-17 deduplicated temporal pilot with source calibration in an isolated temporary directory using the existing Python 3.12.0 environment. Nine fields matched runs/uq-temporal-pilot-probability-reliability.json (scalars within 1e-12; nested fields matched exactly). Package versions are captured in paper/requirements-replay.txt. This is a same-host replay, not an independent replication or a verified clean install.

## Synthetic event review and matched-transfer paper table

- Added local evidence review and ordered disposition history for one synthetic event per investigation. Eight fixture tests passed, including denial of reviewer writes and isolation of decision history between events. Fixture roles are caller-supplied. Authenticated access, retry-safe disposition requests and tamper-resistant audit remain product work.
- Generated paper/matched_transfer_table.md with py -3.12 -B paper/render_matched_transfer.py. Verified that regeneration matches the saved table. The table covers six recorded runs with means and ranges for within-source and external panels. Corrected the UNSW-to-TON AUROC range endpoint in the manuscript from 0.34779 to 0.34778. No new model run or dataset was required.
- Next product verification is an authenticated service boundary with replay-safe writes. Next paper verification is reconciliation of the strict-UNKNOWN tables and confirmatory evaluation using independent capture groups.

## Retry-safe synthetic decisions and strict UNKNOWN paper table

- Added optional request IDs for local synthetic disposition writes. Replays preserve history and conflicting reuse is rejected in the same SQLite transaction. Nine product tests passed. Service authentication remains open.
- Produced paper/strict_unknown_table.md from the two recorded result files with paper/render_strict_unknown.py. Checked 12 paired folds per method, identical recorded eligible and withheld counts and known-gate thresholds, strict recall numerators, and the source 1% alert budget. Added the contrast between explicit UNKNOWN and any-alert recall to the paper. These are aggregate artifact checks. Model fitting and independent capture-group evaluation were outside this increment.
- All 17 research tests passed with PYTHONPATH=src. The initial command without that setting resolved a different installed package and failed. Regeneration matched the checked-in-format table.

## Fixture authentication and confirmatory eligibility

- Added an in-process credential boundary for synthetic review. Verified invalid credentials, read-only reviewer behavior, mandatory request IDs and retry-safe analyst writes. Eleven product tests passed. Network transport, named user identities and production authorization remain pending.
- Rechecked the local raw-input inventory and documented evidence requirements for confirming independent capture groups in docs/protocol.md. The primary comparison remains unestimated in both directions. Linked the gate in the manuscript and kept the hypothesis unchanged.

## Synthetic recovery and six-fold matched transfer replay

- Ran an end-to-end synthetic recovery exercise with SQLite backup, integrity and foreign-key verification, service reconstruction and retry checks against the restored database. Evidence and decision history survived. Neither intake nor decision retries inserted duplicates. All 12 product tests passed.
- Recomputed the six matched binary transfer folds from the two full local UQ CSVs with the existing .venv Python 3.12.0 and pins. The global Python launcher initially lacked NumPy. Compared the fresh temporary JSON against runs/uq-matched-transfer.json. Zero mismatches with absolute tolerance 1e-12 after accepting the current optional omitted_feature=null field. All 17 research tests passed.
- Added paper/reproduction.md and updated the manuscript. Strict UNKNOWN tables still derive from recorded aggregates. Clean environment recreation, independent replication and capture-group validation remain pending.

## Strict UNKNOWN replay and concurrent decision retries

- Recomputed all 24 strict UNKNOWN runs from the complete local UQ CSVs in the existing Python 3.12 environment. The 12 MSP and 12 benign-distance folds matched stored audit counts, thresholds and metrics with 1e-12 absolute tolerance. The MSP output now explicitly labels the scoring method. Fresh Markdown table matched the saved table exactly. Both paper renderers accept a scratch run directory. Independent replication and capture-group validation remain outstanding.
- Exercised concurrent disposition retries from two fixture service instances using separate SQLite connections. Both returned one identical decision history, with exactly one persisted entry. All 13 product and 17 research tests passed.

## Fresh environment and competing disposition writes

- Created a fresh temporary Python 3.12 virtual environment and installed the pinned wheels with isolated pip settings. Dependency consistency and all 17 research tests passed. Replayed the seed-17 deduplicated UNSW temporal pilot. All 22 shared substantive fields matched within 1e-12. Metadata differed in the scope text and new source field. Fresh-environment replay covered this pilot on the same machine.
- Tested simultaneous submission of two different decisions with the same request ID through separate service instances. One write succeeded, the other failed with the conflict error, and history held exactly the winning decision. All 14 product tests passed.

## Fresh-environment transfer and synthetic detection workflow

- Replayed all six matched binary and 24 strict UNKNOWN folds in the freshly installed Python 3.12 environment. Audit and integer counts matched exactly, and floating values matched within 1e-12 after the documented metadata adjustments. Both tables matched exactly. All 17 research tests passed. Independent data/host replication and capture-group validation are still open.
- Added versioned scripted detection and evidence references to the authenticated synthetic review result, with abstention on unrecognized inputs and independent analyst disposition. Added and ran demo.py. It accepted two rows, reconciled one duplicate and two rejections, and returned unknown_pattern and benign. All 16 product tests passed. Next product increment is a local review interface over the service.

## Desktop review and replication evidence

- Added the local Tk review window over the same authenticated fixture service. Exercised reviewer controls, analyst recording and event switching using a hidden Tk root. All 16 product tests passed. An interactive visual review is still open.
- Added a replication evidence matrix to paper/reproduction.md covering the temporal pilot, two transfer experiments and the unestimated group-aware primary comparison. It distinguishes separate-host portability verification from independent capture validation.

## Persistent desktop review and publisher provenance

- Added optional persistent SQLite storage for the desktop fixture; the default remains temporary. Verified two launches against one temporary named database: the first stored an analyst decision and the second displayed it in read-only reviewer mode. All 16 product tests passed.
- Checked the two official UNSW dataset catalogs and the NetFlow v3 methodology. Added an acquisition order and verification criteria for event tables and capture metadata. The catalog listings do not establish local acquisition, match coverage or independent benign groups.

## Desktop launch from the research checkout

- Added scripts/open-sentinelai.ps1 for the sibling product workspace and documented launch with and without a persistent database. Launched it from the research checkout and observed a SENTINELAI desktop window. The product database contained two synthetic events and passed SQLite integrity verification.
- Rechecked the top level of Windows Downloads for names matching the original event metadata. No match was found there. Group eligibility remains open.

## Analyst decision rationale

- Added optional analyst rationale in the synthetic desktop review, persisted with the disposition and rendered in history. The SQLite schema change is applied on the next write, while legacy rows are readable before and after it.
- Verified the analyst form, read-only reviewer, old history and changed-reason retry conflict on a backup copy of the user's database. All 16 product tests passed. The original database was opened read-only for the backup.

## Desktop event export

- Added versioned JSON export for the selected synthetic event through the existing authenticated review service. Verified reviewer export, matching evidence and history, Unicode rationale, absence of fixture credentials, cancellation and overwrite protection in an isolated Tk check. All 16 product tests passed.

## Portfolio documentation and product naming

- Documented SENTINELAI as Sentinel plus AI and clarified the research-to-product boundary in both READMEs. Updated the research README to reflect the reproduced transfer results and the unresolved confirmatory comparison. Linked the tables, reproduction guide and product mapping.

## Held-out alert decomposition

- Derived known-attack alert counts on held-out families from strict and any-alert metrics for each paired fold. Added the outcome breakdown and paired total benign FPR changes to the manuscript table and product mapping. The renderer reconciles integer counts and reproduces exactly from both historical and fresh-environment outputs. All 17 research tests passed.

## Public reproduction navigation

- Verified anonymous checkout of the public GitHub repository. Replaced
  table links to ignored run artifacts with reproducible file names and
  direct relative links to the reproduction guide.

## Byte-level reproduction check

- Rehashed both extracted NetFlow v3 CSVs and reconciled their byte sizes
  and SHA-256 values with the local acquisition manifests. Added a public
  pre-fit checksum check to the reproduction guide. No data or private
  manifests were staged. All 17 research tests passed.

## Prevalence context for novelty ranking

- Added held-out family prevalence (the constant-score AP reference) to
  the strict UNKNOWN table and interpreted it alongside AUROC and frozen
  threshold performance in the manuscript. Verified identical rendering
  from historical and fresh-environment outputs. All 17 tests passed.

## Transfer alert precision and volume

- Derived alert precision and alerts per 1,000 test flows from each
  matched-transfer confusion matrix. Regenerated the same table from both
  historical and fresh-environment outputs and added interpretation to the
  manuscript. All 17 research tests passed.

## Destination alert burden figure

- Added a stacked SVG and renderer for true and false destination alerts
  per 1,000 flows, with precision and observed seed ranges. Embedded the
  figure in the manuscript. Visually inspected a raster preview and
  verified identical SVG bytes from the historical and fresh aggregates.

## Common-prevalence alert sensitivity

- Reweighted fixed target recall and benign FPR at 1%, 5% and 10%
  hypothetical attack prevalence, summarizing seed-level ratios equally.
  Historical and fresh aggregates rendered identically. The manuscript
  reports the alert-volume reversal at common prevalence as descriptive
  sensitivity. All 17 research tests passed.

## Common-prevalence alert figure

- Added the two-panel SVG for alert volume and precision at 1%, 5%, and
  10% hypothetical prevalence. The table and figure share the reweighting
  calculation. Visually inspected the preview, reproduced the new SVG
  byte-for-byte from fresh and reference aggregates, and verified the
  original table and observed-prevalence figure were unchanged.

## Conditional alert-budget limits

- Added prevalence-conditioned benign FPR limits for illustrative alert
  precision values under fixed observed recall. Verified identical
  rendering from both aggregate sets. The limits express requirements
  under an assumption and do not establish achievable operating points.

## Equal-volume uniform alert reference

- Compared destination threshold performance with expected uniform
  selection at the same alert count per fold. Historical and clean-replay
  aggregates rendered identically. All 17 research tests passed.

## Chronological source control for uniform alerts

- Extended the equal-volume uniform reference to the source test panels.
  The compared models exceeded the reference locally and fell below it
  on the destination panels. The comparison is descriptive and uses
  the frozen thresholds and original panel compositions.

## Uniform alert comparison figure

- Added the source/destination precision ratio figure with a parity
  reference. The table and chart share the same seed-level calculation.
  Inspected the preview, verified figure identity from both sets of
  aggregates and ran all 17 research tests.

## Strict UNKNOWN recall and false-alert figure

- Added Figure 4 comparing MSP and benign distance on each held-out
  family and direction. It distinguishes explicit UNKNOWN recall,
  UNKNOWN-only benign FPR and total benign FPR. Verified the preview,
  unchanged table and byte-identical SVG across the two aggregate sets.

## Paired seed sensitivity

- Added within-seed distance-minus-MSP differences with observed ranges
  for strict recall and the two benign FPR definitions. Verified
  identical rendering from the original and clean-replay aggregates.

## Graph of paired seed differences

- Added Figure 5 with mean and observed min/max within-seed differences
  for strict UNKNOWN recall, UNKNOWN-only benign FPR and total benign
  FPR. Verified byte-identical fresh and historical SVGs, unchanged
  table and Figure 4, and visually inspected the new rendering.

## Joint explicit-recall and false-alert comparison

- Classified within-seed comparisons by whether one method improved both
  strict recall and benign FPR. Reported UNKNOWN-only and total alerts
  separately and documented the metric-dependent result in the manuscript.
  Identical table from historical and fresh aggregates.

## False-alert load by final decision category

- Derived the benign known-attack alert rate by subtracting UNKNOWN-only
  FPR from total FPR. Added both directional comparisons and explained
  the precedence rule and aggregate scope. The historical and fresh
  aggregates rendered identically.

## False-alert routing figure

- Added Figure 6 with stacked UNKNOWN and known-attack false alerts per
  1,000 benign destination flows. Visually inspected the preview and
  verified identical SVG from historical and fresh aggregates.

## Actual paired flow decisions

- Reran both scores on the full local inputs and built 24 cohort
  transition matrices across 12 paired folds. Verified every archived
  score metric and matrix margins. Published only selected seed-averaged
  rates and code. Per-flow classifications were kept in memory and the
  aggregate replay JSON remained in a temporary local directory.

## Paired decision transition figure

- Added Figure 7 showing all decision pairs across both directions,
  both families and both cohorts. Shared the archived-metric and
  matrix-margin checks with the table renderer. The prior table
  regenerated exactly and the figure preview was inspected.

## Shared and method-specific failures

- Partitioned each paired cohort into shared failures, failures unique
  to each score and joint successes. Added the source of each rate and
  the failure definitions to the paper table. Validated the rendering
  against historical and fresh score references.

## Fixed decision combination

- Evaluated agreement and union rules directly from paired matrices.
  Reported strict UNKNOWN recall and total benign false-positive rate
  for both families and directions without refitting thresholds.
  Historical and fresh score references yielded identical tables.

## Fixed decision combination figure

- Added Figure 8 comparing MSP, benign distance, agreement and union
  on strict UNKNOWN recall and total benign FPR. Verified matching
  SVGs across archived and clean-replay references and inspected the
  rendered preview. Published the figure, renderer and documentation.

## Manuscript evidence coverage

- Updated the discussion and conclusion to reflect the reproduced transfer
  and paired-decision results. Added an evidence map for RQ1 through RQ7
  with remaining evaluations and linked it from the README.

## Paired feature ablation table

- Generated directional differences for all five feature removals from
  30 saved ablations and six baseline reruns. Validated fold coverage
  and test support. Added the cross-direction OUT_BYTES sensitivity
  and linked the table and generation commands.

## Feature-removal figure

- Added Figure 9 for paired AUROC and benign false-positive-rate changes.
  The figure and table share one calculation. The table regenerated
  exactly and repeated SVG generation produced identical bytes.

## Joint improvement across feature-removal seeds

- Counted paired seeds with higher destination AUROC and lower benign FPR.
  Verified exact destination outputs and threshold agreement within 1e-12
  for the six archived full-feature reruns against the matched benchmark.

## Full feature-ablation replay

- Reran all 30 feature-removal folds and six full-feature runs from both
  complete local CSVs with scripts/matched_transfer.py --ablate-one.
  The recursive reference comparison found zero differences and zero
  maximum absolute floating-point delta. The Markdown table and SVG
  matched the published versions. All 17 repository tests passed.

## Capture provenance acquisition readiness

- Checked local metadata filenames and verified the public AWS raw
  listing contains ten dated directories. Added the local provenance
  contract and acquisition order. No capture groups were qualified.

## Fallback object-level inventory

- Verified ten capture archives and ten log archives from the public
  AWS listing. Reconciled two candidate DoS dates with the official
  schedule and recorded object sizes and the shared-victim caveat.
