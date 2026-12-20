# cveta2 task

**English** · [Русский](./task.ru.md) · [Latviešu](./task.lv.md)

Change frames, labels or the status of jobs in one CVAT task. **Deleting a task or dropping a label is irreversible.** This tool cannot undo frame deletion marks. Verify the project and task ID before each example. The examples are independent and include real deletion commands.

Check the available arguments with `cveta2 task --help`.

## Options

| Argument | Purpose |
|---|---|
| `--project` | CVAT project name or ID |
| `--task` | Task ID or name |
| `--frame` | Frame numbers starting at zero |
| `--image` | Image filenames |
| `--label` | Case-sensitive label name |
| `--yes` | Skip confirmation |
| `--stage` | Set annotation, validation or acceptance stage |
| `--state` | Set job state to new, in-progress, completed or rejected |

## Command examples

```bash
cveta2 task mark-deleted -p "Retail shelves" -t 15 --frame 0 --image img_0025.jpg
```

```bash
cveta2 task drop-label -p "Retail shelves" -t 15 --label scratch --yes
```

```bash
cveta2 task status -p "Retail shelves" -t 15 --stage acceptance --state completed
```

```bash
cveta2 task delete -p "Retail shelves" -t 20 --yes
```

## Python API

```python
cveta2.task_mark_deleted(
    project: int | str,
    task: int | str,
    *,
    frames: Iterable[int] | None = None,
    images: Iterable[str] | None = None,
    connection: Connection | None = None,
) -> int
```

```python
import cveta2

marked = cveta2.task_mark_deleted("Retail shelves", 15, frames=[0], images=["img_0025.jpg"])
print(marked)
```

```python
cveta2.task_drop_label(
    project: int | str,
    task: int | str,
    label: str,
    *,
    connection: Connection | None = None,
) -> int
```

```python
import cveta2

deleted = cveta2.task_drop_label("Retail shelves", 15, "scratch")
print(deleted)
```

```python
cveta2.task_delete(
    project: int | str,
    task: int | str,
    *,
    connection: Connection | None = None,
) -> None
```

```python
import cveta2

cveta2.task_delete("Retail shelves", 20)
```

```python
cveta2.task_set_status(
    project: int | str,
    task: int | str,
    *,
    stage: JobStage | None = None,
    state: JobState | None = None,
    connection: Connection | None = None,
) -> int
```

```python
import cveta2

jobs = cveta2.task_set_status("Retail shelves", 15, stage="acceptance", state="completed")
print(jobs)
```

[cveta2](../../README.md) · [Workflows](../workflows.md)
