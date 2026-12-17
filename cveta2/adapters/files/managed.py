"""Local managed payload reads and offline verification."""

from __future__ import annotations

from contextlib import nullcontext
from dataclasses import dataclass
from typing import TYPE_CHECKING

from detection_dataset_contract import ContractError
from detection_dataset_contract.inventory import ROOT_FILES, archive_task_id, managed_paths

from cveta2.adapters.files.managed_archives import (
    read_extended_csv,
    read_managed_csv,
    read_payload_bytes,
)
from cveta2.adapters.files.managed_yaml import parse_classes, parse_metadata, parse_snapshot
from cveta2.application.ports.managed_progress import silent_phase
from cveta2.domain.managed.metadata import ManagedDatasetError
from cveta2.domain.managed.snapshot import ObservedProject
from cveta2.domain.managed.verification import ManagedVerificationResult, verify_annotations

if TYPE_CHECKING:
    from pathlib import Path

    import pandas as pd

    from cveta2.application.ports.managed_progress import CountedPhase, Phase
    from cveta2.domain.managed.metadata import ManagedDefinition
    from cveta2.domain.managed.registry import SavedClasses
    from cveta2.domain.managed.snapshot import FetchSnapshot


@dataclass(frozen=True)
class ManagedPayload:
    """One read of the root files of a managed dataset directory."""

    definition: ManagedDefinition
    snapshot: FetchSnapshot
    classes: SavedClasses
    annotations: pd.DataFrame


def resolve_directory(directory: Path, *, phase: Phase = nullcontext) -> Path:
    """Resolve the local directory used by a managed dataset handle."""
    with phase("Открытие каталога датасета"):
        try:
            return directory.expanduser().resolve()
        except (OSError, RuntimeError) as error:
            raise ManagedDatasetError(
                f"{directory}: cannot open managed directory ({type(error).__name__})."
            ) from error


def read_metadata(directory: Path, *, phase: Phase = nullcontext) -> ManagedDefinition:
    """Read and validate the directory's current dataset definition."""
    with phase("Чтение dataset.yaml"):
        return parse_metadata(read_payload_bytes(directory, "dataset.yaml"), name=str(directory / "dataset.yaml"))


def read_snapshot(directory: Path, *, phase: Phase = nullcontext) -> FetchSnapshot:
    """Read and validate the fetch metadata and task inventory without accessing their sources."""
    with phase("Чтение snapshot.yaml и tasks.csv"):
        return parse_snapshot(
            read_payload_bytes(directory, "snapshot.yaml"),
            read_payload_bytes(directory, "tasks.csv"),
            name=str(directory / "snapshot.yaml"),
            tasks_name=str(directory / "tasks.csv"),
        )


def read_classes(directory: Path, *, phase: Phase = nullcontext) -> SavedClasses:
    """Read and validate the saved class registry and its presence expectations."""
    with phase("Чтение classes.yaml"):
        return parse_classes(read_payload_bytes(directory, "classes.yaml"), name=str(directory / "classes.yaml"))


def read_managed(directory: Path, *, phase: Phase = nullcontext) -> ManagedPayload:
    """Read the typed metadata, fetch snapshot, saved classes and literal annotation cells."""
    definition = read_metadata(directory, phase=phase)
    snapshot = read_snapshot(directory, phase=phase)
    classes = read_classes(directory, phase=phase)
    with phase("Чтение dataset.csv"):
        annotations = read_managed_csv(
            read_payload_bytes(directory, "dataset.csv"), source=str(directory / "dataset.csv")
        )
    return ManagedPayload(definition, snapshot, classes, annotations)


def read_generation(directory: Path, *, phase: Phase = nullcontext) -> ManagedPayload:
    """Read every root file and declared archive, refusing an incomplete generation."""
    payload = read_managed(directory, phase=phase)
    for relative in payload_paths(payload.snapshot)[len(ROOT_FILES) :]:
        read_extended_csv(directory, relative, phase=phase)
    return payload


def payload_paths(snapshot: FetchSnapshot) -> tuple[str, ...]:
    """Return the allowed relative payload paths in snapshot order."""
    archives = snapshot.extended.archives
    try:
        paths = managed_paths(
            archives,
            source_count=len(snapshot.sources),
            raw=snapshot.extended.raw,
            save_tasks=snapshot.extended.save_tasks,
        )
    except ContractError as error:
        raise ManagedDatasetError(str(error)) from error
    tasks = {task_id for relative in archives if (task_id := archive_task_id(relative)) is not None}
    readable = {
        str(task.task_id)
        for source in snapshot.sources
        if isinstance(source, ObservedProject)
        for task in source.tasks
        if task.outcome == "read"
    }
    if tasks - readable:
        raise ManagedDatasetError("snapshot.yaml: a per-task archive refers to an unknown or unread CVAT task.")
    return paths


def _check_archives(directory: Path, snapshot: FetchSnapshot, phase: CountedPhase) -> tuple[list[str], int]:
    blockers: list[str] = []
    count = 0
    with phase("Проверка состава extended/"):
        try:
            paths = payload_paths(snapshot)
        except ManagedDatasetError as error:
            return [str(error)], count
    archives = paths[len(ROOT_FILES) :]
    with phase("Проверка архивов", len(archives)) as advance:
        for relative in archives:
            try:
                read_extended_csv(directory, relative, phase=phase)
            except ManagedDatasetError as error:
                blockers.append(str(error))
            else:
                count += 1
            advance()
    return blockers, count


def verify_version(
    directory: Path, *, phase: CountedPhase = silent_phase, expected: tuple[FetchSnapshot, SavedClasses] | None = None
) -> ManagedVerificationResult:
    """Check one local managed version against its recorded fetch evidence."""
    with phase("Проверка управляемого датасета"):
        try:
            payload = read_managed(directory, phase=phase)
        except ManagedDatasetError as error:
            return ManagedVerificationResult(blockers=(str(error),))
        if expected is not None and (payload.snapshot, payload.classes) != expected:
            return ManagedVerificationResult(
                blockers=("The fetch snapshot or classes.yaml changed during preview. Run the verification again.",)
            )
        blockers, count = _check_archives(directory, payload.snapshot, phase)
        with phase("Проверка аннотаций, классов и снимка источников"):
            if [source.identity for source in payload.definition.sources] != [
                source.identity for source in payload.snapshot.sources
            ]:
                blockers.append("The ordered sources disagree between dataset.yaml and snapshot.yaml.")
            findings = verify_annotations(payload.annotations, payload.classes, payload.snapshot)
            if any(finding.severity == "error" for finding in findings):
                blockers.append("dataset.csv failed offline validation.")
        names = {
            position: name
            for position, name in enumerate(payload.annotations.get("image_name", ()))
            if isinstance(name, str) and name
        }
        return ManagedVerificationResult(tuple(blockers), findings, len(payload.annotations), count, names)
