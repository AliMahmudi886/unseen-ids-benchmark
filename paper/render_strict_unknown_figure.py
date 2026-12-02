"""Plot strict UNKNOWN recall and destination benign false-alert rates."""

import argparse
from pathlib import Path
from statistics import mean

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from render_alert_burden import save_svg
from render_strict_unknown import DIRECTIONS, FAMILIES, ROOT, SEEDS, load_paired

PANELS = (
    ("Strict UNKNOWN recall", "strict_unknown_recall"),
    ("UNKNOWN-only benign FPR", "benign_unknown_fpr"),
    ("Total benign FPR", "benign_total_alert_fpr"),
)


def plot_tradeoff(reports):
    fig, axes = plt.subplots(2, 3, figsize=(10, 5.2), sharey=True, layout="constrained")
    fig.suptitle("Strict UNKNOWN detection and false alerts on destination flows", fontweight="bold")
    styles = (("MSP", "#187675", -0.17), ("Benign distance", "#a15016", 0.17))
    for row_index, (direction, row_axes) in enumerate(zip(DIRECTIONS, axes)):
        for axis, (title, metric) in zip(row_axes, PANELS):
            axis.set_title(title, fontsize=11)
            for report, (label, color, offset) in zip(reports.values(), styles):
                for index, family in enumerate(FAMILIES):
                    values = [100 * report[direction, family, seed][metric] for seed in SEEDS]
                    average = mean(values)
                    axis.bar(index + offset, average, width=0.30, color=color,
                             label=label if index == 0 else None)
                    axis.errorbar(index + offset, average,
                                  yerr=[[average - min(values)], [max(values) - average]],
                                  fmt="none", color="#28313c", capsize=3)
            axis.set_xticks(range(len(FAMILIES)), ["DoS", "Backdoor"])
            axis.set_ylim(0, 100)
            axis.set_yticks(range(0, 101, 25))
            axis.grid(axis="y", alpha=0.25)
            axis.set_axisbelow(True)
            axis.spines[["top", "right"]].set_visible(False)
        direction_label = ("UNSW → TON", "TON → UNSW")[row_index]
        row_axes[0].set_ylabel(f"{direction_label}\nRate (%)")
    axes[0, 2].legend(loc="upper left", frameon=False, fontsize=8)
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, default=ROOT / "runs")
    parser.add_argument("--output", type=Path, default=ROOT / "paper/figures/strict_unknown_tradeoff.svg")
    args = parser.parse_args()
    matplotlib.rcParams["svg.hashsalt"] = "unseen-ids-strict-unknown-tradeoff"
    save_svg(plot_tradeoff(load_paired(args.runs)), args.output)


if __name__ == "__main__":
    main()
