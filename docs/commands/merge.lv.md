# cveta2 merge

[English](./merge.md) · [Русский](./merge.ru.md) · **Latviešu**

Apvienojiet divus lokālos CSV failus, saglabājot katra attēla anotācijas kopā. Iekļaujiet jaunos dzēsto un apstrādē esošo attēlu sarakstus, lai neatjaunotu noņemtos attēlus. Lietojiet `--by-task` tikai tad, ja abos failos ir `task_id`. **Izvades fails tiek pārrakstīts.** Pēc tam pārbaudiet sadalījumu.

Pieejamos argumentus skatiet ar `cveta2 merge --help`.

## Opcijas

| Arguments | Nozīme |
|---|---|
| `--old` | Iepriekšējais CSV fails |
| `--new` | Jaunais CSV fails |
| `--deleted` | Izņemt dzēšanas failā norādītos attēlus |
| `--in-progress` | Ceļš uz `in_progress.csv` |
| `--output` | Darbības izvades fails vai mape |
| `--by-task` | Atrisināt konfliktus pēc uzdevuma ID |

## Komandu piemēri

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

[cveta2](../../README.lv.md) · [Darbplūsmas](../workflows.lv.md)
