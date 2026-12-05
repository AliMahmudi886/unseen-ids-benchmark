# Capture provenance pilot

Checked on 2026-12-05. The local raw-data tree and Downloads search
found no directly named UNSW event tables, ground-truth files or
PCAPs. This filename check does not inspect archive contents. The
public CSE-CIC-IDS2018 S3 listing responded without account
authentication and exposed ten dated folders under
Original Network Traffic and Log data/. These folders are inventory
partitions. Independence remains to be established from capture and
scenario records.

## Acquisition order

1. Obtain UNSW-NB15_GT.csv, UNSW-NB15_LIST_EVENTS.csv and the
   TON_IoT network ground truth. Record release, URL, retrieval date
   and SHA-256 locally.
2. Obtain original PCAP inventories and ask the publishers for
   session boundaries, capture rotation rules, sensor overlap and
   the mapping to pre-merge flow exports. Start with one benign
   collection session and one labeled event per release.
3. If the original pair cannot support the protocol, use the public
   CSE-CIC-IDS2018 raw inventory to select a small candidate destination
   sample. Check its official event schedule and label crosswalk before
   downloading the full release.

## Local provenance record

| Record | Required fields |
| --- | --- |
| Capture asset | Release, relative path, SHA-256, sensor, UTC bounds |
| Collection unit | Stable group identifier, collection-session evidence, associated capture assets, shared sensors or hosts |
| Flow lineage | Release-specific flow key, timestamp convention, candidate captures, join outcome |
| Event label | Original event identifier, family, source evidence, UTC interval and mapping confidence |
| Split eligibility | Role, group identifier, post-exclusion benign count and held-out event support |

Audit unique, ambiguous and unmatched joins by cohort. Keep rotated files
and duplicate views of one collection unit together. Exclude unresolved
lineage from the confirmatory splits and report the exclusions. A source
direction needs the protocol's proposed three independent calibration
groups of at least 1,000 benign observations each, in addition to
disjoint fitting and evaluation roles. Record target group support before
estimating paired intervals.

## Read-only fallback inventory

```powershell
$prefix = [uri]::EscapeDataString('Original Network Traffic and Log data/')
$listing = Invoke-RestMethod "https://cse-cic-ids2018.s3.ca-central-1.amazonaws.com/?list-type=2&delimiter=%2F&prefix=$prefix"
$listing.ListBucketResult.CommonPrefixes.Prefix
```

[UNSW-NB15](https://research.unsw.edu.au/projects/unsw-nb15-dataset) ·
[TON_IoT](https://research.unsw.edu.au/projects/toniot-datasets) ·
[CSE-CIC-IDS2018 registry](https://registry.opendata.aws/cse-cic-ids2018/) ·
[Eligibility protocol](protocol.md#confirmatory-group-eligibility)
