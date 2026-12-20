# cveta2 upload

**English** · [Русский](./upload.ru.md) · [Latviešu](./upload.lv.md)

Create a new CVAT task from a CSV, upload missing images to S3 and transfer boxes and issues. **Repeating a successful upload creates a second task.** After an interruption check the saved task ID and resume the existing upload when prompted.

Check the available arguments with `cveta2 upload --help`.

## Options

| Argument | Purpose |
|---|---|
| `--project` | CVAT project name or ID |
| `--dataset` | Input CSV file |
| `--labels` | Select frames by label |
| `--in-progress` | Path to `in_progress.csv` |
| `--image-dir` | Additional image search directory |
| `--name` | New CVAT task name |
| `--segment-size` | Frames per job (default 100) |
| `--complete` | Mark all jobs completed in acceptance after upload |
| `--mark-all-deleted` | Mark every frame in the new task as deleted |
| `--resume` | Continue an unfinished upload of the same data |

## Command examples

```bash
cveta2 upload -p "Retail shelves" -d output/dataset.csv --labels scratch --name "scratch-review"
```

```bash
cveta2 upload -p 123 -d output/dataset.csv --labels all --name "recheck" \
  --in-progress output/in_progress.csv --image-dir ~/data/images
```

```bash
cveta2 upload -p 123 -d output/dataset.csv --labels all --name "recheck" \
  --in-progress output/in_progress.csv --image-dir ~/data/images --resume
```

## Python API

```python
cveta2.upload(dataset, project, name, *, labels=None, include_unannotated=False,
              exclude_in_progress=None, image_dirs=None, complete=False,
              mark_all_deleted=False, resume=False, connection=None) -> UploadResult
```

```python
import cveta2

result = cveta2.upload(
    "output/dataset.csv",
    "Retail shelves",
    "scratch-review",
    labels=["scratch"],
    image_dirs=["data/images"],
)
print(result.task_id, result.url)
```

[cveta2](../../README.md) · [Workflows](../workflows.md)
