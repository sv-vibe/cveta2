# cveta2 fetch-task

**English** · [Русский](./fetch-task.ru.md) · [Latviešu](./fetch-task.lv.md)

Export selected tasks to `dataset.csv` and `deleted.csv`. Pass IDs or names after `-t`. Without `-p`, use a numeric task ID to identify the project. Limit results with `--completed-only`. Use `--save-tasks` for individual CSV files or `--no-cache` to bypass the annotation cache.

Check the available arguments with `cveta2 fetch-task --help`.

## Options

| Argument | Purpose |
|---|---|
| `--project` | CVAT project name or ID |
| `--task` | Task ID or name |
| `--output-dir` | Output directory |
| `--completed-only` | Include only completed tasks |
| `--no-images` | Skip S3 downloads |
| `--images-dir` | Use a different image directory for this run |
| `--save-tasks` | Keep annotations separately for each task |
| `--no-cache` | Bypass the annotation cache for reads and writes |
| `--force` | Download annotations again and refresh the cache |

## Command examples

```bash
cveta2 fetch-task -t 15 20 -o output/
```

```bash
cveta2 fetch-task -p "Retail shelves" -t shelves-batch-07 -o output/ --no-images
```

```bash
cveta2 fetch-task -p "example-org/Retail shelves" -t 15 20 -o output/ --force
```

## Python API

```python
cveta2.fetch_task(
    tasks: Sequence[int | str],
    output_dir: str | Path,
    *,
    project: int | str | None = None,
    completed_only: bool = False,
    images_dir: str | Path | None = None,
    download_images: bool = True,
    cache: Literal["use", "refresh", "off"] = "use",
    save_tasks: bool = False,
    connection: Connection | None = None,
) -> pandas.DataFrame
```

```python
import cveta2

df = cveta2.fetch_task([15, 20], "output/", download_images=False)
print(len(df))
```

[cveta2](../../README.md) · [Workflows](../workflows.md)
