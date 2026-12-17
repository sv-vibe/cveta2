"""Expose the contract's Pandera schemas through the cveta2 diagnostics API."""

from typing import TYPE_CHECKING

from detection_dataset_contract import verification
from detection_dataset_contract.columns import BOX_COLUMNS
from detection_dataset_contract.errors import ContractError
from detection_dataset_contract.verification import (
    CLEARML_COLUMNS,
    KNOWN_COLUMNS,
    REQUIRED_COLUMNS,
    clip_training_box,
    valid_box_geometry,
)

from cveta2.domain.verification.models import DatasetInputError, Issue, Profile

if TYPE_CHECKING:
    import pandas as pd
    import pandera.pandas as pa

__all__ = [
    "BOX_COLUMNS",
    "CLEARML_COLUMNS",
    "KNOWN_COLUMNS",
    "REQUIRED_COLUMNS",
    "clip_training_box",
    "required_columns",
    "schema_for",
    "schema_issues",
    "valid_box_geometry",
]


def required_columns(profile: Profile) -> tuple[str, ...]:
    """Return column names in contract order."""
    try:
        return verification.required_columns(profile)
    except ContractError as error:
        raise DatasetInputError(str(error)) from error


def schema_for(profile: Profile) -> "pa.DataFrameSchema":
    """Return a fresh non-coercing Pandera schema for a verification profile."""
    try:
        return verification.schema_for(profile)
    except ContractError as error:
        raise DatasetInputError(str(error)) from error


def schema_issues(frame: "pd.DataFrame", profile: Profile, *, allow_empty_split: bool = False) -> list[Issue]:
    """Preserve cveta2's positional diagnostics and public exception type."""
    try:
        findings = verification.schema_issues(frame, profile, allow_empty_split=allow_empty_split)
    except ContractError as error:
        raise DatasetInputError(str(error)) from error
    return [Issue.model_validate(finding, from_attributes=True) for finding in findings]
