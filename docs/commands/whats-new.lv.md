# cveta2 whats-new

[English](./whats-new.md) · [Русский](./whats-new.ru.md) · **Latviešu**

Salīdziniet pabeigtos CVAT uzdevumus ar iepriekšējo eksportu, nelejupielādējot anotācijas un attēlus. Pabeigts darbs anotēšanas posmā var nebūt sarakstā, bet pēc pieņemšanas parādīties nākamajā pilnajā eksportā.

Pieejamos argumentus skatiet ar `cveta2 whats-new --help`.

## Opcijas

| Arguments | Nozīme |
|---|---|
| `--project` | CVAT projekta nosaukums vai ID |
| `--dataset` | Ievades CSV fails |

## Komandu piemēri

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

[cveta2](../../README.lv.md) · [Darbplūsmas](../workflows.lv.md)
