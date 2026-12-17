"""Validation, image quarantine and deterministic cleanup orchestration."""

from collections.abc import Sequence
from typing import cast

import pandas as pd
from detection_dataset_contract import geometry, verification

from cveta2.domain.verification.cells import number
from cveta2.domain.verification.geometry import find_class_conflicts, find_duplicates
from cveta2.domain.verification.models import (
    DatasetInputError,
    Issue,
    MediaInspection,
    Profile,
    ValidationOptions,
    ValidationResult,
)
from cveta2.domain.verification.schema import (
    BOX_COLUMNS,
    CLEARML_COLUMNS,
    KNOWN_COLUMNS,
    clip_training_box,
    required_columns,
    schema_issues,
)


def _repair_bounds(
    frame: pd.DataFrame,
    groups: list[tuple[int, ...]],
    issues: list[Issue],
    sizes: dict[int, tuple[float, float]],
) -> dict[int, Issue]:
    """Apply eligible repairs to a private positional frame."""
    candidates = {
        issue.row_position for issue in issues if issue.code == "out_of_bounds" and issue.row_position is not None
    }
    if not candidates:
        return {}
    blocked, _ = _quarantine(
        groups,
        [issue for issue in issues if issue.code not in {"negative_coordinate", "out_of_bounds"}],
    )
    repairs: dict[int, Issue] = {}
    converted_columns: set[str] = set()
    for position in sorted(candidates - blocked):
        original = tuple(frame.loc[position, column] for column in BOX_COLUMNS)
        # Candidates have already passed finite-coordinate and positive-geometry checks.
        numbers = cast("tuple[float, float, float, float]", tuple(map(number, original)))
        clipped = clip_training_box(numbers, sizes[position])
        if clipped is None:
            continue
        changed = []
        for column, old, numeric, new in zip(BOX_COLUMNS, original, numbers, clipped, strict=True):
            if numeric == new:
                continue
            # Object storage avoids coercing untouched cells when changing one
            # coordinate.
            if column not in converted_columns:
                if not isinstance(frame[column].dtype, pd.StringDtype):
                    frame[column] = frame[column].astype(object)
                converted_columns.add(column)
            boundary = int(new)
            frame.loc[position, column] = str(boundary) if isinstance(old, str) else boundary
            changed.append(column)
        final_coordinates = tuple(frame.loc[position, column] for column in BOX_COLUMNS)
        repairs[position] = Issue(
            code="bbox_clipped",
            severity="warning",
            row_position=position,
            columns=tuple(changed),
            message=(
                f"Clipped image-boundary overflow below "
                f"10 px per edge; before {original!r}; "
                f"after {final_coordinates!r}."
            ),
        )
    return repairs


def _quarantine(groups: list[tuple[int, ...]], issues: list[Issue]) -> tuple[set[int], list[Issue]]:
    directly_broken = {i.row_position for i in issues if i.severity == "error" and i.row_position is not None}
    rejected: set[int] = set()
    additions: list[Issue] = []
    if not directly_broken:
        return rejected, additions
    for group in groups:
        triggers = tuple(position for position in group if position in directly_broken)
        if not triggers:
            continue
        rejected.update(group)
        additions.extend(
            Issue(
                code="image_quarantined",
                row_position=position,
                related_rows=triggers,
                message="Another malformed record quarantined this entire image/task.",
            )
            for position in group
            if position not in directly_broken
        )
    return rejected, additions


# Finalize all provenance and policy outputs together without rereading the input.
def _finish(  # noqa: PLR0913, PLR0917
    frame: pd.DataFrame,
    profile: Profile,
    issues: list[Issue],
    rejected: set[int],
    checked: list[str],
    skipped: list[str],
    *,
    structural: bool = False,
    repaired_frame: pd.DataFrame | None = None,
    repairs: dict[int, Issue] | None = None,
) -> ValidationResult:
    clean_positions = tuple(position for position in range(len(frame)) if position not in rejected)
    broken_positions = tuple(sorted(rejected))
    clean = frame.iloc[list(clean_positions)].copy(deep=True)
    broken = frame.iloc[list(broken_positions)].copy(deep=True)
    repaired_cells: dict[int, dict[str, str | int | float]] = {}
    if repaired_frame is not None and repairs:
        output_positions = {position: offset for offset, position in enumerate(clean_positions)}
        converted_columns: set[str] = set()
        for position, repair in repairs.items():
            repaired_cells[position] = {
                column: cast("str | int", repaired_frame.loc[position, column]) for column in repair.columns
            }
            if position not in output_positions:
                continue
            for column in repair.columns:
                if column not in converted_columns:
                    if not isinstance(clean[column].dtype, pd.StringDtype):
                        clean[column] = clean[column].astype(object)
                    converted_columns.add(column)
                clean.iloc[
                    output_positions[position],
                    cast("int", clean.columns.get_loc(column)),
                ] = repaired_frame.loc[position, column]
            issues.append(repair)
    issues.sort(key=lambda i: -1 if i.row_position is None else i.row_position)
    names = frame["image_name"] if "image_name" in frame and frame.columns.is_unique else pd.Series(dtype=str)
    clean_names = clean["image_name"] if "image_name" in clean and clean.columns.is_unique else pd.Series(dtype=str)
    return ValidationResult(
        profile=profile,
        clean=clean,
        broken=broken,
        clean_row_positions=clean_positions,
        broken_row_positions=broken_positions,
        issues=tuple(issues),
        input_row_count=len(frame),
        checked_checks=tuple(checked),
        skipped_checks=tuple(skipped),
        structural_errors=structural,
        input_image_count=len({v for v in names if isinstance(v, str) and v}),
        clean_image_count=len({v for v in clean_names if isinstance(v, str) and v}),
        repaired_cells=repaired_cells,
    )


def validate_dataframe(
    frame: pd.DataFrame,
    *,
    profile: Profile = "cveta2",
    options: ValidationOptions | None = None,
    inspection: MediaInspection | None = None,
    allow_empty_split: bool = False,
) -> ValidationResult:
    """Validate rows and propose repairs while preserving original broken records.

    Ordinary data errors never raise. Invalid configuration and missing optional
    dependencies remain explicit caller errors. Indices may be duplicated.
    ``allow_empty_split`` accepts empty ``split`` cells (bundle preparation only).
    """
    if profile not in ("cveta2", "clearml-yolo"):
        raise DatasetInputError(f"Unknown validation profile: {profile!r}")
    if not frame.columns.is_unique or any(not isinstance(c, str) or not c for c in frame.columns):
        issues = [
            Issue(
                code="invalid_header",
                message="Column names must be unique nonempty strings.",
            )
        ]
        return _finish(
            frame,
            profile,
            issues,
            set(range(len(frame))),
            ["schema"],
            [],
            structural=True,
        )
    findings = schema_issues(frame, profile, allow_empty_split=allow_empty_split)
    return _validate_rows(frame, profile, findings, options or ValidationOptions(), inspection)


class DraftValidation:
    """Hold the original and derived field checks for one managed verification."""

    def __init__(self, frame: pd.DataFrame, *, renames: dict[int, str], paths: Sequence[str] | None = None) -> None:
        """Capture the input once before sharing its evidence across checks."""
        self._source = frame.copy()
        if paths is None:
            # Offline verification does not require the image cache to be mounted.
            paths = [f"/.cveta2-external/{position}" for position in range(len(frame))]
        source, self._working, training = verification.managed_fields(self._source, renames=renames, paths=paths)
        self.fields = tuple(Issue.model_validate(finding, from_attributes=True) for finding in source)
        self._training = tuple(Issue.model_validate(finding, from_attributes=True) for finding in training)
        self.structural = any(issue.row_position is None for issue in self.fields)

    def projected_rows(self, positions: tuple[int, ...]) -> pd.DataFrame:
        """Return selected rows with canonical labels and the original coordinates."""
        return self._working.iloc[list(positions)].copy()

    def source(self) -> ValidationResult:
        """Verify source history using task-scoped image identity."""
        return _validate_rows(self._source, "cveta2", list(self.fields), ValidationOptions(), None)

    def training(self, inspection: MediaInspection | None = None) -> ValidationResult:
        """Check the derived rows with global image ownership and optional measured bounds."""
        if self.structural:
            return self.source()
        options = ValidationOptions(check_images=inspection is not None, emit_warnings=False)
        return _validate_rows(self._working, "clearml-yolo", list(self._training), options, inspection)


# Ordering is policy: schema, identity, bounds, quarantine, then retained duplicates.
def _validate_rows(  # noqa: C901, PLR0912, PLR0915
    frame: pd.DataFrame,
    profile: Profile,
    issues: list[Issue],
    selected: ValidationOptions,
    inspection: MediaInspection | None,
) -> ValidationResult:
    working = frame.reset_index(drop=True)
    if profile == "clearml-yolo":
        working = working.loc[:, [column for column in CLEARML_COLUMNS if column in working]].copy()
    checked = ["schema"]
    skipped: list[str] = []
    extras = sorted(set(frame.columns) - set(KNOWN_COLUMNS))
    if extras and profile == "cveta2":
        issues.append(
            Issue(
                code="unknown_columns",
                severity="warning",
                columns=tuple(extras),
                message=(f"Unknown columns are preserved without field validation: {', '.join(extras)}."),
            )
        )
    if any(issue.severity == "error" and issue.row_position is None for issue in issues):
        return _finish(
            frame,
            profile,
            issues,
            set(range(len(frame))),
            checked,
            skipped,
            structural=True,
        )
    if frame.empty:
        issues.append(
            Issue(
                code="empty_dataset",
                severity="warning",
                message="The dataset is empty.",
            )
        )
        return _finish(frame, profile, issues, set(), checked, skipped)
    groups, grouping_issues = geometry.group_rows(working)
    issues.extend(Issue.model_validate(finding, from_attributes=True) for finding in grouping_issues)
    initially_rejected, _ = _quarantine(
        groups,
        [issue for issue in issues if profile != "clearml-yolo" or issue.code != "negative_coordinate"],
    )
    eligible_groups = (
        [group for group in groups if group[0] not in initially_rejected] if initially_rejected else groups
    )
    eligible = working.drop(index=list(initially_rejected)) if initially_rejected else working
    facts = {fact.row_position: fact for fact in (inspection or MediaInspection()).rows}
    paths = {i: fact.canonical_path for i, fact in facts.items() if fact.canonical_path is not None}
    identity = geometry.identity_issues(eligible, eligible_groups, profile, paths)
    issues.extend(Issue.model_validate(finding, from_attributes=True) for finding in identity)
    checked.append("image_identity")
    sizes: dict[int, tuple[int, int]] = {}
    for position in eligible.index:
        fact = facts.get(int(position))
        if fact is not None:
            issues.extend(issue for issue in fact.issues if not issue.code.startswith("media_"))
        if selected.check_images:
            if fact is None:
                issues.append(
                    Issue(
                        code="media_uninspected",
                        message="Requested media inspection is unavailable.",
                        row_position=int(position),
                    )
                )
            else:
                if fact.size is not None:
                    sizes[int(position)] = fact.size
                issues.extend(issue for issue in fact.issues if issue.code.startswith("media_"))
    if selected.check_images:
        checked.append("image_files")
    else:
        skipped.append("image_files")
    bounds, did_check, did_skip, effective_sizes = geometry.bounds_issues(eligible, eligible_groups, sizes, profile)
    issues.extend(Issue.model_validate(finding, from_attributes=True) for finding in bounds)
    if did_check:
        checked.append("upper_image_bounds")
    if did_skip:
        skipped.append("upper_image_bounds")
    repairs: dict[int, Issue] = {}
    if profile == "clearml-yolo":
        repairs = _repair_bounds(working, groups, issues, effective_sizes)
        if repairs:
            # clip_training_box checks the changed coordinates and their geometry.
            # No unrelated field or row can change during this repair.
            issues = [
                issue
                for issue in issues
                if issue.row_position not in repairs or issue.code not in {"negative_coordinate", "out_of_bounds"}
            ]
    rejected, quarantine_issues = _quarantine(groups, issues)
    retained_groups = [group for group in groups if len(group) > 1 and group[0] not in rejected]
    if profile == "clearml-yolo":
        conflicts = find_class_conflicts(working, retained_groups, iou_threshold=selected.iou_threshold)
        if conflicts:
            issues.extend(conflicts)
            # Only eligible, previously unevaluated images can have conflicts.
            conflict_rows, extra_issues = _quarantine(retained_groups, conflicts)
            rejected.update(conflict_rows)
            quarantine_issues.extend(extra_issues)
            retained_groups = [group for group in retained_groups if group[0] not in conflict_rows]
        checked.append("class_conflicts")
        retained_groups = geometry.class_groups(working, retained_groups)
    issues.extend(quarantine_issues)
    duplicate_frame = working.loc[:, list(required_columns(profile))] if profile == "clearml-yolo" else working
    duplicate_issues = find_duplicates(duplicate_frame, retained_groups, iou_threshold=selected.iou_threshold)
    issues.extend(duplicate_issues)
    rejected.update(
        issue.row_position for issue in duplicate_issues if issue.row_position is not None and issue.severity == "error"
    )
    if any(issue.code == "exact_comparison_unavailable" for issue in duplicate_issues):
        skipped.append("full_row_duplicates")
    checked.extend(("full_row_duplicates", "high_iou"))
    return _finish(
        frame,
        profile,
        issues,
        rejected,
        checked,
        skipped,
        repaired_frame=working,
        repairs=repairs,
    )
