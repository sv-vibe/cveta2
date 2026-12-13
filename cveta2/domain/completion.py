"""Interpret current and historical completion evidence without altering CSV data."""

from typing import TYPE_CHECKING

from cveta2.domain.models import COMPLETED_JOB_STAGE, COMPLETED_JOB_STATE
from cveta2.domain.verification.cells import explicitly_true, is_missing

if TYPE_CHECKING:
    import pandas as pd


def completed_cell(explicit: object, stage: object, state: object) -> bool:
    """Read lexical bundle evidence. Only a missing flag permits the legacy fallback."""
    if not is_missing(explicit):
        return explicitly_true(explicit)
    return (
        isinstance(stage, str)
        and stage == COMPLETED_JOB_STAGE
        and isinstance(state, str)
        and state == COMPLETED_JOB_STATE
    )


def completed_rows(frame: "pd.DataFrame") -> "pd.Series[bool]":
    """Use explicit task completion, falling back to legacy per-job columns."""
    finished = (frame["job_stage"] == COMPLETED_JOB_STAGE) & (frame["job_state"] == COMPLETED_JOB_STATE)
    if "task_completed" in frame:
        finished = finished.where(frame["task_completed"].isna(), frame["task_completed"].eq(other=True))
    # Nullable pandas columns propagate unknown comparisons as pd.NA. An
    # unknown legacy position is unfinished evidence, not an ignorable row.
    return finished.fillna(value=False)
