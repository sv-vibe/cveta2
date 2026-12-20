# cveta2 fetch-task

[English](./fetch-task.md) · [Русский](./fetch-task.ru.md) · **Latviešu**

Eksportējiet atlasītos uzdevumus failos `dataset.csv` un `deleted.csv`. Pēc `-t` norādiet ID vai nosaukumus. Ja nelietojat `-p`, projekta noteikšanai norādiet skaitlisku uzdevuma ID. Ar `--completed-only` atlasiet pabeigtos uzdevumus. Ar `--save-tasks` saglabājiet atsevišķus CSV failus, ar `--no-cache` izlaidiet anotāciju kešatmiņu.

Pieejamos argumentus skatiet ar `cveta2 fetch-task --help`.

## Opcijas

| Arguments | Nozīme |
|---|---|
| `--project` | CVAT projekta nosaukums vai ID |
| `--task` | Uzdevuma ID vai nosaukums |
| `--output-dir` | Izvades mape |
| `--completed-only` | Iekļaut tikai pabeigtos uzdevumus |
| `--no-images` | Izlaist lejupielādi no S3 |
| `--images-dir` | Šajā reizē izmantot citu attēlu mapi |
| `--save-tasks` | Saglabāt katra uzdevuma anotācijas atsevišķi |
| `--no-cache` | Nelasīt un nerakstīt anotāciju kešatmiņā |
| `--force` | Vēlreiz lejupielādēt anotācijas un atjaunināt kešatmiņu |

## Komandu piemēri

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

[cveta2](../../README.lv.md) · [Darbplūsmas](../workflows.lv.md)
