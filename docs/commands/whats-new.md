# cveta2 whats-new

**English** · [Русский](./whats-new.ru.md) · [Latviešu](./whats-new.lv.md)

Compare completed CVAT tasks with an earlier export without downloading annotations or images. A completed job still in the annotation stage may be absent from this list but included by the next full fetch after acceptance.

Check the available arguments with `cveta2 whats-new --help`.

## Options

| Argument | Purpose |
|---|---|
| `--project` | CVAT project name or ID |
| `--dataset` | Input CSV file |

## Command examples

```bash
cveta2 whats-new -p "Retail shelves" -d output/dataset.csv
```

```bash
cveta2 whats-new -p 123 -d output/dataset.csv
```

## Python API

```python
cveta2.whats_new(
    project: int | str,
    dataset: str | Path,
    *,
    connection: Connection | None = None,
) -> WhatsNewResult
```

```python
import cveta2

result = cveta2.whats_new("Retail shelves", "output/dataset.csv")
for task in result.tasks:
    print(task.id, task.name)
```

[cveta2](../../README.md) · [Workflows](../workflows.md)
