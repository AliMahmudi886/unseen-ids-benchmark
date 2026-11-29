# Research feasibility
Source review 29 November 2026. The scope is passive, offline detection from published observations.

| Release | Publisher-documented inventory | Grouping and comparability | Access and attribution |
|---|---|---|---|
| CICIoT2023 | 105 devices, 33 attack types, seven broad families. Original packet captures, feature CSVs, notebook and extraction supplements. | Packet-window records. Verify capture lineage, interval overlap and label-conditioned window construction. A CSV shard alone is weak group evidence. | Official UNB form displayed a server error. Record dataset-specific terms and cite Neto et al. The paper's license applies to the paper. |
| TON_IoT | Network PCAP, Zeek logs/CSV, device telemetry logs/CSV, Linux TXT/CSV, Windows BLG/CSV, full processed tables, benchmark samples, descriptions and event ground truth. | Verify capture/event blocks and timing. Addresses and timestamps participate in ground-truth generation and belong in split metadata. | Official SharePoint prompted for Microsoft sign-in. UNSW grants academic use and requires eight citations on the release page. Commercial use requires asking the author. |
| UNSW-NB15 | Publisher reports 100 GB PCAP, Bro and Argus outputs, four CSVs totaling 2,540,044 rows, feature and event metadata, reports and supplied splits. Nine attack categories. | Reconstruct capture/event groups from full release where possible. Audit supplied split independently. | UNSW-linked SharePoint prompted for Microsoft sign-in. UNSW grants academic research use. Record and follow citation and access terms. |

[UNB](https://www.unb.ca/cic/datasets/iotdataset-2023.html) · [CIC paper](https://doi.org/10.3390/s23135941) · [TON_IoT](https://research.unsw.edu.au/projects/toniot-datasets) · [UNSW-NB15](https://research.unsw.edu.au/projects/unsw-nb15-dataset) · [NB15 paper](https://doi.org/10.1109/MilCIS.2015.7348942)

File-level inventory and terms snapshots remain pending. Preserve originals, archive lineage, release identifiers, acquisition dates and SHA-256 hashes locally. Start with official network tables and ground-truth metadata. Host and telemetry modalities require verified joins and comparable target observations. Cross-dataset inputs need documented units, directionality, aggregation, counting, missingness and provenance. Similar column names do not establish equivalence. Use conservative family crosswalks with an explicit unmapped category. Candidate UQ NetFlow releases for TON_IoT and UNSW-NB15 provide a separate representation track subject to terms and grouping checks. Derivatives share upstream domains and cannot count as replications. CICIoT2023 enters strict transfer only after verified compatibility. [UQ catalog](https://staff.itee.uq.edu.au/marius/NIDS_datasets/)

| Tier | Planning estimate, pending pilot |
|---|---|
| Recorded host | i5-12400, 12 threads, 15.75 GiB RAM, 27.8 GiB free on C:, Python 3.12 via py. GPU unverified. |
| Engineering | Seconds for data-free tests. |
| Pilot | Up to 100k records per domain, 4–8 GiB RAM, 5–20 GiB working disk and 1–4 CPU wall-hours after access. |
| Confirmation | Selected 0.5–2M rows per domain across three seeds, 1–4 CPU days, 32–64 GiB RAM preferred, 50–150 GiB disk for tabular staging and local artifacts. |
| Shared capture extraction | Multi-day planning allowance and external disk sized for originals and working copies. |

Risks and mitigation. Access can remove evaluation axes; record each omission and avoid silently substituting versions. Shared captures, overlapping windows, identifier shortcuts, duplicate exports and conflicting labels require disjointness checks and group provenance. Sparse groups undermine tail thresholds and intervals; specify support floors and report unavailable folds. Capture environments confound labels, traffic regimes and exporters; use paired within-target comparisons and report each direction. CPU and disk limits favor chunking, group-level caps, atomic checkpoints and staged explainability. Testbed evidence cannot establish efficacy against live incidents.
