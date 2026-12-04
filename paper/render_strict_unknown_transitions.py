"""Validate paired decision matrices and render aggregate transition rates."""

import argparse
import json
from math import isclose
from pathlib import Path
from statistics import mean

from render_strict_unknown import DIRECTIONS, FAMILIES, ROOT, SEEDS, load_paired


def verify_matrix(matrix, cohort, msp, distance):
    if len(matrix) != 3 or any(
        len(row) != 3 or any(type(value) is not int or value < 0 for value in row)
        for row in matrix
    ):
        raise ValueError("expected a 3 by 3 matrix of counts")
    row_counts = list(map(sum, matrix))
    column_counts = list(map(sum, zip(*matrix)))
    total = sum(row_counts)
    if total <= 0 or (cohort == "held_out" and total != msp["unknown_count"]):
        raise ValueError("invalid cohort size")
    for counts, reference in ((row_counts, msp), (column_counts, distance)):
        metrics = (
            ("benign_unknown_fpr", "benign_total_alert_fpr") if cohort == "benign"
            else ("strict_unknown_recall", "unknown_any_alert_recall")
        )
        rates = counts[2] / total, (counts[1] + counts[2]) / total
        if not all(isclose(rate, reference[key], abs_tol=1e-12, rel_tol=0)
                   for rate, key in zip(rates, metrics)):
            raise ValueError("matrix margins disagree with reference metrics")
    return total


def load_verified_transitions(paired, runs):
    msp, distance = load_paired(runs).values()
    rows = json.loads(paired.read_text(encoding="utf-8"))["results"]
    keyed = {(row["direction"], row["msp"]["held_out"], row["msp"]["seed"]): row for row in rows}
    if len(rows) != len(msp) or keyed.keys() != msp.keys():
        raise ValueError("missing or repeated paired folds")
    for key, row in keyed.items():
        for method, archive in (("msp", msp), ("distance", distance)):
            reference = archive[key]
            for field in reference.keys() - {"direction"}:
                expected, observed = reference[field], row[method][field]
                matches = (
                    isclose(expected, observed, abs_tol=1e-12, rel_tol=0)
                    if isinstance(expected, float) else expected == observed
                )
                if not matches:
                    raise ValueError(f"{key} {method} differs in {field}")
        for cohort in ("benign", "held_out"):
            verify_matrix(row["transitions"][cohort], cohort, msp[key], distance[key])
    return keyed


def combination_rates(keyed, direction, family, combine):
    recalls = []
    false_alerts = []
    for seed in SEEDS:
        transitions = keyed[direction, family, seed]["transitions"]
        held_out = transitions["held_out"]
        benign = transitions["benign"]
        recalls.append(sum(
            held_out[old][new] for old in range(3) for new in range(3)
            if combine((old == 2, new == 2))
        ) / sum(map(sum, held_out)))
        false_alerts.append(sum(
            benign[old][new] for old in range(3) for new in range(3)
            if combine((old != 0, new != 0))
        ) / sum(map(sum, benign)))
    return mean(recalls), mean(false_alerts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paired", type=Path)
    parser.add_argument("--runs", type=Path, default=ROOT / "runs")
    args = parser.parse_args()
    keyed = load_verified_transitions(args.paired, args.runs)

    print("# Paired decision transitions")
    print()
    print("Both scores are evaluated on identically ordered destination samples.")
    print("Rates use the entire named cohort within each seed and then average")
    print("the three seed-level rates. The columns show selected transitions,")
    print("with MSP as the starting decision and distance as the final decision.")
    print()
    print("| Direction | Held out | Cohort | Known attack to UNKNOWN | UNKNOWN to known attack | No alert to any alert | Any alert to no alert |")
    print("| --- | --- | --- | ---: | ---: | ---: | ---: |")
    for direction in DIRECTIONS:
        for family in FAMILIES:
            for cohort in ("benign", "held_out"):
                rates = []
                for seed in SEEDS:
                    matrix = keyed[direction, family, seed]["transitions"][cohort]
                    total = sum(map(sum, matrix))
                    rates.append([
                        matrix[1][2] / total, matrix[2][1] / total,
                        sum(matrix[0][1:]) / total, (matrix[1][0] + matrix[2][0]) / total,
                    ])
                cells = [f"{mean(values):.2%}" for values in zip(*rates)]
                print("| " + " | ".join([direction, family, cohort, *cells]) + " |")


    print()
    print("## Shared and method-specific failures")
    print()
    print("For benign flows, failure is any alert. For held-out family flows,")
    print("failure is any outcome other than UNKNOWN. Each row partitions its")
    print("cohort into four categories. Rates average the three seeds equally.")
    print()
    print("| Direction | Held out | Cohort | Both fail | MSP only fails | Distance only fails | Neither fails |")
    print("| --- | --- | --- | ---: | ---: | ---: | ---: |")
    for direction in DIRECTIONS:
        for family in FAMILIES:
            for cohort, failing in (("benign", {1, 2}), ("held_out", {0, 1})):
                rates = []
                for seed in SEEDS:
                    matrix = keyed[direction, family, seed]["transitions"][cohort]
                    counts = [0, 0, 0, 0]
                    for old, row in enumerate(matrix):
                        for new, count in enumerate(row):
                            category = (old not in failing) * 2 + (new not in failing)
                            counts[category] += count
                    total = sum(counts)
                    rates.append([count / total for count in counts])
                cells = [f"{mean(values):.2%}" for values in zip(*rates)]
                print("| " + " | ".join([direction, family, cohort, *cells]) + " |")


    print()
    print("## Agreement and union of fixed decisions")
    print()
    print("Agreement requires both methods to alert and both to label UNKNOWN")
    print("for a strict UNKNOWN decision. Union requires either method for")
    print("each outcome. Rates average seeds equally. No thresholds are refit.")
    print()
    print("| Direction | Held out | Rule | Strict UNKNOWN recall | Total benign FPR |")
    print("| --- | --- | --- | ---: | ---: |")
    for direction in DIRECTIONS:
        for family in FAMILIES:
            for label, combine in (("Agreement", all), ("Union", any)):
                recall, false_alert = combination_rates(keyed, direction, family, combine)
                print(f"| {direction} | {family} | {label} | {recall:.2%} | {false_alert:.2%} |")


if __name__ == "__main__":
    main()
