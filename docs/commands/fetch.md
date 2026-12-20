# cveta2 fetch

**English** · [Русский](./fetch.ru.md) · [Latviešu](./fetch.lv.md)

Export a CVAT project and download images from S3. **By default, completed annotation jobs can move to acceptance and are not moved back.** Add `--no-skip-validation` for read-only access to CVAT. Use `--no-images` to skip image downloads. Review `dataset.csv`, `obsolete.csv`, `in_progress.csv` and `deleted.csv`. Assign a split to each image before training.

Check the available arguments with `cveta2 fetch --help`.

## Options

| Argument | Purpose |
|---|---|
| `--project` | CVAT project name or ID |
| `--output-dir` | Output directory |
| `--raw` | Keep raw annotation rows |
| `--completed-only` | Include only completed tasks |
| `--no-skip-validation` | Leave CVAT job stages unchanged |
| `--no-images` | Skip S3 downloads |
| `--images-dir` | Use a different image directory for this run |
| `--save-tasks` | Keep annotations separately for each task |
| `--no-cache` | Bypass the annotation cache for reads and writes |
| `--force` | Download annotations again and refresh the cache |

## Command examples

```bash
cveta2 fetch -p "Retail shelves" -o output/
```

```bash
cveta2 fetch -p 123 -o output/ --no-images
```

```bash
cveta2 fetch -p "example-org/Retail shelves" -o output/ --images-dir ~/data/retail --raw
```

## YAML

```yaml
clearml:
  project: Quality/Steel
  dataset: defects
  output_uri: s3://example-bucket/.clearml
api_url: https://registry.example/classes
empty_classes:
- 12
images:
  local_root:
  - /home/user/data/images/Retail shelves
  s3_root:
  - s3://example-bucket/images
```

## Python API

```python
cveta2.fetch(
    project: int | str,
    output_dir: str | Path,
    *,
    completed_only: bool = False,
    skip_validation: bool = True,
    raw: bool = False,
    images_dir: str | Path | None = None,
    download_images: bool = True,
    cache: Literal["use", "refresh", "off"] = "use",
    save_tasks: bool = False,
    connection: Connection | None = None,
) -> PartitionResult
```

```python
import cveta2

result = cveta2.fetch("Retail shelves", "output/", download_images=False)
print(len(result.dataset), len(result.obsolete), len(result.in_progress))
```

[cveta2](../../README.md) · [Workflows](../workflows.md)
