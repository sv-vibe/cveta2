# cveta2 merge

**English** · [Русский](./merge.ru.md) · [Latviešu](./merge.lv.md)

Combine two local CSV files while keeping each image’s annotations together. Include the new deletion and in-progress lists to avoid restoring removed images. Use `--by-task` only if both files contain `task_id`. **The output path is overwritten.** Check the split assignments afterwards.

Check the available arguments with `cveta2 merge --help`.

## Options

| Argument | Purpose |
|---|---|
| `--old` | Previous CSV |
| `--new` | New CSV |
| `--deleted` | Remove images listed in the deletion file |
| `--in-progress` | Path to `in_progress.csv` |
| `--output` | Output file or directory for this operation |
| `--by-task` | Resolve conflicts by task ID |

## Command examples

```bash
cveta2 merge --old old/dataset.csv --new output/dataset.csv -o merged.csv
```

```bash
cveta2 merge --old old/dataset.csv --new output/dataset.csv \
  --deleted output/deleted.csv --in-progress output/in_progress.csv -o merged.csv
```

```bash
cveta2 merge --old a.csv --new b.csv --by-task -o merged.csv
```

## Python API

```python
cveta2.merge(
    old: str | Path,
    new: str | Path,
    output: str | Path,
    *,
    deleted: str | Path | None = None,
    in_progress: str | Path | None = None,
    by_task: bool = False,
) -> pandas.DataFrame
```

```python
import cveta2

merged = cveta2.merge(
    "old/dataset.csv",
    "output/dataset.csv",
    "merged.csv",
    deleted="output/deleted.csv",
    in_progress="output/in_progress.csv",
)
print(len(merged))
```

[cveta2](../../README.md) · [Workflows](../workflows.md)
