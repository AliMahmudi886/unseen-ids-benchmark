"""Run an exploratory binary temporal baseline on the UQ NB15 v3 derivative."""

import argparse
import csv
from datetime import datetime, timezone
from hashlib import blake2b
import json
from pathlib import Path
from random import Random

import numpy as np
from sklearn import __version__ as sklearn_version
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, confusion_matrix, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ("IN_BYTES", "OUT_BYTES", "IN_PKTS", "OUT_PKTS", "FLOW_DURATION_MILLISECONDS")
CUTOFF = int(datetime(2015, 2, 1, tzinfo=timezone.utc).timestamp() * 1000)
KEEP = 0.05
SEED = 17


def run(path: Path, *, deduplicate: bool = False) -> dict:
    random = Random(SEED)
    by_split = {"train": ([], []), "test": ([], [])}
    eligible = dict.fromkeys(by_split, 0)
    excluded = 0
    duplicates = 0
    seen: set[bytes] = set()
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.reader(stream)
        header = next(reader)
        start, end, label = map(header.index, ("FLOW_START_MILLISECONDS", "FLOW_END_MILLISECONDS", "Label"))
        indices = [header.index(feature) for feature in FEATURES]
        for row in reader:
            first, last = int(row[start]), int(row[end])
            if first > last:
                raise ValueError("flow ends before it starts")
            if last < CUTOFF:
                split = "train"
            elif first >= CUTOFF:
                split = "test"
            else:
                excluded += 1
                continue
            selected = random.random() < KEEP
            if deduplicate:
                fingerprint = blake2b(repr(row).encode("utf-8"), digest_size=16).digest()
                if fingerprint in seen:
                    duplicates += 1
                    continue
                seen.add(fingerprint)
            eligible[split] += 1
            if selected:
                features, labels = by_split[split]
                features.append([float(row[index]) for index in indices])
                labels.append(int(row[label]))
    train, train_labels = by_split["train"]
    test, test_labels = by_split["test"]
    if set(train_labels) != {0, 1} or set(test_labels) != {0, 1}:
        raise ValueError("each pilot partition requires binary labels and both classes")
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=500, random_state=SEED))
    model.fit(np.log1p(train), train_labels)
    scores = model.predict_proba(np.log1p(test))[:, 1]
    tn, fp, fn, tp = map(int, confusion_matrix(test_labels, scores >= 0.5, labels=[0, 1]).ravel())
    return {
        "scope": "exploratory UQ NF-UNSW-NB15-v3 binary temporal pilot",
        "model": "standardized log1p logistic regression",
        "sklearn_version": sklearn_version,
        "features": FEATURES,
        "cutoff_milliseconds_utc": CUTOFF,
        "seed": SEED,
        "sampling_probability": KEEP,
        "eligible": eligible,
        "excluded_boundary_flows": excluded,
        "exact_duplicates_removed": duplicates,
        "n_train": len(train),
        "n_test": len(test),
        "attack_prevalence_test": (tp + fn) / len(test),
        "roc_auc": roc_auc_score(test_labels, scores),
        "average_precision": average_precision_score(test_labels, scores),
        "threshold": 0.5,
        "confusion": {"tn": tn, "fp": fp, "fn": fn, "tp": tp},
        "benign_fpr": fp / (tn + fp),
        "attack_recall": tp / (tp + fn),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--deduplicate", action="store_true")
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(run(args.csv, deduplicate=args.deduplicate), indent=2) + "\n", encoding="utf-8")
