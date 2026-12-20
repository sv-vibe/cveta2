# cveta2 task

[English](./task.md) · [Русский](./task.ru.md) · **Latviešu**

Mainiet kadrus, marķējumus vai darbu statusu vienā CVAT uzdevumā. **Uzdevuma vai marķējuma dzēšana ir neatgriezeniska.** Rīks nevar noņemt kadru dzēšanas atzīmes. Pirms katra piemēra pārbaudiet projektu un uzdevuma ID. Piemēri ir neatkarīgi un ietver īstas dzēšanas komandas.

Pieejamos argumentus skatiet ar `cveta2 task --help`.

## Opcijas

| Arguments | Nozīme |
|---|---|
| `--project` | CVAT projekta nosaukums vai ID |
| `--task` | Uzdevuma ID vai nosaukums |
| `--frame` | Kadru numuri, sākot no nulles |
| `--image` | Attēlu failu nosaukumi |
| `--label` | Marķējuma nosaukums, ievērojot burtu reģistru |
| `--yes` | Izlaist apstiprinājumu |
| `--stage` | Iestatīt anotēšanas, pārbaudes vai pieņemšanas posmu |
| `--state` | Darba stāvoklis — new, in-progress, completed vai rejected |

## Komandu piemēri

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

[cveta2](../../README.lv.md) · [Darbplūsmas](../workflows.lv.md)
