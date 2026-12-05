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

## CSE-CIC-IDS2018 pilot object inventory

A non-truncated public S3 listing returned 20 nonempty objects under
the raw prefix. Each of the ten dates has one capture archive and one
log archive. Capture archives range from 38,535,667,707 to 59,093,922,810
bytes. Log archives range from 140,178,796 to 236,732,757 bytes.

The official schedule identifies two DoS dates suitable for an initial
destination-provenance check.

| Raw folder | Published DoS scenarios | Logs bytes | Capture bytes |
| --- | --- | ---: | ---: |
| Thursday-15-02-2018 | GoldenEye and Slowloris | 149,507,154 | 41,283,382,768 |
| Friday-16-02-2018 | SlowHTTPTest and Hulk | 155,242,304 | 38,535,667,707 |

Use the Friday logs as the first metadata sample and retain Thursday as
a comparison. Before selecting captures, reconcile the clock convention,
host identities and session boundaries against the publisher schedule.
Both dates share a victim in the official schedule. Their dates
therefore establish two inventory partitions, with independence of
collection units still to be audited. The February 14 folder also
contains scheduled attacks and cannot be treated as a benign-only day.

[Official UNB schedule](https://www.unb.ca/cic/datasets/ids-2018.html) ·
[AWS registry](https://registry.opendata.aws/cse-cic-ids2018/)
