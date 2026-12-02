"""Render paired strict UNKNOWN results from frozen experiment outputs."""

import argparse
import json
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
DIRECTIONS = ("UNSW-to-TON", "TON-to-UNSW")
FAMILIES = ("dos", "backdoor")
SEEDS = (17, 31, 73)
INPUTS = {
    "Maximum softmax uncertainty": "uq-strict-unknown-transfer.json",
    "Benign distance": "uq-strict-unknown-transfer-benign-distance.json",
}
METRICS = (
    "strict_unknown_recall", "unknown_any_alert_recall", "unknown_auroc",
    "unknown_ap", "benign_unknown_fpr", "benign_total_alert_fpr",
)


def load(directory, filename):
    rows = json.loads((directory / filename).read_text(encoding="utf-8"))["results"]
    keyed = {(row["direction"], row["held_out"], row["seed"]): row for row in rows}
    expected = {(d, f, s) for d in DIRECTIONS for f in FAMILIES for s in SEEDS}
    if len(rows) != len(expected) or keyed.keys() != expected:
        raise ValueError(f"{filename} has missing or repeated folds")
    for row in rows:
        if not (
            0 < row["unknown_count"] < row["eligible"]
            and 0 <= row["source_total_alert_fpr"] <= 0.01
            and abs(row["strict_unknown_recall"] - row["unknown_rejected"] / row["unknown_count"]) < 1e-12
            and row["strict_unknown_recall"] <= row["unknown_any_alert_recall"]
            and row["benign_unknown_fpr"] <= row["benign_total_alert_fpr"]
        ):
            raise ValueError(f"{filename} has inconsistent fold metrics")
    return keyed


def load_paired(directory):
    reports = {method: load(directory, filename) for method, filename in INPUTS.items()}
    first, second = reports.values()
    for key in first:
        for field in ("eligible", "excluded_unmapped", "unknown_count", "known_gate_threshold"):
            if first[key][field] != second[key][field]:
                raise ValueError(f"paired fold {key} disagrees on {field}")
    return reports


def paired_differences(first, second, direction, family, metric):
    return [
        100 * (second[direction, family, seed][metric] - first[direction, family, seed][metric])
        for seed in SEEDS
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, default=ROOT / "runs")
    args = parser.parse_args()
    reports = load_paired(args.runs)
    first, second = reports.values()

    print("# Strict UNKNOWN transfer")
    print()
    for method, filename in INPUTS.items():
        print(f"- {method} uses `runs/{filename}`.")
    print()
    print("Generate both aggregates using the [reproduction guide](reproduction.md).")
    print("Cells show the mean [minimum, maximum] over three sampling seeds.")
    print("Strict recall counts explicit UNKNOWN outcomes among held-out family flows.")
    print("Any-alert recall also counts known-attack alerts on those flows.")
    print("Both FPR columns use benign destination flows as the denominator.")
    print("AUROC and average precision are recorded novelty ranking metrics.")
    print("UNKNOWN prevalence is the held-out family share of the eligible target")
    print("panel. It gives the AP of a constant score on the same panel.")
    print("The ranges describe seed sensitivity within the same benchmark contexts.")
    print()
    print("| Direction | Held out | Method | UNKNOWN prevalence | Strict recall | Any-alert recall | AUROC | AP | UNKNOWN FPR | Total FPR |")
    print("| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for direction in DIRECTIONS:
        for family in FAMILIES:
            for method, report in reports.items():
                prevalence = [
                    report[direction, family, seed]["unknown_count"]
                    / report[direction, family, seed]["eligible"]
                    for seed in SEEDS
                ]
                cells = [
                    f"{mean(prevalence):.5f} [{min(prevalence):.5f}, {max(prevalence):.5f}]"
                ]
                for metric in METRICS:
                    values = [report[direction, family, seed][metric] for seed in SEEDS]
                    cells.append(f"{mean(values):.5f} [{min(values):.5f}, {max(values):.5f}]")
                print("| " + " | ".join([direction, family, method, *cells]) + " |")


    print()
    print("## Held-out flows receiving a known-attack alert")
    print()
    print("Known-attack alerts are any alerts minus explicit UNKNOWN decisions.")
    print("Percentages average seeds equally. Counts sum sampled appearances")
    print("across seeds and can count the same underlying flow more than once.")
    print("The last column is benign-distance minus MSP total benign FPR.")
    print()
    print("| Direction | Held out | MSP known alerts | Distance known alerts | FPR difference (pp) |")
    print("| --- | --- | ---: | ---: | ---: |")
    for direction in DIRECTIONS:
        for family in FAMILIES:
            cells = []
            for report in (first, second):
                counts = []
                rates = []
                for seed in SEEDS:
                    row = report[direction, family, seed]
                    support = row["unknown_count"]
                    any_alerts = support * row["unknown_any_alert_recall"]
                    if abs(any_alerts - round(any_alerts)) > 1e-8:
                        raise ValueError("any-alert recall does not reconcile with support")
                    count = round(any_alerts) - row["unknown_rejected"]
                    counts.append(count)
                    rates.append(count / support)
                cells.append(f"{sum(counts)} ({mean(rates):.2%})")
            difference = mean(
                second[direction, family, seed]["benign_total_alert_fpr"]
                - first[direction, family, seed]["benign_total_alert_fpr"]
                for seed in SEEDS
            )
            print("| " + " | ".join([direction, family, *cells, f"{100 * difference:+.2f}"]) + " |")


    print()
    print("## Paired differences across sampling seeds")
    print()
    print("Each cell is benign distance minus MSP in percentage points,")
    print("reported as mean [minimum, maximum] of within-seed differences.")
    print("These descriptive ranges are not confidence intervals.")
    print()
    print("| Direction | Held out | Strict recall difference | UNKNOWN FPR difference | Total FPR difference |")
    print("| --- | --- | ---: | ---: | ---: |")
    for direction in DIRECTIONS:
        for family in FAMILIES:
            cells = []
            for metric in ("strict_unknown_recall", "benign_unknown_fpr", "benign_total_alert_fpr"):
                differences = paired_differences(first, second, direction, family, metric)
                cells.append(
                    f"{mean(differences):+.2f} [{min(differences):+.2f}, {max(differences):+.2f}]"
                )
            print("| " + " | ".join([direction, family, *cells]) + " |")


    print()
    print("## Joint recall and false-alert comparison")
    print()
    print("A method improves both outcomes when strict recall is higher and")
    print("benign FPR is lower in the same seed. The other column includes")
    print("trade-offs and exact ties. Counts are descriptive.")
    print()
    print("| Direction | Held out | Benign FPR definition | Distance better on both | MSP better on both | Neither better on both |")
    print("| --- | --- | --- | ---: | ---: | ---: |")
    for direction in DIRECTIONS:
        for family in FAMILIES:
            recall = paired_differences(first, second, direction, family, "strict_unknown_recall")
            for label, metric in (
                ("UNKNOWN only", "benign_unknown_fpr"),
                ("All alerts", "benign_total_alert_fpr"),
            ):
                differences = paired_differences(first, second, direction, family, metric)
                distance = sum(r > 0 and f < 0 for r, f in zip(recall, differences))
                msp = sum(r < 0 and f > 0 for r, f in zip(recall, differences))
                neither = len(SEEDS) - distance - msp
                print(f"| {direction} | {family} | {label} | {distance} | {msp} | {neither} |")


    print()
    print("## Benign flows routed to the known-attack alert category")
    print()
    print("Final known-attack FPR equals total benign FPR minus UNKNOWN-only")
    print("benign FPR. Each rate uses all benign destination flows.")
    print("Cells average seeds equally. The last column is distance minus MSP.")
    print()
    print("| Direction | Held out | MSP known-attack FPR | Distance known-attack FPR | Difference (pp) |")
    print("| --- | --- | ---: | ---: | ---: |")
    for direction in DIRECTIONS:
        for family in FAMILIES:
            rates = [
                mean(
                    report[direction, family, seed]["benign_total_alert_fpr"]
                    - report[direction, family, seed]["benign_unknown_fpr"]
                    for seed in SEEDS
                )
                for report in (first, second)
            ]
            msp, distance = rates
            print(f"| {direction} | {family} | {msp:.2%} | {distance:.2%} | {100 * (distance - msp):+.2f} |")


if __name__ == "__main__":
    main()
