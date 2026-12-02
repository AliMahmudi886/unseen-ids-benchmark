"""Render the paper's matched-transfer table from the saved aggregate."""

import argparse
import json
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
METRICS = ("attack_prevalence", "auroc", "ap", "fpr", "recall")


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
    print()
    print("| Direction | Test panel | Prevalence | AUROC | AP | FPR | Recall |")
    print("| --- | --- | ---: | ---: | ---: | ---: | ---: |")
    for direction in directions:
        runs = [row for row in rows if row["direction"] == direction]
        for panel in ("within", "external"):
            cells = []
            for metric in METRICS:
                values = [run[panel][metric] for run in runs]
                cells.append(f"{mean(values):.5f} [{min(values):.5f}, {max(values):.5f}]")
            print("| " + " | ".join([direction, panel, *cells]) + " |")


if __name__ == "__main__":
    main()
