"""Paired defensive evaluation of frozen alert thresholds."""

from collections.abc import Iterable
from dataclasses import dataclass
from math import isfinite, isnan

from .calibration import Thresholds


@dataclass(frozen=True)
class EvaluationScore:
    family: str
    novelty: float
    known_alert: bool = False


@dataclass(frozen=True)
class AlertCounts:
    benign_total: int
    benign_alerts: int
    unknown_total: int
    unknown_rejections: int
    unknown_any_alerts: int

    @property
    def false_positive_rate(self) -> float:
        return self.benign_alerts / self.benign_total

    @property
    def strict_unknown_recall(self) -> float:
        return self.unknown_rejections / self.unknown_total


def evaluate_pair(
    rows: Iterable[EvaluationScore],
    thresholds: Thresholds,
    *,
    unknown_family: str,
    benign_family: str = "benign",
) -> dict[str, AlertCounts]:
    if not unknown_family.strip() or not benign_family.strip() or unknown_family == benign_family:
        raise ValueError("benign and held-out families must be distinct and nonempty")
    cutoffs = {"pooled": thresholds.pooled, "worst_group": thresholds.worst_group}
    if any(isnan(value) for value in cutoffs.values()):
        raise ValueError("thresholds cannot be NaN")
    counters = {name: [0, 0, 0] for name in cutoffs}
    benign_total = unknown_total = 0
    for row in rows:
        if not row.family.strip() or not isfinite(row.novelty):
            raise ValueError("evaluation requires a family and finite novelty score")
        benign = row.family == benign_family
        unknown = row.family == unknown_family
        benign_total += benign
        unknown_total += unknown
        for name, cutoff in cutoffs.items():
            rejected = row.novelty > cutoff
            alert = rejected or row.known_alert
            counts = counters[name]
            counts[0] += benign and alert
            counts[1] += unknown and rejected
            counts[2] += unknown and alert
    if not benign_total or not unknown_total:
        raise ValueError("target fold needs both benign and held-out-family rows")
    return {
        name: AlertCounts(benign_total, false_alerts, unknown_total, rejected, alerted)
        for name, (false_alerts, rejected, alerted) in counters.items()
    }
