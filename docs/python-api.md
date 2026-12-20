# Python API

**English** · [Русский](./python-api.ru.md) · [Latviešu](./python-api.lv.md)

Import `cveta2` in the configured environment. When sharing a CVAT client, use a context manager. Handle `Cveta2Error` at the application boundary. Check the verification result before starting publication. Function signatures below describe the API and are separate from runnable examples.

A full fetch can move completed jobs to acceptance. Use `--no-skip-validation` on `cveta2 fetch` to avoid changing CVAT.

## Export

```python
import cveta2

result = cveta2.fetch("Retail shelves", "output/fetch")
print(len(result.dataset), len(result.obsolete), len(result.in_progress))
```

```python
import cveta2

cfg = cveta2.CvatConfig.load()
with cveta2.CvatClient(cfg) as client:
    conn = cveta2.Connection(client=client)
    project_id = client.resolve_project_id("Retail shelves")
    labels = cveta2.get_labels(project_id, connection=conn)
    rows = cveta2.fetch_task([15], "output/task", download_images=False, connection=conn)
    news = cveta2.whats_new(project_id, "output/fetch/dataset.csv", connection=conn)
```

```python
CvatClient(cfg: CvatConfig | None = None, client_factory=None, *, api: CvatApiPort | None = None)
```

## Errors and validation

```python
import cveta2

try:
    cveta2.get_labels(123)
except cveta2.CvatApiError as error:
    print(error.status_code)
    if error.diagnostics is not None:
        print(error.diagnostics.endpoint, error.diagnostics.request_ids)
```

```python
import pandas as pd
import cveta2

frame = pd.read_csv("output/fetch/dataset.csv")
result = cveta2.verify_dataframe(frame, options=cveta2.ValidationOptions(emit_warnings=False))
print(result.is_valid, result.requires_cleanup, len(result.clean), len(result.broken))
```

```python
cveta2.schema_for(profile: Profile) -> pandera.pandas.DataFrameSchema
```

```python
import cveta2

schema = cveta2.schema_for("clearml-yolo")
required = [name for name, column in schema.columns.items() if column.required]
```

## Partitions

```python
cveta2.partition_annotations_df(df: pd.DataFrame, deleted_images: list[DeletedImage]) -> PartitionResult
```

```python
import cveta2

rows = cveta2.fetch_task([15, 20], "output/tasks", project="Retail shelves", download_images=False)
parts = cveta2.partition_annotations_df(rows, [])
print(len(parts.dataset), len(parts.obsolete), len(parts.in_progress))
```

## Managed datasets

```python
ManagedDataset.open(directory: str | Path) -> ManagedDataset
```

```python
ManagedDataset.observe_progress(observer=<вывод в stderr>, *, interval: float = 10.0)
```

```python
from cveta2 import Cveta2Error, ManagedDataset

events = []

def record(event):
    if event.status != "waiting":
        events.append((event.stage, event.status, round(event.elapsed, 1)))

try:
    with ManagedDataset.observe_progress(record):
        dataset = ManagedDataset.open("./defects")
        metadata = dataset.metadata
        result = dataset.verify()
except Cveta2Error as error:
    raise SystemExit(f"Каталог не открыт: {error}")

print(dataset.directory.name)
print(metadata.clearml.project, metadata.clearml.dataset)
print([source.type for source in metadata.sources])
print(result.ready, result.row_count, result.archive_count)
for blocker in result.blockers:
    print("blocker:", blocker)
for finding in result.findings:
    print(finding.severity, finding.code, finding.row_position, finding.message)
print(len(events), events[0], events[-1])
```

[cveta2](../README.md)
