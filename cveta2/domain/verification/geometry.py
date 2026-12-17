"""Convert shared geometry findings to cveta2 issues."""

from __future__ import annotations

from typing import TYPE_CHECKING

from detection_dataset_contract import geometry
from detection_dataset_contract.columns import BOX_COLUMNS

from cveta2.domain.verification.models import Issue

if TYPE_CHECKING:
    import pandas as pd

__all__ = ["BOX_COLUMNS", "find_class_conflicts", "find_duplicates"]


def find_class_conflicts(frame: pd.DataFrame, groups: list[tuple[int, ...]], *, iou_threshold: float) -> list[Issue]:
    """Return positional findings for both boxes of every class conflict."""
    findings = geometry.find_class_conflicts(frame, groups, iou_threshold=iou_threshold)
    return [Issue.model_validate(finding, from_attributes=True) for finding in findings]


def find_duplicates(frame: pd.DataFrame, groups: list[tuple[int, ...]], *, iou_threshold: float) -> list[Issue]:
    """Return duplicate and overlap findings in the input's order."""
    findings = geometry.find_duplicates(frame, groups, iou_threshold=iou_threshold)
    return [Issue.model_validate(finding, from_attributes=True) for finding in findings]
