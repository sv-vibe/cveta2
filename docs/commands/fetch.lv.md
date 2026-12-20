# cveta2 fetch

[English](./fetch.md) · [Русский](./fetch.ru.md) · **Latviešu**

Eksportējiet CVAT projektu un lejupielādējiet attēlus no S3. **Pēc noklusējuma pabeigtie anotēšanas darbi var pāriet uz pieņemšanu un netiek pārcelti atpakaļ.** Lai tikai lasītu CVAT datus, pievienojiet `--no-skip-validation`. Ar `--no-images` izlaidiet attēlu lejupielādi. Pārbaudiet `dataset.csv`, `obsolete.csv`, `in_progress.csv` un `deleted.csv`. Pirms apmācības katram attēlam piešķiriet datu kopas daļu.

Pieejamos argumentus skatiet ar `cveta2 fetch --help`.

## Opcijas

| Arguments | Nozīme |
|---|---|
| `--project` | CVAT projekta nosaukums vai ID |
| `--output-dir` | Izvades mape |
| `--raw` | Saglabāt sākotnējās anotāciju rindas |
| `--completed-only` | Iekļaut tikai pabeigtos uzdevumus |
| `--no-skip-validation` | Nemainīt CVAT darbu posmus |
| `--no-images` | Izlaist lejupielādi no S3 |
| `--images-dir` | Šajā reizē izmantot citu attēlu mapi |
| `--save-tasks` | Saglabāt katra uzdevuma anotācijas atsevišķi |
| `--no-cache` | Nelasīt un nerakstīt anotāciju kešatmiņā |
| `--force` | Vēlreiz lejupielādēt anotācijas un atjaunināt kešatmiņu |

## Komandu piemēri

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

[cveta2](../../README.lv.md) · [Darbplūsmas](../workflows.lv.md)
