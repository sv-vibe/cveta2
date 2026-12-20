# cveta2 upload

[English](./upload.md) · [Русский](./upload.ru.md) · **Latviešu**

Izveidojiet jaunu CVAT uzdevumu no CSV, augšupielādējiet trūkstošos attēlus S3 un pārnesiet taisnstūrus un piezīmes. **Atkārtojot sekmīgu augšupielādi, rodas otrs uzdevums.** Pēc pārtraukuma pārbaudiet saglabāto ID un pēc uzaicinājuma turpiniet esošo augšupielādi.

Pieejamos argumentus skatiet ar `cveta2 upload --help`.

## Opcijas

| Arguments | Nozīme |
|---|---|
| `--project` | CVAT projekta nosaukums vai ID |
| `--dataset` | Ievades CSV fails |
| `--labels` | Atlasīt kadrus pēc marķējuma |
| `--in-progress` | Ceļš uz `in_progress.csv` |
| `--image-dir` | Papildu mape attēlu meklēšanai |
| `--name` | Jaunā CVAT uzdevuma nosaukums |
| `--segment-size` | Kadru skaits darbā (noklusējums 100) |
| `--complete` | Pēc augšupielādes atzīmēt visus darbus kā pabeigtus pieņemšanas posmā |
| `--mark-all-deleted` | Atzīmēt visus jaunā uzdevuma kadrus kā dzēstus |
| `--resume` | Turpināt nepabeigtu to pašu datu augšupielādi |

## Komandu piemēri

```bash
cveta2 upload -p "Retail shelves" -d output/dataset.csv --labels scratch --name "scratch-review"
```

```bash
cveta2 upload -p 123 -d output/dataset.csv --labels all --name "recheck" \
  --in-progress output/in_progress.csv --image-dir ~/data/images
```

```bash
cveta2 upload -p 123 -d output/dataset.csv --labels all --name "recheck" \
  --in-progress output/in_progress.csv --image-dir ~/data/images --resume
```

## Python API

```python
cveta2.upload(dataset, project, name, *, labels=None, include_unannotated=False,
              exclude_in_progress=None, image_dirs=None, complete=False,
              mark_all_deleted=False, resume=False, connection=None) -> UploadResult
```

```python
import cveta2

result = cveta2.upload(
    "output/dataset.csv",
    "Retail shelves",
    "scratch-review",
    labels=["scratch"],
    image_dirs=["data/images"],
)
print(result.task_id, result.url)
```

[cveta2](../../README.lv.md) · [Darbplūsmas](../workflows.lv.md)
