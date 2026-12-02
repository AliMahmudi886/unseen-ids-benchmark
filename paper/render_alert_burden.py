"""Plot destination alert burden from the matched-transfer aggregate."""

import argparse
from io import StringIO
import json
from pathlib import Path
from statistics import mean

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from render_matched_transfer import ROOT, common_prevalence_metrics, operating_metrics, precision_lift

DIRECTIONS = ("UNSW-to-TON", "TON-to-UNSW")
SEEDS = (17, 31, 73)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, default=ROOT / "runs")
    parser.add_argument("--output", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--common-prevalence", action="store_true")
    mode.add_argument("--uniform-reference", action="store_true")
    args = parser.parse_args()
    report = json.loads((args.runs / "uq-matched-transfer.json").read_text(encoding="utf-8"))
    rows = report["results"]
    by_fold = {(row["direction"], row["seed"]): row["external"] for row in rows}
    expected = {(direction, seed) for direction in DIRECTIONS for seed in SEEDS}
    if len(rows) != len(expected) or by_fold.keys() != expected:
        raise ValueError("expected exactly one record per direction and seed")

    matplotlib.rcParams["svg.hashsalt"] = "unseen-ids-alert-burden"
    if args.uniform_reference:
        fig = plot_uniform_reference(rows)
        filename = "uniform_alert_comparison.svg"
    elif args.common_prevalence:
        fig = plot_common_prevalence(by_fold)
        filename = "alert_burden_common_prevalence.svg"
    else:
        fig = plot_observed(by_fold)
        filename = "alert_burden.svg"
    output = args.output or ROOT / "paper/figures" / filename
    save_svg(fig, output)


def save_svg(fig, output):
    svg = StringIO()
    fig.savefig(svg, format="svg", metadata={"Date": None})
    lines = (line.rstrip() for line in svg.getvalue().splitlines())
    output.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def plot_common_prevalence(by_fold):
    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="constrained")
    fig.suptitle("Destination alerts at common hypothetical attack prevalences", fontweight="bold")
    prevalences = (0.01, 0.05, 0.10)
    styles = (
        ("UNSW → TON", "#187675", "o", "-"),
        ("TON → UNSW", "#a15016", "s", "--"),
    )
    for direction, (label, color, marker, linestyle) in zip(DIRECTIONS, styles):
        panels = [by_fold[direction, seed] for seed in SEEDS]
        volume, precision = zip(*(common_prevalence_metrics(panels, p) for p in prevalences))
        if None in precision:
            raise ValueError("precision requires alerts in every scenario")
        for axis, values in zip(axes, (volume, [100 * value for value in precision])):
            axis.plot([100 * p for p in prevalences], values, label=label, color=color,
                      marker=marker, linestyle=linestyle)

    for axis, title, ymax in zip(axes, ("Alerts per 1,000 flows", "Alert precision (%)"), (700, 4.5)):
        axis.set_title(title, loc="left")
        axis.set_xlabel("Hypothetical attack prevalence")
        axis.set_xticks([1, 5, 10], ["1%", "5%", "10%"])
        axis.set_ylim(0, ymax)
        axis.grid(axis="y", alpha=0.25)
        axis.spines[["top", "right"]].set_visible(False)
    axes[0].legend(loc="lower right", frameon=False)
    return fig


def plot_uniform_reference(rows):
    fig, axis = plt.subplots(figsize=(8, 3.8), layout="constrained")
    fig.suptitle("Model precision relative to equal-volume random alerts", fontweight="bold")
    axis.axvline(1, color="#414b59", linestyle="--", label="Random reference (1×)")
    for index, direction in enumerate(DIRECTIONS):
        direction_rows = [row for row in rows if row["direction"] == direction]
        source, target = (
            precision_lift([row[panel] for row in direction_rows])
            for panel in ("within", "external")
        )
        if source is None or target is None or min(source, target) <= 0:
            raise ValueError("the logarithmic plot requires positive precision lift")
        axis.plot([target, source], [index, index], color="#a6adb7", zorder=1)
        for value, label, color, marker in (
            (source, "Source test", "#187675", "o"),
            (target, "Destination test", "#a15016", "s"),
        ):
            axis.scatter(value, index, marker=marker, color=color, s=60, zorder=2,
                         label=label if index == 0 else None)
            axis.annotate(f"{value:.3f}×", (value, index), xytext=(0, 9),
                          textcoords="offset points", ha="center", color=color)
    axis.set_xscale("log")
    axis.set_xlim(0.13, 14)
    axis.set_xticks([0.2, 0.5, 1, 2, 5, 10], ["0.2×", "0.5×", "1×", "2×", "5×", "10×"])
    axis.set_yticks(range(len(DIRECTIONS)), ("UNSW → TON", "TON → UNSW"))
    axis.set_ylim(1.48, -0.5)
    axis.set_xlabel("Model precision ÷ expected random precision (log scale)")
    axis.grid(axis="x", alpha=0.25)
    axis.spines[["top", "right"]].set_visible(False)
    axis.legend(loc="upper center", bbox_to_anchor=(0.5, -0.22), ncols=3, frameon=False)
    return fig


def plot_observed(by_fold):
    fig, axis = plt.subplots(figsize=(8, 3.6), layout="constrained")
    fig.suptitle("Destination alert burden by transfer direction", fontweight="bold")
    for index, direction in enumerate(DIRECTIONS):
        panels = [by_fold[direction, seed] for seed in SEEDS]
        precision, volumes = zip(*(operating_metrics(panel) for panel in panels))
        if None in precision:
            raise ValueError("alert precision requires alerts in every fold")
        true_alerts = mean(1000 * p["confusion"]["tp"] / p["n"] for p in panels)
        total = mean(volumes)
        axis.barh(index, true_alerts, color="#187675", label="Attack alerts" if index == 0 else None)
        axis.barh(index, total - true_alerts, left=true_alerts, color="#e5a84b",
                  label="False alerts" if index == 0 else None)
        axis.errorbar(total, index, xerr=[[total - min(volumes)], [max(volumes) - total]],
                      color="#263448", fmt="none", capsize=4, zorder=3)
        axis.annotate(f"{total:.0f} alerts\n{mean(precision):.1%} precision",
                      (max(volumes), index), xytext=(9, 0), textcoords="offset points", va="center")

    axis.set_yticks(range(len(DIRECTIONS)), ("UNSW → TON", "TON → UNSW"))
    axis.invert_yaxis()
    axis.set_xlim(0, 750)
    axis.set_xlabel("Alerts per 1,000 destination test flows")
    axis.grid(axis="x", alpha=0.25)
    axis.set_axisbelow(True)
    axis.spines[["top", "right"]].set_visible(False)
    axis.legend(loc="upper center", bbox_to_anchor=(0.5, 1.18), ncols=2, frameon=False)
    return fig


if __name__ == "__main__":
    main()
