"""Empirical source-only alert calibration for a frozen defensive detector."""

from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass
from fractions import Fraction
from math import inf, isfinite


@dataclass(frozen=True)
class BenignScore:
    group: str
    novelty: float
    known_alert: bool = False


@dataclass(frozen=True)
class Thresholds:
    pooled: float
    worst_group: float
    group_thresholds: dict[str, float]


def _threshold(rows: list[BenignScore], budget: Fraction) -> float:
    allowed = int(budget * len(rows))
    fixed = sum(row.known_alert for row in rows)
    if fixed > allowed:
        raise ValueError("fixed known-alert gate exceeds the benign alert budget")
    residual = allowed - fixed
    scores = sorted((row.novelty for row in rows if not row.known_alert), reverse=True)
    # With strict greater-than rejection, ties at this order statistic stay accepted.
    return scores[residual] if residual < len(scores) else -inf


def calibrate(
    rows: Iterable[BenignScore],
    *,
    budget: Fraction = Fraction(1, 100),
    min_group_size: int = 1000,
    min_groups: int = 3,
) -> Thresholds:
    """Fit both thresholds on identical benign rows from audited source groups."""
    if not 0 <= budget <= 1 or min_group_size < 1 or min_groups < 1:
        raise ValueError("invalid budget or group support requirement")
    groups: dict[str, list[BenignScore]] = defaultdict(list)
    for row in rows:
        if not row.group.strip() or not isfinite(row.novelty):
            raise ValueError("calibration rows require a group and finite score")
        groups[row.group].append(row)
    if len(groups) < min_groups or any(len(group) < min_group_size for group in groups.values()):
        raise ValueError("insufficient benign calibration group support")
    pooled = _threshold([row for group in groups.values() for row in group], budget)
    thresholds = {name: _threshold(groups[name], budget) for name in sorted(groups)}
    return Thresholds(pooled, max(thresholds.values()), thresholds)
