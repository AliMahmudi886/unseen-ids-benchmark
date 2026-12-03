"""Exploratory strict UNKNOWN evaluation on shared publisher labels."""

import argparse
import json
from pathlib import Path

import numpy as np
from sklearn.covariance import LedoitWolf
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from matched_transfer import BUDGETS, SEEDS, arrays, choose, load

FAMILIES = ("dos", "backdoor")


def run_fold(source, target, family, seed, score="msp"):
    metrics, _, _ = evaluate_fold(source, target, family, seed, score)
    return metrics


def evaluate_fold(source, target, family, seed, score):
    known = next(label for label in FAMILIES if label != family)
    training = [
        (features, "benign" if label == "benign" else "known_attack")
        for features, label in source["train"] if label != family
    ]
    if {label for _, label in training} != {"benign", "known_attack"}:
        raise ValueError("source lacks known-attack or benign support")
    train_x, train_y = arrays(choose(training, BUDGETS["train"], seed))
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=500, random_state=seed))
    model.fit(train_x, train_y)
    cal_x, _ = arrays(choose(source["calibration"], BUDGETS["calibration"], seed))
    cal_prob = model.predict_proba(cal_x)
    attack_column = list(model.classes_).index("known_attack")
    gate_budget = len(cal_prob) // 200
    gate_threshold = np.sort(cal_prob[:, attack_column])[-gate_budget - 1]
    gate_cal = cal_prob[:, attack_column] > gate_threshold
    benign_distance = LedoitWolf().fit(train_x[train_y == "benign"]) if score == "distance" else None
    novelty_cal = (
        benign_distance.mahalanobis(cal_x) if benign_distance is not None
        else 1 - cal_prob.max(axis=1)
    )
    remaining = len(cal_prob) // 100 - int(gate_cal.sum())
    candidates = np.sort(novelty_cal[~gate_cal])
    novelty_threshold = candidates[-remaining - 1]

    picked = choose(target["external"], BUDGETS["external"], seed)
    eligible = [row for row in picked if row[1] in ("benign", *FAMILIES)]
    test_x, y = arrays(eligible)
    prob = model.predict_proba(test_x)
    novelty = (
        benign_distance.mahalanobis(test_x) if benign_distance is not None
        else 1 - prob.max(axis=1)
    )
    rejected = novelty > novelty_threshold
    gate = prob[:, attack_column] > gate_threshold
    pred = np.where(rejected, "UNKNOWN", np.where(gate, "known_attack", "benign"))
    benign = y == "benign"
    unseen = y == family
    if not unseen.any() or not benign.any():
        raise ValueError(f"target lacks held-out or benign support: {family}")
    metrics = {
        "seed": seed, "held_out": family, "target_known_comparator": known,
        "eligible": len(eligible), "excluded_unmapped": len(picked) - len(eligible),
        "unknown_count": int(unseen.sum()),
        "unknown_rejected": int((pred[unseen] == "UNKNOWN").sum()),
        "strict_unknown_recall": float((pred[unseen] == "UNKNOWN").mean()),
        "unknown_any_alert_recall": float((pred[unseen] != "benign").mean()),
        "unknown_auroc": roc_auc_score(unseen, novelty),
        "unknown_ap": average_precision_score(unseen, novelty),
        "benign_unknown_fpr": float((pred[benign] == "UNKNOWN").mean()),
        "benign_total_alert_fpr": float((pred[benign] != "benign").mean()),
        "source_total_alert_fpr": float((gate_cal | (novelty_cal > novelty_threshold)).mean()),
        "known_gate_threshold": float(gate_threshold),
        "novelty_threshold": float(novelty_threshold),
    }


    return metrics, y, pred


def paired_transitions(source, target, family, seed):
    msp, labels, before = evaluate_fold(source, target, family, seed, "msp")
    distance, paired_labels, after = evaluate_fold(source, target, family, seed, "distance")
    if not np.array_equal(labels, paired_labels):
        raise ValueError("paired target label order differs")
    decisions = ("benign", "known_attack", "UNKNOWN")
    matrices = {}
    for cohort, mask in (("benign", labels == "benign"), ("held_out", labels == family)):
        matrix = [
            [int(np.count_nonzero(mask & (before == old) & (after == new))) for new in decisions]
            for old in decisions
        ]
        if sum(map(sum, matrix)) != int(mask.sum()):
            raise ValueError("transition count does not match cohort size")
        matrices[cohort] = matrix
    return {"msp": msp, "distance": distance, "transitions": matrices}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("unsw", type=Path)
    parser.add_argument("ton", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--score", choices=("msp", "distance"), default="msp")
    parser.add_argument("--paired-transitions", action="store_true")
    args = parser.parse_args()
    unsw, ua = load(args.unsw, ("2015-01-23", "2015-02-01"), 0.06, family_labels=True)
    print("UNSW scanned", flush=True)
    ton, ta = load(args.ton, ("2019-04-26", "2019-04-27"), 0.006, family_labels=True)
    if (ua["rows"], ta["rows"]) != (2_365_424, 27_520_260):
        raise ValueError("unexpected full asset row count")
    results = [
        {"direction": direction, **(paired_transitions(source[seed], target[seed], family, seed)
                                    if args.paired_transitions else
                                    run_fold(source[seed], target[seed], family, seed, args.score))}
        for direction, source, target in (("UNSW-to-TON", unsw, ton), ("TON-to-UNSW", ton, unsw))
        for family in FAMILIES
        for seed in SEEDS
    ]
    args.out.write_text(json.dumps({"scope": "shared publisher labels; temporal exploratory pilot",
                                    "novelty_score": "paired" if args.paired_transitions else args.score,
                                    "audit": {"UNSW": ua, "TON": ta},
                                    "results": results}, indent=2) + "\n")


if __name__ == "__main__":
    main()
