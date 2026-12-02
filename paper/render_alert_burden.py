"""Plot destination alert burden from the matched-transfer aggregate."""

import argparse
from io import StringIO
import json
from pathlib import Path
from statistics import mean

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from render_matched_transfer import ROOT, operating_metrics

DIRECTIONS = ("UNSW-to-TON", "TON-to-UNSW")
SEEDS = (17, 31, 73)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, default=ROOT / "runs")
    parser.add_argument("--output", type=Path, default=ROOT / "paper/figures/alert_burden.svg")
    args = parser.parse_args()
    report = json.loads((args.runs / "uq-matched-transfer.json").read_text(encoding="utf-8"))
    rows = report["results"]
    by_fold = {(row["direction"], row["seed"]): row["external"] for row in rows}
    expected = {(direction, seed) for direction in DIRECTIONS for seed in SEEDS}
    if len(rows) != len(expected) or by_fold.keys() != expected:
        raise ValueError("expected exactly one record per direction and seed")

    matplotlib.rcParams["svg.hashsalt"] = "unseen-ids-alert-burden"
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
    svg = StringIO()
    fig.savefig(svg, format="svg", metadata={"Date": None})
    lines = (line.rstrip() for line in svg.getvalue().splitlines())
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
