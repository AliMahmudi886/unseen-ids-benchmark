import argparse
import json
from pathlib import Path
from statistics import mean

FAMILIES = (
    "Analysis", "Backdoor", "DoS", "Exploits", "Fuzzers", "Generic",
    "Reconnaissance", "Shellcode", "Worms",
)


def summarize(directory: Path) -> dict:
    results = []
    seed = None
    target_size = None
    for family in FAMILIES:
        path = directory / f"uq-temporal-pilot-holdout-{family.lower()}.json"
        run = json.loads(path.read_text(encoding="utf-8"))
        if run["hold_out_family"] != family or run["held_out_source_rows"] <= 0:
            raise ValueError(f"{path}: expected an actual source-family exclusion")
        if seed is None:
            seed, target_size = run["seed"], run["n_test"]
        if (seed, target_size) != (run["seed"], run["n_test"]):
            raise ValueError(f"{path}: inconsistent seed or target sample size")
        calibration = run["source_calibration"]
        counts = calibration["target_attacks_by_family"][family]
        results.append({
            "family": family,
            "target_count": counts["total"],
            "fixed_detections": counts["detected_fixed"],
            "calibrated_detections": counts["detected_source_calibrated"],
            "fixed_recall": counts["detected_fixed"] / counts["total"],
            "calibrated_recall": counts["detected_source_calibrated"] / counts["total"],
            "source_calibration_fpr": calibration["source_calibration_fpr"],
            "calibrated_target_benign_fpr": calibration["target_benign_fpr"],
        })
    return {
        "scope": "exploratory temporal binary alerts, one seed and one release",
        "seed": seed,
        "target_size": target_size,
        "macro_fixed_recall": mean(row["fixed_recall"] for row in results),
        "macro_calibrated_recall": mean(row["calibrated_recall"] for row in results),
        "folds": results,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Aggregate nine temporal family holdouts.")
    parser.add_argument("run_directory", nargs="+", type=Path)
    args = parser.parse_args()
    summaries = [summarize(path) for path in args.run_directory]
    if len({summary["seed"] for summary in summaries}) != len(summaries):
        parser.error("each run directory must correspond to a distinct seed")
    if len(summaries) == 1:
        print(json.dumps(summaries[0], indent=2))
    else:
        print(json.dumps({
            "scope": "sampling sensitivity on shared temporal blocks",
            "mean_macro_fixed_recall": mean(s["macro_fixed_recall"] for s in summaries),
            "mean_macro_calibrated_recall": mean(s["macro_calibrated_recall"] for s in summaries),
            "seeds": summaries,
        }, indent=2))
