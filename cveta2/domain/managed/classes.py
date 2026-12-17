"""The class check that offline verification and publication share.

Both resolve box labels against the saved ``classes.yaml`` of the generation and
never consult the class API. A box of a class marked ``is_empty: true`` and a box
whose label is ambiguous or unknown are row findings that send the whole image to
review. Each class marked ``is_empty: false`` needs at least one box among the
rows that remain publishable after every quarantine decision.

Managed update uses the same resolution to rewrite merged labels to the current
class names of the registry it has just refreshed.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import TYPE_CHECKING

from cveta2.domain.managed.registry import AmbiguousLabel, LabelResolver
from cveta2.domain.verification.cells import is_missing
from cveta2.domain.verification.models import Issue

if TYPE_CHECKING:
    from collections.abc import Iterable, Iterator

    import pandas as pd

    from cveta2.domain.managed.registry import ClassExpectation, LabelResolution, SavedClasses

FORBIDDEN_CLASS = "forbidden_class"
AMBIGUOUS_CLASS = "ambiguous_class"
UNKNOWN_CLASS = "unknown_class"
MISSING_CLASS = "missing_class"
_LABEL = ("instance_label",)


def _describe(entry: ClassExpectation) -> str:
    retired = " (retired)" if entry.retired else ""
    return f"class {entry.api.number} {entry.api.name!r}{retired}"


def _boxes(frame: pd.DataFrame) -> Iterator[tuple[int, str]]:
    """Yield the position and label of every row that describes a labelled box."""
    if "instance_label" not in frame:
        return
    shapes = frame["instance_shape"].tolist() if "instance_shape" in frame else [None] * len(frame)
    for position, (shape, label) in enumerate(zip(shapes, frame["instance_label"], strict=True)):
        if isinstance(label, str) and not is_missing(label) and (is_missing(shape) or shape == "box"):
            yield position, label


@dataclass(frozen=True)
class LabelAssessment:
    """One resolution of the original labels shared by quarantine, renaming and coverage."""

    findings: tuple[Issue, ...]
    renames: dict[int, str]
    numbers: dict[int, int]

    def missing(self, classes: SavedClasses, surviving: Iterable[int]) -> tuple[Issue, ...]:
        """Count required classes after row and whole-image rejections, using original positions."""
        present = {self.numbers[i] for i in surviving if i in self.numbers}
        return tuple(
            Issue(
                code=MISSING_CLASS,
                message=f"classes.yaml requires {_describe(entry)} (is_empty: false), "
                "but no valid box of it remains for publication.",
            )
            for entry in classes.classes
            if not entry.is_empty and entry.api.number not in present
        )


def assess_labels(frame: pd.DataFrame, classes: SavedClasses) -> LabelAssessment:
    """Look up each distinct spelling once and retain the evidence for every occurrence."""
    resolver = LabelResolver(classes)
    entries: dict[str, tuple[LabelResolution, str | None]] = {}
    issues: list[Issue] = []
    renames: dict[int, str] = {}
    numbers: dict[int, int] = {}
    for position, label in _boxes(frame):
        if label not in entries:
            entries[label] = resolver.resolve(label)
        entry, name = entries[label]
        if entry is None:
            issues.append(
                Issue(
                    code=UNKNOWN_CLASS,
                    message="The box label matches no class in classes.yaml. Review the image.",
                    row_position=position,
                    columns=_LABEL,
                )
            )
        elif isinstance(entry, AmbiguousLabel):
            candidates = ", ".join(_describe(match) for match in classes.classes if match.api.number in entry.numbers)
            issues.append(
                Issue(
                    code=AMBIGUOUS_CLASS,
                    message=f"The box label is an old name of several classes in classes.yaml: {candidates}. "
                    "Review the image.",
                    row_position=position,
                    columns=_LABEL,
                )
            )
        else:
            numbers[position] = entry.api.number
            if name is not None and label != name:
                renames[position] = name
            if not entry.is_empty:
                continue
            issues.append(
                Issue(
                    code=FORBIDDEN_CLASS,
                    message=f"The box belongs to {_describe(entry)}, which classes.yaml marks is_empty: true. "
                    "Remove the box or change the expectation.",
                    row_position=position,
                    columns=_LABEL,
                )
            )
    return LabelAssessment(tuple(issues), renames, numbers)


def label_findings(frame: pd.DataFrame, classes: SavedClasses) -> tuple[Issue, ...]:
    """Locate every forbidden, ambiguous and unknown class in the input."""
    return assess_labels(frame, classes).findings


def canonical_labels(frame: pd.DataFrame, classes: SavedClasses) -> dict[int, str]:
    """Return original row positions where publication will rewrite the label."""
    return assess_labels(frame, classes).renames


def relabelled(frame: pd.DataFrame, labels: dict[int, str]) -> pd.DataFrame:
    """Return a copy of the rows with the label at each position replaced."""
    working = frame.copy()
    if labels:
        working["instance_label"] = working["instance_label"].astype(object)
        column = list(working.columns).index("instance_label")
        for position, name in labels.items():
            working.iloc[position, column] = name
    return working


def rewrite_labels(frame: pd.DataFrame, classes: SavedClasses) -> tuple[pd.DataFrame, tuple[str, ...]]:
    """Write each box label that identifies one class as the class's current name, as managed update does.

    Ambiguous and unknown labels stay for image review. The input frame is returned
    itself when no label changes. The report has one line per registry number and
    former label, in registry and label order.
    """
    labels = assess_labels(frame, classes)
    if not labels.renames:
        return frame, ()
    originals = frame["instance_label"].tolist()
    counts = Counter((labels.numbers[position], originals[position], name) for position, name in labels.renames.items())
    report = tuple(
        f"#{number} label {label!r} → {canonical!r} in {count} {'box' if count == 1 else 'boxes'}"
        for (number, label, canonical), count in sorted(counts.items())
    )
    return relabelled(frame, labels.renames), report


def missing_classes(rows: pd.DataFrame, classes: SavedClasses) -> tuple[Issue, ...]:
    """Report each required class without a surviving box."""
    return assess_labels(rows, classes).missing(classes, range(len(rows)))
