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

See [data instructions](data/README.md) for CICIoT2023, TON_IoT and UNSW-NB15. The diagram includes planned stages. Primary data acquisition has not been completed, and empirical detector results are pending. Benchmark generalization is limited by collection, available grouping metadata and compatible representations. Future work includes temporal and calibration drift, bounded target-aware adaptation and explanation stability.

For citations see [manuscript references](paper/references.bib). Cite dataset publishers independently.
