# cveta2 ignore

[English](./ignore.md) · [Русский](./ignore.ru.md) · **Latviešu**

Izlaidiet uzdevumu eksportā, saglabājot to CVAT. Ar `--list` apskatiet visus sarakstus bezsaistē. Ar `--add` pievienojiet uzdevumu un pamatojumu, ar `--remove` atkal iekļaujiet to eksportā. Izmaiņas ietekmē kopīgo projekta konfigurāciju.

Pieejamos argumentus skatiet ar `cveta2 ignore --help`.

## Opcijas

| Arguments | Nozīme |
|---|---|
| `--project` | CVAT projekta nosaukums vai ID |
| `--add` | Izslēgt uzdevumus pēc ID vai nosaukuma |
| `--remove` | Izņemt uzdevumus no izņēmumu saraksta |
| `--list` | Parādīt sarakstu |
| `--description` | Pievienojot uzdevumu, norādīt iemeslu |
| `--silent` | Jaunajam ierakstam nerādīt brīdinājumu par izlaišanu |

## Komandu piemēri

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

[cveta2](../../README.lv.md) · [Darbplūsmas](../workflows.lv.md)
