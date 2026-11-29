"""Fail-closed validation for a precomputed source-only fold manifest."""

from collections.abc import Iterable
from dataclasses import dataclass
from enum import StrEnum


class Role(StrEnum):
    TRAIN = "train"
    SELECT = "select"
    PROBABILITY_CALIBRATION = "probability_calibration"
    ALERT_CALIBRATION = "alert_calibration"
    TEST = "test"


@dataclass(frozen=True)
class Assignment:
    domain: str
    group: str
    record_id: str
    family: str
    role: Role
    duplicate_cluster: str | None = None


def validate_fold(
    rows: Iterable[Assignment],
    *,
    held_out_family: str | None = None,
    target_domain: str | None = None,
) -> None:
    group_roles: dict[tuple[str, str], Role] = {}
    duplicate_roles: dict[str, Role] = {}
    record_ids: set[tuple[str, str]] = set()
    roles: set[Role] = set()
    target_seen = heldout_seen = False
    for row in rows:
        if not isinstance(row.role, Role) or not all(
            value.strip() for value in (row.domain, row.group, row.record_id, row.family)
        ):
            raise ValueError("each assignment requires role, domain, group, record and family")
        key = (row.domain, row.record_id)
        if key in record_ids:
            raise ValueError("record assigned more than once")
        record_ids.add(key)
        if group_roles.setdefault((row.domain, row.group), row.role) != row.role:
            raise ValueError("acquisition group spans roles")
        if row.duplicate_cluster is not None:
            if not row.duplicate_cluster.strip():
                raise ValueError("duplicate cluster cannot be empty")
            if duplicate_roles.setdefault(row.duplicate_cluster, row.role) != row.role:
                raise ValueError("verified duplicate cluster spans roles")
        is_target = target_domain is not None and row.domain == target_domain
        is_heldout = held_out_family is not None and row.family == held_out_family
        if row.role != Role.TEST and (is_target or is_heldout):
            raise ValueError("target domain or held-out family entered a source role")
        target_seen |= is_target
        heldout_seen |= is_heldout and (is_target or target_domain is None)
        roles.add(row.role)
    if roles != set(Role):
        raise ValueError("all source roles and test require assignments")
    if target_domain is not None and not target_seen:
        raise ValueError("target domain absent")
    if held_out_family is not None and not heldout_seen:
        raise ValueError("held-out family absent from evaluation target")
