"""Apply existing training verification to a managed draft with inspected media."""

from __future__ import annotations

from dataclasses import replace
from typing import TYPE_CHECKING

from cveta2.domain.bundle.splits import changed_splits, published_splits
from cveta2.domain.bundle.validation import (
    contract_blockers,
    require_local_paths,
    trainability_blockers,
    training_media_issues,
)
from cveta2.domain.managed.classes import (
    FORBIDDEN_CLASS,
    MISSING_CLASS,
    assess_labels,
)
from cveta2.domain.managed.publication import PublicationChanges
from cveta2.domain.managed.review import remember_review_repairs
from cveta2.domain.verification.models import Issue
from cveta2.domain.verification.validation import DraftValidation

if TYPE_CHECKING:
    import pandas as pd

    from cveta2.domain.managed.classes import LabelAssessment
    from cveta2.domain.managed.publication import PublicationDraft, PublicationMedia, PublicationParent
    from cveta2.domain.managed.registry import SavedClasses
    from cveta2.domain.verification.models import ValidationResult

CLASS_BLOCKER_CODES = frozenset({FORBIDDEN_CLASS, MISSING_CLASS})


def _named_images(frame: pd.DataFrame) -> set[str]:
    return {name for name in frame.get("image_name", []) if isinstance(name, str) and name}


def _source_issues(frame: pd.DataFrame, fields: tuple[Issue, ...]) -> list[Issue]:
    """Carry over source problems except negative coordinates that training may repair."""
    issues = [issue for issue in fields if issue.code != "negative_coordinate"]
    if "instance_shape" in frame:
        issues.extend(
            Issue(
                code="deleted_image",
                message="A publication row must describe a box or a negative image.",
                row_position=position,
                columns=("instance_shape",),
            )
            for position, shape in enumerate(frame["instance_shape"])
            if shape == "deleted"
        )
    return issues


def _surviving(original: pd.DataFrame, positions: tuple[int, ...], findings: list[Issue]) -> list[tuple[int, int]]:
    """Keep each training-clean row, as (offset, position), whose image no managed finding sends to review.

    Training validation has already decided which errors reject only their own row
    (a duplicate) and which reject the row's whole image; a managed finding always
    rejects the whole image.
    """
    names = original["image_name"].tolist()
    rejected = {
        names[issue.row_position] for issue in findings if issue.severity == "error" and issue.row_position is not None
    }
    return [(offset, position) for offset, position in enumerate(positions) if names[position] not in rejected]


def _merge_validation(
    original: pd.DataFrame, training: ValidationResult, source: list[Issue], media: PublicationMedia
) -> ValidationResult:
    remaining = _surviving(original, training.clean_row_positions, source)
    positions = tuple(position for _, position in remaining)
    clean = training.clean.iloc[[offset for offset, _ in remaining]].copy()
    clean["image_path"] = [media.paths[position] for position in positions]
    broken = tuple(sorted(set(range(len(original))) - set(positions)))
    # Where the source and training profiles report the same problem, retain one
    # positional finding for review.
    issues = {(issue.code, issue.row_position, issue.columns): issue for issue in (*source, *training.issues)}
    return replace(
        training,
        clean=clean,
        broken=original.iloc[list(broken)].copy(),
        clean_row_positions=positions,
        broken_row_positions=broken,
        issues=tuple(
            sorted(issues.values(), key=lambda issue: -1 if issue.row_position is None else issue.row_position)
        ),
        clean_image_count=len(_named_images(clean)),
    )


def validate_annotations(draft: PublicationDraft, media: PublicationMedia) -> ValidationResult:
    """Quarantine managed findings and count required classes only on surviving rows."""
    original = draft.annotations
    labels = assess_labels(original, draft.classes)
    paths = [path or f"/.cveta2-external/{position}" for position, path in enumerate(media.paths)]
    checked = DraftValidation(original, renames=labels.renames, paths=paths)
    if checked.structural:
        return checked.source()
    require_local_paths(paths)
    training = checked.training(media.inspection)
    findings = [*_source_issues(original, checked.fields), *labels.findings]
    if not training.structural_errors:
        findings.extend(training_media_issues(media.inspection))
    findings.extend(
        Issue(
            code="class_canonicalized",
            message=f"Canonicalized class {original.iloc[position]['instance_label']!r} to {name!r}.",
            severity="warning",
            row_position=position,
            columns=("instance_label",),
        )
        for position, name in labels.renames.items()
    )
    validation = _merge_validation(original, training, findings, media)
    repaired = {position: cells.copy() for position, cells in validation.repaired_cells.items()}
    for position, name in labels.renames.items():
        repaired.setdefault(position, {})["instance_label"] = name
    # Append after merging row findings so each missing class remains a separate error.
    missing = () if validation.structural_errors else labels.missing(draft.classes, validation.clean_row_positions)
    validation = replace(
        validation,
        issues=(*missing, *validation.issues),
        repaired_cells=repaired,
        checked_checks=(*training.checked_checks, "class_policy", "training_images", "trainability"),
    )
    return remember_review_repairs(original, validation, media.inspection)


def publishable_positions(
    original: pd.DataFrame, checked: DraftValidation, labels: LabelAssessment
) -> tuple[int, ...] | None:
    """Use offline source findings and declared bounds to count boxes after quarantine."""
    training = checked.training()
    if training.structural_errors:
        return None
    findings = [*_source_issues(original, checked.fields), *labels.findings]
    return tuple(position for _, position in _surviving(original, training.clean_row_positions, findings))


def publishable_rows(original: pd.DataFrame, classes: SavedClasses) -> pd.DataFrame | None:
    """Return the canonical source rows eligible for offline class coverage."""
    labels = assess_labels(original, classes)
    checked = DraftValidation(original, renames=labels.renames)
    positions = publishable_positions(original, checked, labels)
    return None if positions is None else checked.projected_rows(positions)


def publication_changes(
    draft: PublicationDraft, validation: ValidationResult, parent: PublicationParent | None
) -> PublicationChanges:
    """Summarize the cleaned publication against the parent or an empty baseline."""
    current = validation.clean
    before = _named_images(parent.annotations) if parent else set()
    after = _named_images(current)
    removed = _named_images(draft.annotations) - after
    published = published_splits(parent.annotations) if parent else {}
    pending = tuple(
        sorted(
            _named_images(draft.annotations[draft.annotations["split"].eq("")])
            if "split" in draft.annotations
            else _named_images(draft.annotations)
        )
    )
    return PublicationChanges(
        added_images=tuple(sorted(after - before)),
        removed_images=tuple(sorted(before - after)),
        split_changes=changed_splits(current, published),
        missing_split_images=pending,
        quarantined_images=tuple(sorted(removed)),
        autofixes=len(validation.repairs),
    )


def publication_blockers(
    draft: PublicationDraft, validation: ValidationResult, changes: PublicationChanges, *, force_resplit: bool
) -> tuple[str, ...]:
    """Require usable training data and a deliberate change to published splits."""
    blockers: list[str] = []
    if validation.structural_errors:
        blockers.append("dataset.csv has structural validation errors.")
    if changes.missing_split_images:
        blockers.append("Pending split for: " + ", ".join(changes.missing_split_images))
    if "split" in draft.annotations and any(issue.code == "invalid_split" for issue in validation.issues):
        blockers.append("Every split must be train, val or test.")
    if validation.clean.empty:
        blockers.append("No valid images remain for publication.")
    elif not changes.missing_split_images:
        blockers.extend(trainability_blockers(validation.clean))
    if not blockers:
        blockers.extend(contract_blockers(validation.clean, {}, positions=validation.clean_row_positions))
    if changes.split_changes and not force_resplit:
        blockers.append("Published splits changed. Use --force-resplit to confirm the new assignments.")
    return (*blockers, *class_blockers(validation))


def class_blockers(validation: ValidationResult) -> tuple[str, ...]:
    """Name what the class findings block: the forbidden boxes as one count, then each missing class."""
    blockers = [issue.message for issue in validation.issues if issue.code == MISSING_CLASS]
    forbidden = sum(issue.code == FORBIDDEN_CLASS for issue in validation.issues)
    if forbidden:
        blockers.insert(
            0,
            f"Boxes in dataset.csv of classes that classes.yaml marks is_empty: true: {forbidden}. "
            "Remove them or change the expectations, then verify again.",
        )
    return tuple(blockers)
