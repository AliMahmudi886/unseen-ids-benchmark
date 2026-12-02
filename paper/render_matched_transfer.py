"""Render the paper's matched-transfer table from the saved aggregate."""

import argparse
import json
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
METRICS = ("attack_prevalence", "auroc", "ap", "fpr", "recall")


def operating_metrics(panel):
    counts = panel["confusion"]
    tp, fp, tn, fn = (counts[key] for key in ("tp", "fp", "tn", "fn"))
    total = tp + fp + tn + fn
    if total != panel["n"] or total <= 0 or min(tp, fp, tn, fn) < 0:
        raise ValueError("confusion counts do not reconcile with test size")
    alerts = tp + fp
    precision = tp / alerts if alerts else None
    return precision, 1000 * alerts / total


def common_prevalence_metrics(panels, prevalence):
    volumes = []
    precisions = []
    for panel in panels:
        true_alert_rate = prevalence * panel["recall"]
        false_alert_rate = (1 - prevalence) * panel["fpr"]
        alert_rate = true_alert_rate + false_alert_rate
        volumes.append(1000 * alert_rate)
        if alert_rate:
            precisions.append(true_alert_rate / alert_rate)
    precision = mean(precisions) if len(precisions) == len(panels) else None
    return mean(volumes), precision


def precision_lift(panels):
    ratios = []
    for panel in panels:
        precision, _ = operating_metrics(panel)
        prevalence = panel["attack_prevalence"]
        if precision is None or prevalence <= 0:
            return None
        ratios.append(precision / prevalence)
    return mean(ratios)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, default=ROOT / "runs")
    args = parser.parse_args()
    report = json.loads((args.runs / "uq-matched-transfer.json").read_text(encoding="utf-8"))
    directions = ("UNSW-to-TON", "TON-to-UNSW")
    expected = {(direction, seed) for direction in directions for seed in (17, 31, 73)}
    rows = report["results"]
    if len(rows) != len(expected) or {(row["direction"], row["seed"]) for row in rows} != expected:
        raise ValueError("expected exactly one record per direction and seed")

    print("# Matched transfer")
    print()
    print("The source aggregate is `runs/uq-matched-transfer.json`.")
    print("Generate it using the [reproduction guide](reproduction.md).")
    print("Cells report the")
    print("mean and observed range across seeds 17, 31 and 73. These ranges describe")
    print("sampling sensitivity and do not estimate independent-capture uncertainty.")
    print("AP is average precision. Prevalence is the positive-class fraction.")
    print("FPR uses benign flows as its denominator and recall uses attack flows.")
    print("Precision uses alerted flows as its denominator. Alerts per 1,000")
    print("uses all test flows and reflects this panel's sampled prevalence.")
    print("Precision is unavailable if any seed produces no alerts.")
    print()
    print("| Direction | Test panel | Prevalence | AUROC | AP | FPR | Recall | Precision | Alerts per 1,000 |")
    print("| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for direction in directions:
        runs = [row for row in rows if row["direction"] == direction]
        for panel in ("within", "external"):
            cells = []
            for metric in METRICS:
                values = [run[panel][metric] for run in runs]
                cells.append(f"{mean(values):.5f} [{min(values):.5f}, {max(values):.5f}]")
            precision, volume = zip(*(operating_metrics(run[panel]) for run in runs))
            cells.append(
                "Unavailable" if None in precision
                else f"{mean(precision):.5f} [{min(precision):.5f}, {max(precision):.5f}]"
            )
            cells.append(f"{mean(volume):.2f} [{min(volume):.2f}, {max(volume):.2f}]")
            print("| " + " | ".join([direction, panel, *cells]) + " |")


    print()
    print("## Alert burden at common hypothetical prevalences")
    print()
    print("For each destination fold, hold recall and benign FPR fixed at their")
    print("observed values. Reweight attack alerts by prevalence and false alerts")
    print("by its complement. Compute ratios per seed before averaging equally.")
    print("These scenarios model only a change in class proportions.")
    print()
    print("| Direction | Hypothetical attack prevalence | Alerts per 1,000 | Precision |")
    print("| --- | ---: | ---: | ---: |")
    for prevalence in (0.01, 0.05, 0.10):
        for direction in directions:
            panels = [row["external"] for row in rows if row["direction"] == direction]
            volume, precision = common_prevalence_metrics(panels, prevalence)
            precision_label = f"{precision:.2%}" if precision is not None else "Unavailable"
            print(f"| {direction} | {prevalence:.0%} | {volume:.2f} | {precision_label} |")


    print()
    print("## Benign FPR limits for illustrative precision targets")
    print()
    print("Assume 1% attack prevalence and hold each destination fold's recall")
    print("fixed. For prevalence p, recall r and a desired precision q, the")
    print("maximum benign FPR is p * r * (1 - q) / ((1 - p) * q).")
    print("Cells average the resulting limits across seeds. These are")
    print("conditional requirements, with no change to the tested thresholds.")
    print()
    print("| Direction | Observed benign FPR | FPR limit for 10% precision | FPR limit for 25% precision | FPR limit for 50% precision |")
    print("| --- | ---: | ---: | ---: | ---: |")
    prevalence = 0.01
    for direction in directions:
        panels = [row["external"] for row in rows if row["direction"] == direction]
        recall = mean(panel["recall"] for panel in panels)
        observed = mean(panel["fpr"] for panel in panels)
        limits = [
            prevalence * recall * (1 - target) / ((1 - prevalence) * target)
            for target in (0.10, 0.25, 0.50)
        ]
        print("| " + " | ".join([direction, f"{observed:.2%}", *(f"{limit:.3%}" for limit in limits)]) + " |")


    print()
    print("## Uniform alerts at the same alert volume")
    print()
    print("For each evaluation fold, a uniform sample of the same number of")
    print("alerts has expected precision equal to attack prevalence and")
    print("expected attack recall equal to the alerted fraction of test flows.")
    print("The baseline is analytical and uses test labels only for evaluation.")
    print("Precision lift is the mean of per-seed model-to-baseline ratios.")
    print()
    print("| Direction | Test panel | Model precision | Uniform precision | Model recall | Uniform recall | Precision lift |")
    print("| --- | --- | ---: | ---: | ---: | ---: | ---: |")
    for direction in directions:
        for panel_name in ("within", "external"):
            panels = [row[panel_name] for row in rows if row["direction"] == direction]
            precision, volume = zip(*(operating_metrics(panel) for panel in panels))
            prevalence = [panel["attack_prevalence"] for panel in panels]
            recall = mean(panel["recall"] for panel in panels)
            model_precision = "Unavailable"
            if None not in precision:
                model_precision = f"{mean(precision):.2%}"
            ratio = precision_lift(panels)
            lift = f"{ratio:.3f}x" if ratio is not None else "Unavailable"
            print(
                f"| {direction} | {panel_name} | {model_precision} | {mean(prevalence):.2%} | "
                f"{recall:.2%} | {mean(volume) / 1000:.2%} | {lift} |"
            )


if __name__ == "__main__":
    main()
