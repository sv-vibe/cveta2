# Datu kopas faili

[English](./dataset-format.md) · [Русский](./dataset-format.ru.md) · **Latviešu**

Augšējā kreisā un apakšējā labā stūra koordinātas norādiet pikseļos. Marķējumus saglabājiet kā tekstu. Katrs attēls pieder vienai kopas daļai. Sagatavošanai izmantojiet eksporta mapi, publicēšanai — sagatavoto mapi. Pārvaldītas kopas melnrakstā ir arī avotu momentuzņēmums, uzdevumu vēsture un klases.

```csv
attributes
"{""цвет"": ""красный""}"
```

## Eksports

```text
output/
├── dataset.csv
├── obsolete.csv
├── in_progress.csv
├── deleted.csv
└── dataset.yaml
```

## Sagatavotais komplekts

```text
prepared/
├── sources.tar.gz
├── broken-images.csv
├── report.json
├── dataset.csv           только если ready
├── dataset.yaml          только если ready
├── tasks.yaml            только если ready
└── publication.json      после upload-dataset
```

```yaml
clearml:
  project: Quality/Steel
  dataset: defects
  output_uri: s3://example-bucket/.clearml
schema_version: 1
api_url: https://registry.example/classes
classes:
  scratch:
    prod_id: 1
    empty: false
    alt_names: []
images:
  local_root:
  - /data/cache-a/images
  s3_root:
  - s3://example-bucket/images
```

```yaml
included:
- 5
obsolete:
- 1
- 2
- 3
- 4
```

## Pārvaldītas datu kopas

```text
first/
├── dataset.yaml
├── snapshot.yaml
├── tasks.csv
├── classes.yaml
├── dataset.csv
├── extended/
│   ├── obsolete.csv.tar.gz
│   ├── in_progress.csv.tar.gz
│   ├── deleted.csv.tar.gz
│   ├── raw.csv.tar.gz            только с --raw
│   ├── .tasks/
│   │   └── task_15.csv.tar.gz    только с --save-tasks
│   └── sources/                  архивы источников, если они есть
│       ├── source_0.csv.tar.gz
│       └── source_1.csv.tar.gz
└── .cveta2/
    └── splits.yaml               после dataset update, если split есть
```

```text
first/
├── report.json
├── errors.csv
├── publication.json                   после успешной публикации
└── .cveta2/
    ├── publication.lock
    ├── publish-…/                     временный, пока идёт публикация
    └── publication-pending.json       пока публикация не завершена
```

```text
defects/
├── dataset.yaml
├── snapshot.yaml
├── tasks.csv
├── classes.yaml
├── dataset.csv
├── extended/
│   ├── …
│   └── sources/       если они есть в версии
│       └── …
└── .cveta2/
    ├── checkout.yaml
    └── splits.yaml
```

```yaml
format: cveta2-managed
schema_version: 2
clearml:
  project: Quality/Steel
  dataset: defects
  output_uri: s3://example-bucket/.clearml
api_url: https://registry.example/classes
sources:
- type: cvat-project
  project_id: 123
- type: cvat-project
  project_id: 456
- type: s3-csv
  uri: s3://example-bucket/annotations/extra.csv
images:
  local_root:
  - /data/cache-a/images/example-org/Retail shelves.123
  s3_root: []
```

```yaml
format: cveta2-managed-snapshot
schema_version: 4
observed_at: '2026-12-02T23:01:49.589709+00:00'
expected_parent: null
sources:
- host: https://cvat.example
  organization: example-org
  type: cvat-project
  project_id: 123
  ignored_task_ids:
  - 16
- host: https://cvat.example
  organization: example-org
  type: cvat-project
  project_id: 456
  ignored_task_ids: []
- type: s3-csv
  uri: s3://example-bucket/annotations/extra.csv
  version_id: 3HL4kqtJlcpXroDTDmJ
  etag: '"9b2cf535f27731c974343645a3985328"'
extended:
  raw: false
  save_tasks: false
  archives:
  - extended/obsolete.csv.tar.gz
  - extended/in_progress.csv.tar.gz
  - extended/deleted.csv.tar.gz
  - extended/sources/source_0.csv.tar.gz
  - extended/sources/source_1.csv.tar.gz
  - extended/sources/source_2.csv.tar.gz
```

```csv
source_index,task_id,task_status,task_updated_at,outcome,job_id,job_type,start_frame,stop_frame,job_stage,job_state,job_updated_at
0,15,completed,2026-12-01T10:00:00+00:00,read,150,annotation,0,1,acceptance,completed,2026-12-01T10:00:00+00:00
0,16,completed,2026-12-01T10:00:00+00:00,ignored,160,annotation,0,1,acceptance,completed,2026-12-01T10:00:00+00:00
1,31,completed,2026-12-01T10:00:00+00:00,read,310,annotation,0,4,acceptance,completed,2026-12-01T10:00:00+00:00
1,31,completed,2026-12-01T10:00:00+00:00,read,311,ground_truth,0,4,annotation,new,2026-12-01T10:00:00+00:00
```

```yaml
classes:
- api:
    id: 11
    number: 1
    name: scratch
    isCritical: true
    threshold: 0.5
  retired: false
  old_names: []
  is_empty: false
- api:
    id: 12
    number: 2
    name: dent
    threshold: 0.5
  retired: false
  old_names: []
  is_empty: false
```

```python
import pandas as pd

deleted = pd.read_csv("first/extended/deleted.csv.tar.gz")
obsolete = pd.read_csv("first/extended/obsolete.csv.tar.gz")
print(obsolete[["image_name", "instance_label", "task_id"]])
```

```yaml
dataset: defects
format: cveta2-managed-checkout
project: Quality/Steel
schema_version: 1
version_id: 0123456789abcdef0123456789abcdef
```

```yaml
a.jpg: train
b.jpg: train
c.jpg: val
```

```csv
image_name,image_width,image_height,instance_shape,instance_label,bbox_x_tl,bbox_y_tl,bbox_x_br,bbox_y_br,issue_text,issue_state
d.jpg,64,48,box,scratch,30.0,5.0,50.0,25.0,,
d.jpg,64,48,box,crack,4.0,4.0,20.0,20.0,Unknown class: 'crack' Inspect this annotation and correct the reported problem.,new
e.jpg,64,48,,,0,0,64,48,Box extends outside image bounds 0..64 x 0..48; image/task is rejected. Inspect the frame and correct the reported problem. The issue position covers the whole frame.,new
```

```json
{
  "dataset_id": "0123456789abcdef0123456789abcdef",
  "version": "1.0.0",
  "destination": {
    "project": "Quality/Steel",
    "dataset": "defects"
  },
  "expected_parent": null
}
```

[cveta2](../README.lv.md)
