"""Run matched, deduplicated binary transfer pilots for the two UQ v3 releases."""

import argparse
from datetime import datetime, timezone
from hashlib import blake2b
import json
from pathlib import Path
from random import Random

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, confusion_matrix, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from temporal_pilot import FEATURES

SEEDS = (17, 31, 73)
BUDGETS = {"train": 50_000, "calibration": 1_500, "external": 60_000}


def utc(day: str) -> int:
    return int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp() * 1000)


def load(path: Path, dates: tuple[str, str], probability: float, *, family_labels=False):
    calibration, test = map(utc, dates)
    roles = ("train", "calibration", "test")
    samples = {seed: {role: [] for role in (*roles, "external")} for seed in SEEDS}
    rngs = {seed: Random(seed) for seed in SEEDS}
    hosts = {role: set() for role in roles}
    seen = set()
    rows = duplicates = boundary = 0
    bounds = [2**63 - 1, 0]
    with path.open("rb") as stream:
        header = next(stream).decode("utf-8-sig").strip().split(",")
        indices = [header.index(name) for name in FEATURES]
        if header[:6] != ["FLOW_START_MILLISECONDS", "FLOW_END_MILLISECONDS",
                         "IPV4_SRC_ADDR", "L4_SRC_PORT", "IPV4_DST_ADDR", "L4_DST_PORT"] or header[-2:] != ["Label", "Attack"]:
            raise ValueError(f"unexpected NetFlow schema: {path.name}")
        for line in stream:
            rows += 1
            payload = line.rstrip(b"\r\n")
            fingerprint = blake2b(payload, digest_size=16).digest()
            if fingerprint in seen:
                duplicates += 1
                continue
            seen.add(fingerprint)
            start_raw, end_raw, src, _, dst, _ = payload.split(b",", 5)
            start, end = int(start_raw), int(end_raw)
            bounds[0], bounds[1] = min(bounds[0], start), max(bounds[1], end)
            if start >= test:
                role = "test"
            elif start >= calibration and end < test:
                role = "calibration"
            elif end < calibration:
                role = "train"
            else:
                role = None
                boundary += 1
            if role:
                hosts[role].update((src, dst))
            for seed, rng in rngs.items():
                if rng.random() >= probability:
                    continue
                fields = payload.split(b",")
                label = int(fields[-2])
                row = ([float(fields[i]) for i in indices], fields[-1].decode().casefold() if family_labels else label)
                samples[seed]["external"].append(row)
                if role and (role != "calibration" or label == 0):
                    samples[seed][role].append(row)
    audit = {
        "rows": rows, "exact_duplicate_excess": duplicates,
        "boundary_exclusions": boundary, "timestamp_bounds": bounds,
        "unique_endpoints_by_role": {role: len(hosts[role]) for role in roles},
        "shared_train_test_endpoints": len(hosts["train"] & hosts["test"]),
        "shared_train_calibration_endpoints": len(hosts["train"] & hosts["calibration"]),
        "shared_calibration_test_endpoints": len(hosts["calibration"] & hosts["test"]),
    }
    return samples, audit


def choose(rows, size, seed):
    if len(rows) < size:
        raise ValueError(f"need {size} sampled rows, found {len(rows)}")
    return Random(seed).sample(rows, size)


def arrays(rows):
    x, y = zip(*rows, strict=True)
    return np.log1p(x), np.asarray(y)


def evaluate(model, rows, threshold, indices):
    x, y = arrays(rows)
    score = model.predict_proba(x[:, indices])[:, 1]
    tn, fp, fn, tp = map(int, confusion_matrix(y, score > threshold, labels=[0, 1]).ravel())
    return {
        "n": len(y), "attack_prevalence": float(y.mean()),
        "auroc": roc_auc_score(y, score), "ap": average_precision_score(y, score),
        "fpr": fp / (tn + fp), "recall": tp / (tp + fn),
        "confusion": dict(tn=tn, fp=fp, fn=fn, tp=tp),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("unsw", type=Path)
    parser.add_argument("ton", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--ablate-one", action="store_true", help="refit after removing each feature")
    args = parser.parse_args()
    unsw, ua = load(args.unsw, ("2015-01-23", "2015-02-01"), 0.06)
    print("UNSW audit", ua, flush=True)
    ton, ta = load(args.ton, ("2019-04-26", "2019-04-27"), 0.006)
    print("TON audit", ta, flush=True)
    if ua["rows"] != 2_365_424 or ta["rows"] != 27_520_260:
        raise ValueError("unexpected full asset row count")
    if ua["timestamp_bounds"][1] >= ta["timestamp_bounds"][0]:
        raise ValueError("time spans overlap; audit cross-release duplicate identity")
    results = []
    for direction, source, target in (("UNSW-to-TON", unsw, ton), ("TON-to-UNSW", ton, unsw)):
        for seed in SEEDS:
            training = choose(source[seed]["train"], BUDGETS["train"], seed)
            benign = choose(source[seed]["calibration"], BUDGETS["calibration"], seed)
            external = choose(target[seed]["external"], BUDGETS["external"], seed)
            x, y = arrays(training)
            benign_x, _ = arrays(benign)
            variants = [None, *FEATURES] if args.ablate_one else [None]
            for omitted in variants:
                indices = [i for i, feature in enumerate(FEATURES) if feature != omitted]
                model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=500, random_state=seed))
                model.fit(x[:, indices], y)
                benign_scores = model.predict_proba(benign_x[:, indices])[:, 1]
                threshold = float(np.sort(benign_scores)[-(len(benign) // 100) - 1])
                results.append({
                    "direction": direction, "seed": seed, "threshold": threshold,
                    "omitted_feature": omitted,
                    "source_calibration_fpr": float((benign_scores > threshold).mean()),
                    "within": evaluate(model, source[seed]["test"], threshold, indices),
                    "external": evaluate(model, external, threshold, indices),
                })
    args.output.write_text(json.dumps({
        "deduplication": "first occurrence per BLAKE2b-128 fingerprint of complete CSV line excluding line ending, within release before sampling",
        "sample_budgets": BUDGETS, "seeds": SEEDS,
        "audit": {"UNSW": ua, "TON": ta},
        "results": results,
    }, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
