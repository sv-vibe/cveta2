# cveta2 labels

**English** · [Русский](./labels.ru.md) · [Latviešu](./labels.lv.md)

List project labels before filtering or uploading annotations. Select a project by ID or name. If names collide, use the numeric ID. Verify that every label you intend to upload exists in the target project.

Check the available arguments with `cveta2 labels --help`.

## Options

| Argument | Purpose |
|---|---|
| `--project` | CVAT project name or ID |
| `--list` | Display the list |

## Command examples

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

[cveta2](../../README.md) · [Workflows](../workflows.md)
