"""Plot strict UNKNOWN recall and destination benign false-alert rates."""

import argparse
from pathlib import Path
from statistics import mean

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from render_alert_burden import save_svg
from render_strict_unknown import DIRECTIONS, FAMILIES, ROOT, SEEDS, load_paired, paired_differences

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


def plot_paired(reports):
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.8), sharey=True, layout="constrained")
    fig.suptitle("Paired differences in destination UNKNOWN detection", fontweight="bold")
    first, second = reports.values()
    cases = [(direction, family) for direction in DIRECTIONS for family in FAMILIES]
    labels = ["UNSW → TON · DoS", "UNSW → TON · Backdoor",
              "TON → UNSW · DoS", "TON → UNSW · Backdoor"]
    for axis, (title, metric) in zip(axes, PANELS):
        axis.set_title(title, fontsize=11)
        axis.axvline(0, color="#414b59", linestyle="--", linewidth=1)
        for index, (direction, family) in enumerate(cases):
            values = paired_differences(first, second, direction, family, metric)
            average = mean(values)
            color = "#187675" if direction == DIRECTIONS[0] else "#a15016"
            axis.errorbar(average, index,
                          xerr=[[average - min(values)], [max(values) - average]],
                          fmt="o" if direction == DIRECTIONS[0] else "s", color=color, capsize=4)
        axis.set_xlim(-105, 105)
        axis.set_xticks([-100, -50, 0, 50, 100])
        axis.grid(axis="x", alpha=0.25)
        axis.set_axisbelow(True)
        axis.spines[["top", "right"]].set_visible(False)
    axes[0].set_yticks(range(len(labels)), labels)
    axes[0].invert_yaxis()
    fig.supxlabel("Benign distance minus MSP (percentage points)")
    return fig


def plot_benign_routing(reports):
    fig, axes = plt.subplots(2, 2, figsize=(9, 5), sharex=True, layout="constrained")
    fig.suptitle("False-alert routing per 1,000 benign destination flows", fontweight="bold")
    for direction, label, row_axes in zip(DIRECTIONS, ("UNSW → TON", "TON → UNSW"), axes):
        for family, family_label, axis in zip(FAMILIES, ("DoS", "Backdoor"), row_axes):
            axis.set_title(f"{label} · {family_label}", loc="left")
            for index, report in enumerate(reports.values()):
                folds = [report[direction, family, seed] for seed in SEEDS]
                unknown = 1000 * mean(fold["benign_unknown_fpr"] for fold in folds)
                total = 1000 * mean(fold["benign_total_alert_fpr"] for fold in folds)
                axis.barh(index, unknown, color="#187675", label="UNKNOWN" if index == 0 else None)
                axis.barh(index, total - unknown, left=unknown, color="#e5a84b",
                          label="Known attack" if index == 0 else None)
                axis.annotate(f"{total:.0f}", (total, index), xytext=(5, 0),
                              textcoords="offset points", va="center")
            axis.set_yticks([0, 1], ["MSP", "Benign distance"])
            axis.invert_yaxis()
            axis.set_xlim(0, 1000)
            axis.set_xticks(range(0, 1001, 250))
            axis.grid(axis="x", alpha=0.25)
            axis.set_axisbelow(True)
            axis.spines[["top", "right"]].set_visible(False)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside lower center", ncols=2, frameon=False)
    for axis in axes[-1]:
        axis.set_xlabel("False alerts per 1,000 benign flows")
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, default=ROOT / "runs")
    parser.add_argument("--output", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--paired", action="store_true", help="plot within-seed differences")
    mode.add_argument("--benign-routing", action="store_true", help="plot false alerts by final category")
    args = parser.parse_args()
    matplotlib.rcParams["svg.hashsalt"] = "unseen-ids-strict-unknown-tradeoff"
    reports = load_paired(args.runs)
    if args.benign_routing:
        figure, filename = plot_benign_routing(reports), "strict_unknown_benign_routing.svg"
    elif args.paired:
        figure, filename = plot_paired(reports), "strict_unknown_paired.svg"
    else:
        figure, filename = plot_tradeoff(reports), "strict_unknown_tradeoff.svg"
    save_svg(figure, args.output or ROOT / "paper/figures" / filename)


if __name__ == "__main__":
    main()
