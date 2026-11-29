# Roadmap and repository architecture

1. Feasibility and first manuscript draft before model coding.
2. Acquire original releases and terms, register hashes, write dataset-specific adapters and streaming class, numeric, missingness and duplicate summaries. Freeze feature crosswalks, group provenance and fold eligibility.
3. Classical controls: logistic regression, random forest, Extra Trees, XGBoost, bounded kernel SVM, benign-only isolation forest and one-class SVM. Add CPU MLP and autoencoder with optional CUDA. Defer VAE until reconstruction evidence justifies it.
4. Implement matched open-set and anomaly comparisons and the source-group threshold experiment. Add Deep SVDD if scale permits. Keep target-aware adaptation independently labelled.
5. Execute A–H on fixed seeds, analyze failures, compute group intervals, verify replay and benchmark resources.
6. Generate distributions, imbalance, correlations, ROC/PR, calibration, confusion, cross-dataset, ablation and explanation graphics. Populate the English manuscript and research presentation from actual runs. Review venue scopes after validation.
7. Lock dependencies, verify a clean checkout in data-free CI, audit the Git index and history, and push to a configured repository.

Proposed layout: docs/ for design and risk, configs/ for release cards, maps and pilot/full profiles, src/unseen_ids/ for provenance, splits, models, novelty, explanation and evaluation, tests/ for synthetic regressions, data/ for instructions and local ignored assets, results/ for audited aggregates, paper/ for manuscript and references, presentation/ for the talk, and .github/workflows/ for CI. Add Optuna or MLflow after capped matched tuning is proven necessary. Use atomic, keyed checkpoints and separate aggregate release outputs from row-level artifacts.
