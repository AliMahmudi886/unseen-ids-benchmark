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
CALIBRATION_START = int(datetime(2015, 1, 23, tzinfo=timezone.utc).timestamp() * 1000)
KEEP = 0.05
SEED = 17


def read_transfer_sample(path: Path, seed: int, expected_rows: int, keep: float) -> tuple[list, list, int]:
    rng = Random(seed)
    features, labels = [], []
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.reader(stream, strict=True)
        header = next(reader)
        if len(header) != 55 or len(set(header)) != len(header):
            raise ValueError("unexpected target schema")
        indices = [header.index(feature) for feature in FEATURES]
        label_index, family_index = map(header.index, ("Label", "Attack"))
        start, end = map(header.index, ("FLOW_START_MILLISECONDS", "FLOW_END_MILLISECONDS"))
        count = 0
        for count, row in enumerate(reader, 1):
            if len(row) != len(header):
                raise ValueError(f"target record {count} has an unexpected width")
            label = row[label_index]
            if label not in ("0", "1") or (label == "0") != (row[family_index].casefold() == "benign"):
                raise ValueError(f"target record {count} has inconsistent labels")
            if int(row[start]) > int(row[end]):
                raise ValueError(f"target record {count} ends before it starts")
            if rng.random() < keep:
                features.append([float(row[index]) for index in indices])
                labels.append(int(label))
    if count != expected_rows or set(labels) != {0, 1}:
        raise ValueError(f"unexpected target row count or label support: {count}")
    return features, labels, count


def run(path: Path, *, deduplicate: bool = False, source_calibration: bool = False, hold_out_family: str | None = None, seed: int = SEED, transfer_target: Path | None = None, reverse: bool = False) -> dict:
    if (hold_out_family is not None or transfer_target is not None) and not source_calibration:
        raise ValueError("family holdout and transfer require an independent source calibration block")
    if reverse and (transfer_target is None or deduplicate or hold_out_family is not None):
        raise ValueError("reverse pilot requires a transfer target and preserves row multiplicity")
    source_name = "UQ NF-ToN-IoT-v3" if reverse else "UQ NF-UNSW-NB15-v3"
    target_name = "UQ NF-UNSW-NB15-v3" if reverse else "UQ NF-ToN-IoT-v3"
    cutoff = int(datetime(2019, 4, 27, tzinfo=timezone.utc).timestamp() * 1000) if reverse else CUTOFF
    calibration_start = int(datetime(2019, 4, 26, tzinfo=timezone.utc).timestamp() * 1000) if reverse else CALIBRATION_START
    keep = 0.005 if reverse else KEEP
    target_keep = 0.03 if reverse else 0.0025
    target_rows = 2_365_424 if reverse else 27_520_260
    random = Random(seed)
    by_split = {"train": ([], []), "test": ([], [])}
    if source_calibration:
        by_split["calibration"] = ([], [])
    eligible = dict.fromkeys(by_split, 0)
    excluded = 0
    duplicates = 0
    test_families: list[str] = []
    held_out_source_rows = 0
    seen: set[bytes] = set()
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.reader(stream)
        header = next(reader)
        start, end, label = map(header.index, ("FLOW_START_MILLISECONDS", "FLOW_END_MILLISECONDS", "Label"))
        family_index = header.index("Attack") if source_calibration else None
        indices = [header.index(feature) for feature in FEATURES]
        for row in reader:
            first, last = int(row[start]), int(row[end])
            if first > last:
                raise ValueError("flow ends before it starts")
            if last < cutoff:
                split = "train"
                if source_calibration:
                    if first >= calibration_start:
                        split = "calibration"
                    elif last >= calibration_start:
                        excluded += 1
                        continue
            elif first >= cutoff:
                split = "test"
            else:
                excluded += 1
                continue
            selected = random.random() < keep
            if deduplicate:
                fingerprint = blake2b(repr(row).encode("utf-8"), digest_size=16).digest()
                if fingerprint in seen:
                    duplicates += 1
                    continue
                seen.add(fingerprint)
            if hold_out_family is not None and split != "test" and row[family_index] == hold_out_family:
                held_out_source_rows += 1
                continue
            eligible[split] += 1
            if selected:
                features, labels = by_split[split]
                features.append([float(row[index]) for index in indices])
                labels.append(int(row[label]))
                if split == "test" and family_index is not None:
                    test_families.append(row[family_index])
    train, train_labels = by_split["train"]
    test, test_labels = by_split["test"]
    if set(train_labels) != {0, 1} or set(test_labels) != {0, 1}:
        raise ValueError("each pilot partition requires binary labels and both classes")
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=500, random_state=seed))
    model.fit(np.log1p(train), train_labels)
    scores = model.predict_proba(np.log1p(test))[:, 1]
    tn, fp, fn, tp = map(int, confusion_matrix(test_labels, scores >= 0.5, labels=[0, 1]).ravel())
    target_labels = np.asarray(test_labels)
    reliability = []
    bins = np.minimum((scores * 15).astype(int), 14)
    for index in range(15):
        mask = bins == index
        if mask.any():
            reliability.append({
                "bin": index,
                "count": int(mask.sum()),
                "mean_attack_probability": float(scores[mask].mean()),
                "observed_attack_rate": float(target_labels[mask].mean()),
            })
    attack_ece = sum(
        item["count"] * abs(item["mean_attack_probability"] - item["observed_attack_rate"])
        for item in reliability
    ) / len(test_labels)
    result = {
        "scope": "exploratory UQ NetFlow v3 binary temporal pilot",
        "source": source_name,
        "model": "standardized log1p logistic regression",
        "sklearn_version": sklearn_version,
        "features": FEATURES,
        "cutoff_milliseconds_utc": cutoff,
        "seed": seed,
        "sampling_probability": keep,
        "eligible": eligible,
        "excluded_boundary_flows": excluded,
        "exact_duplicates_removed": duplicates,
        "n_train": len(train),
        "n_test": len(test),
        "attack_prevalence_test": (tp + fn) / len(test),
        "roc_auc": roc_auc_score(test_labels, scores),
        "average_precision": average_precision_score(test_labels, scores),
        "attack_probability_brier": float(np.mean((scores - target_labels) ** 2)),
        "attack_probability_ece_15_bins": attack_ece,
        "attack_probability_reliability_15_bins": reliability,
        "threshold": 0.5,
        "confusion": {"tn": tn, "fp": fp, "fn": fn, "tp": tp},
        "benign_fpr": fp / (tn + fp),
        "attack_recall": tp / (tp + fn),
    }

    if source_calibration:
        features, labels = by_split["calibration"]
        benign = [row for row, label in zip(features, labels, strict=True) if label == 0]
        if len(benign) < 100:
            raise ValueError("calibration requires at least 100 benign flows")
        calibration_scores = model.predict_proba(np.log1p(benign))[:, 1]
        allowed = len(benign) // 100
        threshold = float(np.sort(calibration_scores)[-allowed - 1])
        tn, fp, fn, tp = map(int, confusion_matrix(test_labels, scores > threshold, labels=[0, 1]).ravel())
        families = np.asarray(test_families)
        attacks = np.asarray(test_labels) == 1
        by_family = {}
        for family in sorted(set(families[attacks])):
            mask = attacks & (families == family)
            by_family[family] = {
                "total": int(mask.sum()),
                "detected_fixed": int((scores[mask] >= 0.5).sum()),
                "detected_source_calibrated": int((scores[mask] > threshold).sum()),
            }
        if hold_out_family is not None:
            if hold_out_family not in by_family:
                raise ValueError("held-out family absent from sampled target attacks")
            result["hold_out_family"] = hold_out_family
            result["held_out_source_rows"] = held_out_source_rows
        result["source_calibration"] = {
            "start_milliseconds_utc": calibration_start,
            "benign_count": len(benign),
            "nominal_benign_fpr_budget": 0.01,
            "threshold_strictly_greater": threshold,
            "source_calibration_fpr": float(np.mean(calibration_scores > threshold)),
            "target_confusion": {"tn": tn, "fp": fp, "fn": fn, "tp": tp},
            "target_benign_fpr": fp / (tn + fp),
            "target_attack_recall": tp / (tp + fn),
            "target_attacks_by_family": by_family,
        }
    if transfer_target is not None:
        values, truth, rows = read_transfer_sample(transfer_target, seed, target_rows, target_keep)
        target_scores = model.predict_proba(np.log1p(values))[:, 1]
        tn, fp, fn, tp = map(int, confusion_matrix(truth, target_scores > threshold, labels=[0, 1]).ravel())
        result["cross_dataset_pilot"] = {
            "target": target_name,
            "validated_rows": rows,
            "sample_probability": target_keep,
            "n_test": len(truth),
            "attack_prevalence": (tp + fn) / len(truth),
            "roc_auc": roc_auc_score(truth, target_scores),
            "average_precision": average_precision_score(truth, target_scores),
            "benign_fpr": fp / (tn + fp),
            "attack_recall": tp / (tp + fn),
            "confusion": {"tn": tn, "fp": fp, "fn": fn, "tp": tp},
        }
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--deduplicate", action="store_true")
    parser.add_argument("--source-calibration", action="store_true")
    parser.add_argument("--hold-out-family")
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--transfer-target", type=Path)
    parser.add_argument("--reverse", action="store_true", help="fit ToN-IoT and evaluate UNSW")
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(run(args.csv, deduplicate=args.deduplicate, source_calibration=args.source_calibration, hold_out_family=args.hold_out_family, seed=args.seed, transfer_target=args.transfer_target, reverse=args.reverse), indent=2) + "\n", encoding="utf-8")
