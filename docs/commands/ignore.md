# cveta2 ignore

**English** · [Русский](./ignore.ru.md) · [Latviešu](./ignore.lv.md)

Exclude a task from fetches without deleting it from CVAT. Use `--list` to inspect all lists offline, `--add` with a reason to exclude a task, or `--remove` to include it again. Changes affect the shared project configuration.

Check the available arguments with `cveta2 ignore --help`.

## Options

| Argument | Purpose |
|---|---|
| `--project` | CVAT project name or ID |
| `--add` | Exclude tasks by ID or name |
| `--remove` | Remove tasks from the exclusion list |
| `--list` | Display the list |
| `--description` | Record a reason when adding a task |
| `--silent` | Suppress the skip warning for the new entry |

## Command examples

```bash
cveta2 ignore -p "Retail shelves" --add 15 -d "разметка переделывается"
```

```bash
cveta2 ignore -p "Retail shelves" --remove 15 shelves-batch-08
```

```bash
cveta2 ignore --list
```

## YAML

```yaml
projects:
  shelves:
    id: 123
    ignore:
      - id: 15
        name: shelves-batch-07
        description: разметка переделывается
      - id: 20
        name: shelves-batch-08
        silent: true
```

## Python API

```python
cveta2.ignore(project, *, add=None, remove=None, description="", silent=False, connection=None) -> list[IgnoredTask]
```

```python
import cveta2

entries = cveta2.ignore("Retail shelves", add=[15], description="разметка переделывается")
for entry in entries:
    print(entry.id, entry.name, entry.description, entry.silent)

cveta2.ignore("Retail shelves", remove=[15])
```

[cveta2](../../README.md) · [Workflows](../workflows.md)
