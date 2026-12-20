# cveta2 upload-dataset

[English](./upload-dataset.md) · [Русский](./upload-dataset.ru.md) · **Latviešu**

Publicējiet ar `verify` sagatavoto mapi ClearML. Vispirms pārbaudiet pašreizējos failus, attēlu sadalījumu un iepriekšējo versiju. Katra publicēšana izveido jaunu pabeigtu versiju un neaizstāj iepriekšējo. Pēc pārtraukuma pirms atkārtošanas pārbaudiet norādīto versijas ID.

Pieejamos argumentus skatiet ar `cveta2 upload-dataset --help`.

## Opcijas

| Arguments | Nozīme |
|---|---|
| `--force-resplit` | Atļaut mainīt no iepriekšējās versijas mantoto sadalījumu |

## Komandu piemēri

```bash
cveta2 upload-dataset output/prepared-1
```

```bash
cveta2 upload-dataset output/prepared-1 --force-resplit
```

## Python API

```python
def upload_dataset(prepared_dir: str | Path, *, force_resplit: bool = False) -> Publication
```

```python
import cveta2

# Назначение, API классов и корни берутся из черновика output/fetch/dataset.yaml.
prepared = cveta2.prepare_dataset("output/fetch", output_dir="output/prepared-1")
if prepared.ready and not prepared.pending:
    publication = cveta2.upload_dataset(prepared.directory)
    print(publication.dataset_id, publication.version)
```

[cveta2](../../README.lv.md) · [Darbplūsmas](../workflows.lv.md)
