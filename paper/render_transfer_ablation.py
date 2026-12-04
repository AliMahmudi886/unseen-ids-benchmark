"""Summarize paired feature removal against the full-feature reruns."""

import argparse
import json
from pathlib import Path
from statistics import mean

from render_matched_transfer import ROOT, operating_metrics


def paired_deltas(runs):
    source = runs / "uq-matched-transfer-ablation.json"
    records = json.loads(source.read_text(encoding="utf-8"))["results"]
    directions = ("UNSW-to-TON", "TON-to-UNSW")
    seeds = (17, 31, 73)
    features = ("FLOW_DURATION_MILLISECONDS", "IN_BYTES", "IN_PKTS", "OUT_BYTES", "OUT_PKTS")
    metrics = ("auroc", "ap", "recall", "fpr")
    panels = {
        (row["direction"], row["seed"], row["omitted_feature"]): row["external"]
        for row in records
    }
    expected = {
        (direction, seed, feature)
        for direction in directions for seed in seeds for feature in (None, *features)
    }
    if len(records) != len(expected) or panels.keys() != expected:
        raise ValueError("unexpected ablation folds")
    for direction in directions:
        for feature in features:
            differences = {metric: [] for metric in metrics}
            for seed in seeds:
                full = panels[direction, seed, None]
                reduced = panels[direction, seed, feature]
                for panel in (full, reduced):
                    operating_metrics(panel)
                if (full["n"], full["attack_prevalence"]) != (reduced["n"], reduced["attack_prevalence"]):
                    raise ValueError(f"unmatched destination support for {direction}, {seed}, {feature}")
                for metric in metrics:
                    differences[metric].append(100 * (reduced[metric] - full[metric]))
            yield direction, feature, differences


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, default=ROOT / "runs")
    args = parser.parse_args()
    print("# Paired single-feature removal")
    print()
    print("Source aggregate: `runs/uq-matched-transfer-ablation.json`.")
    print("Each cell is mean [minimum, maximum] across three within-seed")
    print("differences in percentage points. Differences are removal minus")
    print("full-feature baseline on the destination panel.")
    print()
    print("Joint improvements count seeds with higher AUROC and lower benign FPR.")
    print("| Direction | Removed feature | AUROC difference | AP difference | Recall difference | Benign FPR difference | Joint improvements |")
    print("| --- | --- | ---: | ---: | ---: | ---: | ---: |")
    for direction, feature, differences in paired_deltas(args.runs):
        cells = [
            f"{mean(values):+.2f} [{min(values):+.2f}, {max(values):+.2f}]"
            for values in differences.values()
        ]
        improved = sum(
            auroc > 0 and fpr < 0
            for auroc, fpr in zip(differences["auroc"], differences["fpr"], strict=True)
        )
        print("| " + " | ".join([direction, feature, *cells, f"{improved}/3"]) + " |")


if __name__ == "__main__":
    main()
