# Trustworthy AI for Unseen Cyberattack Detection Under Cross-Dataset Distribution Shift

A research benchmark for open-set recognition, anomaly detection, calibration and explanation reliability across network environments. The first study tests whether calibrating to source capture groups reduces false alerts in a new environment without materially sacrificing held-out-family recall. A cross-dataset failure under a well-supported protocol is a research outcome.

The research questions cover classical/deep transfer, cross-dataset degradation, unknown rejection, explanation reliability, confidence calibration, computational efficiency and hybrid performance. See the [feasibility report](docs/feasibility.md), [literature and ranked contributions](docs/literature_review.md), [experimental protocol](docs/protocol.md), [roadmap](docs/roadmap.md), [English manuscript](paper/manuscript.md) and [status](PROJECT_STATUS.md).

```mermaid
flowchart LR
  A[Official release] --> B[Local inventory and group audit]
  B --> C[Frozen source splits and feature contract]
  C --> D[Known-class encoder and novelty score]
  D --> E[Source-only probability and alert calibration]
  E --> F[Held-out family and environment]
  F --> G[Paired metrics and paper artifacts]
```

## Reproduce the current engineering checks

Use Python 3.12 or newer. Runtime tools currently depend on the standard library.

```powershell
py -3.12 -m pip install -e .
py -3.12 -m unittest discover -s tests -v
```

See [data instructions](data/README.md) for CICIoT2023, TON_IoT and UNSW-NB15. The diagram includes planned stages. Two UQ NetFlow v3 releases support the completed exploratory experiments. Independent capture provenance for the primary confirmatory comparison remains unresolved. Benchmark generalization is limited by collection, available grouping metadata and compatible representations. Future work includes temporal and calibration drift, bounded target-aware adaptation and explanation stability.

For citations see [manuscript references](paper/references.bib). Cite dataset publishers independently.

## Reproduced benchmark results

At a 1% benign source calibration budget, mean destination benign false-alert
rates were 61.71% for UNSW-to-TON and 60.70% for TON-to-UNSW, averaged over
three sampling seeds. The strict UNKNOWN experiments also distinguish
withheld-family recognition from a generic attack alert. Both tables were
regenerated from full-release reruns in a fresh environment on the same host.
The primary group-aware calibration hypothesis remains untested.

- [Binary transfer results](paper/matched_transfer_table.md)
- [Strict UNKNOWN results](paper/strict_unknown_table.md)
- [Research question coverage](paper/manuscript.md#research-question-coverage)
- [Reproduction and remaining validation](paper/reproduction.md)

## SENTINELAI local desktop pilot

SENTINELAI combines Sentinel (a guard or watchkeeper) and AI. The separate
product workspace demonstrates evidence review and analyst disposition with
scripted synthetic events. The observed false-alert rates motivate a separate
validation gate before connecting a research detector to the pilot.
See the [research-to-product mapping](RESEARCH_TO_PRODUCT_MAPPING.md).

With the SENTINELAI workspace beside this repository, open the synthetic
pilot from the research directory in PowerShell.

```powershell
.\scripts\open-sentinelai.ps1
```

To keep synthetic decision history in the product workspace, run:

```powershell
.\scripts\open-sentinelai.ps1 -Database '..\SENTINELAI\pilot-review.sqlite3'
```
