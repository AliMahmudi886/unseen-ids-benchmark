"""Plot paired destination changes after removing one feature."""

import argparse
from pathlib import Path
from statistics import mean

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from render_alert_burden import save_svg
from render_transfer_ablation import ROOT, paired_deltas


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, default=ROOT / "runs")
    parser.add_argument("--output", type=Path, default=ROOT / "paper/figures/transfer_ablation.svg")
    args = parser.parse_args()
    matplotlib.rcParams["svg.hashsalt"] = "unseen-ids-transfer-ablation"
    rows = list(paired_deltas(args.runs))
    fig, axes = plt.subplots(1, 2, sharey=True, figsize=(9, 3.8), layout="constrained")
    fig.suptitle("Destination performance after single-feature removal", fontweight="bold")
    for axis, (metric, label) in zip(axes, (("auroc", "AUROC"), ("fpr", "Benign false-positive rate"))):
        axis.set_title(label)
        axis.axvline(0, color="#414b59", linestyle="--", linewidth=1)
        for index, (direction, _, differences) in enumerate(rows):
            reverse = direction == "TON-to-UNSW"
            values = differences[metric]
            average = mean(values)
            axis.errorbar(
                average, index % 5 + (0.15 if reverse else -0.15),
                xerr=[[average - min(values)], [max(values) - average]],
                fmt="s" if reverse else "o", color="#a15016" if reverse else "#187675",
                capsize=3, label=direction if index % 5 == 0 else None,
            )
        axis.set_xlim(-19, 19)
        axis.grid(axis="x", alpha=0.25)
        axis.set_xlabel("Change from full model (percentage points)")
        axis.spines[["top", "right"]].set_visible(False)
    axes[0].set_yticks(range(5), ["Duration", "In bytes", "In packets", "Out bytes", "Out packets"])
    axes[0].invert_yaxis()
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside lower center", ncols=2, frameon=False)
    save_svg(fig, args.output)


if __name__ == "__main__":
    main()
