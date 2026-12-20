# cveta2 dataset

[English](./dataset.md) · [Русский](./dataset.ru.md) · **Latviešu**

Apvienojiet CVAT projektus un S3 CSV avotus pārvaldītā datu kopā. Sāciet ar `init` vai ielādējiet esošo versiju ar `get`. Ar `update` sagatavojiet jaunu melnrakstu. Pārskatiet izmaiņas un sadaliet atlikušos attēlus. Pirms `publish` izpildiet `verify --for-publish`. Pirms pārtrauktas darbības atkārtošanas pārbaudiet publikācijas ierakstu.

Atjaunināšana var pārcelt pabeigtos CVAT darbus uz pieņemšanu.

Pieejamos argumentus skatiet ar `cveta2 dataset --help`.

## Opcijas

| Arguments | Nozīme |
|---|---|
| `--clearml-project` | Mērķa projekts ClearML |
| `--dataset-name` | Datu kopas nosaukums bez ceļa atdalītājiem |
| `--api-url` | Klašu reģistra adrese |
| `--source` | Atkārtot katram CVAT projektam vai S3 CSV objektam |
| `--raw` | Saglabāt sākotnējās anotāciju rindas |
| `--save-tasks` | Saglabāt katra uzdevuma anotācijas atsevišķi |
| `--no-skip-validation` | Nemainīt CVAT darbu posmus |
| `--from-version` | Pabeigtās ClearML versijas ID |
| `--output` | Darbības izvades fails vai mape |
| `--from-dir` | Nolasīt vietējo melnrakstu vai darba kopiju bez izmaiņām |
| `--for-publish` | Pārbaudīt publicēšanas prasības bezsaistes pārbaudes vietā |
| `--force-resplit` | Atļaut mainīt no iepriekšējās versijas mantoto sadalījumu |

## Komandu piemēri

```bash
cveta2 dataset init ./first \
  --clearml-project Quality/Steel --dataset-name defects \
  --api-url https://registry.example/classes \
  --source cvat:123 --source cvat:456 --source s3://example-bucket/annotations/extra.csv
```

```bash
cveta2 dataset verify ./first --for-publish
cveta2 dataset publish ./first
```

```bash
cveta2 dataset get Quality/Steel/defects
cveta2 dataset update --from-dir ./defects --output ./next
```

```bash
cveta2 dataset init ./first \
  --clearml-project Quality/Steel --dataset-name defects \
  --api-url https://registry.example/classes \
  --source cvat:123 --source cvat:456
```

```bash
cveta2 dataset init ./first \
  --clearml-project Quality/Steel --dataset-name defects \
  --api-url https://registry.example/classes \
  --source cvat:123 --source s3://example-bucket/annotations/extra.csv \
  --raw --save-tasks
```

## Python API

```python
ManagedDataset.init(
    directory: str | Path,
    *,
    reference: str,
    api_url: str,
    sources: Sequence[str],
    raw: bool = False,
    save_tasks: bool = False,
    skip_validation: bool = True,
) -> ManagedDataset
```

```python
from cveta2 import ManagedDataset

dataset = ManagedDataset.init(
    "./first",
    reference="Quality/Steel/defects",
    api_url="https://registry.example/classes",
    sources=["cvat:123", "s3://example-bucket/annotations/extra.csv"],
)
print(dataset.directory)
```

## Komandu piemēri

```bash
cveta2 dataset get Quality/Steel/defects
```

```bash
cveta2 dataset get --from-version VERSION_ID --output ./older-defects
```

## Python API

```python
ManagedDataset.get(
    reference: str | None = None,
    *,
    version_id: str | None = None,
    output: str | Path | None = None,
) -> ManagedDataset
```

```python
from cveta2 import ManagedDataset

dataset = ManagedDataset.get("Quality/Steel/defects", output="./defects")
print(dataset.metadata.classes)
```

## Komandu piemēri

```bash
cveta2 dataset update --from-dir ./defects --output ./next
```

```bash
cveta2 dataset update Quality/Steel/defects --output ./next
```

```bash
cveta2 dataset update --from-version VERSION_ID --output ./next --raw
```

## Python API

```python
ManagedDataset.open(directory).update(
    *,
    output: str | Path | None = None,
    raw: bool = False,
    save_tasks: bool = False,
    skip_validation: bool = True,
) -> ManagedDataset

ManagedDataset.update_from(
    reference: str | None = None,
    *,
    version_id: str | None = None,
    output: str | Path | None = None,
    raw: bool = False,
    save_tasks: bool = False,
    skip_validation: bool = True,
) -> ManagedDataset
```

```python
from cveta2 import ManagedDataset

working_copy = ManagedDataset.open("./defects")
draft = working_copy.update(output="./next")
print(draft.directory)
```

## Komandu piemēri

```bash
cveta2 dataset verify ./defects
```

```bash
cveta2 dataset verify ./next --for-publish
```

```bash
cveta2 dataset verify ./next --for-publish --output ./next-review --force-resplit
```

## Python API

```python
ManagedDataset.open(directory).verify(
    *,
    for_publish: bool = False,
    output: str | Path | None = None,
    force_resplit: bool = False,
) -> ManagedVerificationResult | ManagedPublicationPreview
```

```python
from cveta2 import ManagedDataset

result = ManagedDataset.open("./defects").verify()
print(result.ready, result.row_count, result.archive_count)
for finding in result.findings:
    print(finding.code, finding.row_position, finding.message)
```

## Komandu piemēri

```bash
cveta2 dataset publish ./next
```

```bash
cveta2 dataset publish ./next --force-resplit
```

## Python API

```python
ManagedDataset.open(directory).publish(*, force_resplit: bool = False) -> Publication
```

```python
from cveta2 import Cveta2Error, ManagedDataset

dataset = ManagedDataset.open("./next")
try:
    publication = dataset.publish()
except Cveta2Error as error:
    print(error)
else:
    print(publication.dataset_id, publication.version)
```

[cveta2](../../README.lv.md) · [Darbplūsmas](../workflows.lv.md)
