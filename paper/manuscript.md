# Trustworthy AI for Unseen Cyberattack Detection Under Cross-Dataset Distribution Shift

*A Reproducible Benchmark of Open-Set Recognition, Anomaly Detection, Explainability, and Model Calibration in Heterogeneous Network Environments*

**Protocol-stage draft, 29 November 2026**

## Abstract
Intrusion detection systems may encounter attack families and network environments absent from their training data. We propose a paired evaluation of pooled and group-aware source calibration under joint family and dataset shift. The primary endpoints are target benign false alerts and strict unknown-family recall. We describe feasibility criteria and controls for feature semantics, benchmark overlap and threshold conservatism. Empirical results are pending.

## Introduction
Closed-set discrimination within one benchmark supplies limited evidence about operating behavior in another environment. Recent unauthorized access to France's FICOBA register and a separate FBI-assisted disruption of compromised routers illustrate the policy relevance of cyber defense. Those incidents motivate the study and supply no study observations. [DGFiP](https://www.impots.gouv.fr/actualite/acces-illegitimes-au-fichier-national-des-comptes-bancaires-ficoba) · [US DOJ](https://www.justice.gov/opa/pr/justice-department-conducts-court-authorized-disruption-dns-hijacking-network-controlled)

## Related Work
Standardized flow features enable directional comparisons across network benchmarks. Sarhan et al. assess common features, and Jin and Lee investigate threshold transfer and operating behavior. Younas evaluates calibrated hybrid abstention with family withholding. Guo et al. and Ovadia et al. motivate separate measurement of confidence calibration under shift. See the linked literature review for primary sources and scope.

## Research Gap
We investigate the incremental value of calibrating to independently defined benign capture groups when both the traffic environment and attack family change. The comparison freezes the backbone and scores and introduces a conservative pooled control to distinguish a group-aware decision from general threshold conservatism.

## Problem Formulation
For a source-fit score s(x), a fixed known-attack gate a(x), and threshold t, a record produces an alert when a(x) is true or s(x) exceeds t. Unknown recall concerns strict novelty rejection for the held-out attack family. Benign alert FPR includes both components of the gate.

## Methodology
Fit all transformations, scores and calibrators on independent source partitions. Use grouped or chronological splits where provenance permits. Compare pooled, equal-group and worst-group thresholds on identical scores and publish paired intervals over appropriate held-out groups.

## Experimental Setup
CICIoT2023, TON_IoT and UNSW-NB15 are candidate releases. Release versions, group support and cross-domain feature compatibility remain to be verified. The primary hypothesis, margins and evaluation plans appear in the [protocol](../docs/protocol.md).

## Results
Pending acquisition and execution. No detector metrics are currently available.

## Discussion
Interpret the paired changes in benign alert FPR and unknown recall alongside pooled conservative controls. A worst-group threshold is mechanically more conservative on fixed scores. The magnitude and the recall cost require data.

## Threats to Validity
Collection practice, grouping, ground-truth rules, overlapping traffic and exporter differences can affect the estimates. Restrict conclusions to independently audited folds and avoid treating seeds as independent replications.

## Limitations
Held-out benchmark attack families are a retrospective proxy for novelty. Group-wise source constraints provide no general guarantee for target populations.

## Conclusion
The protocol defines a falsifiable comparison under joint dataset and family shift. Empirical conclusions await eligible data and evaluation.

## References
See [BibTeX](references.bib) and the [structured review](../docs/literature_review.md).
