# cveta2 dataset

**English** · [Русский](./dataset.ru.md) · [Latviešu](./dataset.lv.md)

Combine CVAT projects and S3 CSV sources into a managed dataset. Start with `init` or retrieve an existing version with `get`. Use `update` to create a new draft. Review changes and assign pending splits. Run `verify --for-publish` before `publish`. Check the publication record before retrying an interrupted operation.

A managed update can move completed CVAT jobs to acceptance.

Check the available arguments with `cveta2 dataset --help`.

## Options

| Argument | Purpose |
|---|---|
| `--clearml-project` | Destination project in ClearML |
| `--dataset-name` | Dataset name without path separators |
| `--api-url` | Class registry endpoint |
| `--source` | Repeat for each CVAT project or S3 CSV object |
| `--raw` | Keep raw annotation rows |
| `--save-tasks` | Keep annotations separately for each task |
| `--no-skip-validation` | Leave CVAT job stages unchanged |
| `--from-version` | Finalized ClearML version ID |
| `--output` | Output file or directory for this operation |
| `--from-dir` | Read a local draft or checkout without changing it |
| `--for-publish` | Check publication requirements instead of offline validation |
| `--force-resplit` | Permit changes to splits inherited from the parent version |

## Command examples

```bash
cveta2 dataset init ./first \
  --clearml-project Quality/Steel --dataset-name defects \
  --api-url https://registry.example/classes \
  --source cvat:123 --source cvat:456 --source s3://example-bucket/annotations/extra.csv
```

```bash
cveta2 dataset verify ./first --for-publish
cveta2 dataset publish ./first
```

```bash
cveta2 dataset get Quality/Steel/defects
cveta2 dataset update --from-dir ./defects --output ./next
```

```bash
cveta2 dataset init ./first \
  --clearml-project Quality/Steel --dataset-name defects \
  --api-url https://registry.example/classes \
  --source cvat:123 --source cvat:456
```

```bash
cveta2 dataset init ./first \
  --clearml-project Quality/Steel --dataset-name defects \
  --api-url https://registry.example/classes \
  --source cvat:123 --source s3://example-bucket/annotations/extra.csv \
  --raw --save-tasks
```

## Python API

```python
ManagedDataset.init(
    directory: str | Path,
    *,
    reference: str,
    api_url: str,
    sources: Sequence[str],
    raw: bool = False,
    save_tasks: bool = False,
    skip_validation: bool = True,
) -> ManagedDataset
```

```python
from cveta2 import ManagedDataset

dataset = ManagedDataset.init(
    "./first",
    reference="Quality/Steel/defects",
    api_url="https://registry.example/classes",
    sources=["cvat:123", "s3://example-bucket/annotations/extra.csv"],
)
print(dataset.directory)
```

## Command examples

```bash
cveta2 dataset get Quality/Steel/defects
```

```bash
cveta2 dataset get --from-version VERSION_ID --output ./older-defects
```

## Python API

```python
ManagedDataset.get(
    reference: str | None = None,
    *,
    version_id: str | None = None,
    output: str | Path | None = None,
) -> ManagedDataset
```

```python
from cveta2 import ManagedDataset

dataset = ManagedDataset.get("Quality/Steel/defects", output="./defects")
print(dataset.metadata.classes)
```

## Command examples

```bash
cveta2 dataset update --from-dir ./defects --output ./next
```

```bash
cveta2 dataset update Quality/Steel/defects --output ./next
```

```bash
cveta2 dataset update --from-version VERSION_ID --output ./next --raw
```

## Python API

```python
ManagedDataset.open(directory).update(
    *,
    output: str | Path | None = None,
    raw: bool = False,
    save_tasks: bool = False,
    skip_validation: bool = True,
) -> ManagedDataset

ManagedDataset.update_from(
    reference: str | None = None,
    *,
    version_id: str | None = None,
    output: str | Path | None = None,
    raw: bool = False,
    save_tasks: bool = False,
    skip_validation: bool = True,
) -> ManagedDataset
```

```python
from cveta2 import ManagedDataset

working_copy = ManagedDataset.open("./defects")
draft = working_copy.update(output="./next")
print(draft.directory)
```

## Command examples

```bash
cveta2 dataset verify ./defects
```

```bash
cveta2 dataset verify ./next --for-publish
```

```bash
cveta2 dataset verify ./next --for-publish --output ./next-review --force-resplit
```

## Python API

```python
ManagedDataset.open(directory).verify(
    *,
    for_publish: bool = False,
    output: str | Path | None = None,
    force_resplit: bool = False,
) -> ManagedVerificationResult | ManagedPublicationPreview
```

```python
from cveta2 import ManagedDataset

result = ManagedDataset.open("./defects").verify()
print(result.ready, result.row_count, result.archive_count)
for finding in result.findings:
    print(finding.code, finding.row_position, finding.message)
```

## Command examples

```bash
cveta2 dataset publish ./next
```

```bash
cveta2 dataset publish ./next --force-resplit
```

## Python API

```python
ManagedDataset.open(directory).publish(*, force_resplit: bool = False) -> Publication
```

```python
from cveta2 import Cveta2Error, ManagedDataset

dataset = ManagedDataset.open("./next")
try:
    publication = dataset.publish()
except Cveta2Error as error:
    print(error)
else:
    print(publication.dataset_id, publication.version)
```

[cveta2](../../README.md) · [Workflows](../workflows.md)
