# cveta2 upload-dataset

**English** · [Русский](./upload-dataset.ru.md) · [Latviešu](./upload-dataset.lv.md)

Publish the prepared directory produced by `verify` to ClearML. Check the current files, image splits and parent version first. Every publication creates a new finalized version. It cannot replace a previous one. After interruption check the reported version ID before retrying.

Check the available arguments with `cveta2 upload-dataset --help`.

## Options

| Argument | Purpose |
|---|---|
| `--force-resplit` | Permit changes to splits inherited from the parent version |

## Command examples

```bash
cveta2 upload-dataset output/prepared-1
```

```bash
cveta2 upload-dataset output/prepared-1 --force-resplit
```

## Python API

```python
def upload_dataset(prepared_dir: str | Path, *, force_resplit: bool = False) -> Publication
```

```python
import cveta2

# Назначение, API классов и корни берутся из черновика output/fetch/dataset.yaml.
prepared = cveta2.prepare_dataset("output/fetch", output_dir="output/prepared-1")
if prepared.ready and not prepared.pending:
    publication = cveta2.upload_dataset(prepared.directory)
    print(publication.dataset_id, publication.version)
```

[cveta2](../../README.md) · [Workflows](../workflows.md)
