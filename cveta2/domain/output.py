"""Pure dataset serialization settings and human-readable summaries."""

from collections.abc import Sequence
from typing import TypedDict

import pandas as pd

_UTF8 = "utf-8"
"""The one codec every file this project reads or writes is encoded in."""


class _CsvWriteOptions(TypedDict):
    """Writer knobs shared by every CSV this project writes."""

    index: bool
    encoding: str


CSV_WRITE_OPTIONS: _CsvWriteOptions = {"index": False, "encoding": _UTF8}


PREVIEW_LIMIT = 10
"""How many example names log messages show before collapsing the rest."""


def preview_names(names: Sequence[str], limit: int = PREVIEW_LIMIT) -> str:
    """Format ``"a, b, c (и ещё N)"``: the first *limit* names plus a rest count."""
    shown = ", ".join(str(name) for name in names[:limit])
    extra = len(names) - limit
    return f"{shown} (и ещё {extra})" if extra > 0 else shown


def count_images(df: pd.DataFrame) -> int:
    """Count unique images in an annotation DataFrame (0 when empty)."""
    if "image_name" not in df.columns:
        return 0
    return int(df["image_name"].nunique())


def format_counts(df: pd.DataFrame) -> str:
    """English ``N images, M rows`` summary for log messages."""
    return f"{count_images(df)} images, {len(df)} rows"


def format_counts_ru(df: pd.DataFrame) -> str:
    """Russian ``N изображений, M строк`` summary for log messages."""
    return f"{count_images(df)} изображений, {len(df)} строк"


CSV_LABELS: dict[str, str] = {
    "raw.csv": "Raw CSV",
    "dataset.csv": "Dataset CSV",
    "obsolete.csv": "Obsolete CSV",
    "in_progress.csv": "In-progress CSV",
    "deleted.csv": "Deleted CSV",
}
"""Human-readable name each output CSV is logged under."""


def ignored_tasks_notice(tasks: Sequence[tuple[int, str, str]]) -> list[str]:
    """Warning lines for ignore-list tasks given as ``(id, name, updated_date)``; empty when none."""
    if not tasks:
        return []
    return [
        f"Пропускаем {len(tasks)} задач(а) из ignore-списка:",
        *(f"  - #{task_id} {name!r} (обновлена: {updated})" for task_id, name, updated in tasks),
    ]
