"""Plot cohort-normalized matrices of paired destination decisions."""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from render_alert_burden import save_svg
from render_strict_unknown_transitions import DIRECTIONS, FAMILIES, ROOT, SEEDS, load_verified_transitions


def plot_transitions(folds):
    labels = ("No alert", "Known", "UNKNOWN")
    fig, axes = plt.subplots(2, 4, figsize=(12, 6), layout="constrained")
    fig.suptitle("How destination decisions change from MSP to benign distance", fontweight="bold")
    for row_index, (cohort, cohort_label) in enumerate(
        (("benign", "Benign flows"), ("held_out", "Held-out family flows"))
    ):
        for index, (direction, family) in enumerate(
            (direction, family) for direction in DIRECTIONS for family in FAMILIES
        ):
            axis = axes[row_index, index]
            rates = []
            for seed in SEEDS:
                matrix = np.asarray(folds[direction, family, seed]["transitions"][cohort])
                rates.append(100 * matrix / matrix.sum())
            average = np.mean(rates, axis=0)
            heatmap = axis.imshow(average, cmap="Blues", vmin=0, vmax=100)
            title = ("UNSW → TON" if direction == DIRECTIONS[0] else "TON → UNSW")
            family_label = "DoS" if family == "dos" else "Backdoor"
            axis.set_title(f"{title} · {family_label}", fontsize=10)
            for (row, column), value in np.ndenumerate(average):
                axis.text(column, row, f"{value:.1f}", ha="center", va="center",
                          color="white" if value >= 55 else "black")
            axis.set_xticks(range(3), labels, fontsize=8)
            if index == 0:
                axis.set_yticks(range(3), labels, fontsize=8)
            else:
                axis.set_yticks([])
            if index == 0:
                axis.set_ylabel(f"{cohort_label}\nMSP decision")
            if row_index == 1:
                axis.set_xlabel("Benign-distance decision")
    fig.colorbar(heatmap, ax=axes, shrink=0.82, label="Percent of cohort")
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paired", type=Path)
    parser.add_argument("--runs", type=Path, default=ROOT / "runs")
    parser.add_argument("--output", type=Path, default=ROOT / "paper/figures/strict_unknown_transitions.svg")
    args = parser.parse_args()
    matplotlib.rcParams["svg.hashsalt"] = "unseen-ids-decision-transitions"
    save_svg(plot_transitions(load_verified_transitions(args.paired, args.runs)), args.output)


if __name__ == "__main__":
    main()
