"""Plot cohort-normalized matrices of paired destination decisions."""

import argparse
from pathlib import Path
from statistics import mean

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from render_alert_burden import save_svg
from render_strict_unknown_transitions import DIRECTIONS, FAMILIES, ROOT, SEEDS, combination_rates, load_verified_transitions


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


def plot_combinations(folds):
    fig, axes = plt.subplots(2, 2, figsize=(8.5, 6), sharex=True, sharey=True,
                             layout="constrained")
    fig.suptitle("Strict UNKNOWN recall and false alerts at frozen thresholds", fontweight="bold")
    for direction, direction_label, row_axes in zip(
        DIRECTIONS, ("UNSW → TON", "TON → UNSW"), axes
    ):
        for family, family_label, axis in zip(FAMILIES, ("DoS", "Backdoor"), row_axes):
            axis.set_title(f"{direction_label} · {family_label}", loc="left")
            points = []
            for method in ("msp", "distance"):
                records = [folds[direction, family, seed][method] for seed in SEEDS]
                points.append((mean(row["strict_unknown_recall"] for row in records),
                               mean(row["benign_total_alert_fpr"] for row in records)))
            points.extend(combination_rates(folds, direction, family, rule) for rule in (all, any))
            styles = (
                ("MSP", "o", "#187675"),
                ("Benign distance", "s", "#a15016"),
                ("Agreement", "v", "#513c85"),
                ("Union", "D", "#263448"),
            )
            for (recall, fpr), (label, marker, color) in zip(points, styles):
                axis.scatter(100 * fpr, 100 * recall, label=label, marker=marker,
                             facecolors="none" if label == "Union" else color,
                             edgecolors=color, linewidths=1.5, s=60)
            axis.set_xlim(0, 100)
            axis.set_ylim(-5, 105)
            axis.set_xticks(range(0, 101, 25))
            axis.set_yticks(range(0, 101, 25))
            axis.grid(alpha=0.25)
            axis.set_axisbelow(True)
            axis.spines[["top", "right"]].set_visible(False)
    for axis in axes[:, 0]:
        axis.set_ylabel("Strict UNKNOWN recall (%)")
    for axis in axes[-1]:
        axis.set_xlabel("Total benign false-positive rate (%)")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside lower center", ncols=4, frameon=False)
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paired", type=Path)
    parser.add_argument("--runs", type=Path, default=ROOT / "runs")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--combinations", action="store_true")
    args = parser.parse_args()
    matplotlib.rcParams["svg.hashsalt"] = "unseen-ids-decision-transitions"
    folds = load_verified_transitions(args.paired, args.runs)
    if args.combinations:
        figure, filename = plot_combinations(folds), "strict_unknown_combinations.svg"
    else:
        figure, filename = plot_transitions(folds), "strict_unknown_transitions.svg"
    save_svg(figure, args.output or ROOT / "paper/figures" / filename)


if __name__ == "__main__":
    main()
