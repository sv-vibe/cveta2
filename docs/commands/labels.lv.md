# cveta2 labels

[English](./labels.md) · [Русский](./labels.ru.md) · **Latviešu**

Pirms anotāciju filtrēšanas vai augšupielādes apskatiet projekta marķējumus. Izvēlieties projektu pēc ID vai nosaukuma. Ja nosaukumi sakrīt, izmantojiet skaitlisko ID. Pārbaudiet, vai mērķa projektā ir visi vajadzīgie marķējumi.

Pieejamos argumentus skatiet ar `cveta2 labels --help`.

## Opcijas

| Arguments | Nozīme |
|---|---|
| `--project` | CVAT projekta nosaukums vai ID |
| `--list` | Parādīt sarakstu |

## Komandu piemēri

```bash
cveta2 labels -p "Retail shelves" --list
```

```bash
cveta2 labels -p 123
```

```bash
cveta2 labels
```

## Python API

```python
cveta2.get_labels(project: int | str, *, connection: Connection | None = None) -> list[LabelInfo]
cveta2.update_labels(
    project: int | str,
    *,
    add: list[str] | None = None,
    rename: dict[int, str] | None = None,
    delete: list[int] | None = None,
    recolor: dict[int, str] | None = None,
    connection: Connection | None = None,
) -> None
```

```python
import cveta2

labels = cveta2.get_labels("Retail shelves")
ids = {label.name: label.id for label in labels}
cveta2.update_labels("Retail shelves", add=["rust"], rename={ids["dent"]: "dent_deep"})
```

[cveta2](../../README.lv.md) · [Darbplūsmas](../workflows.lv.md)
