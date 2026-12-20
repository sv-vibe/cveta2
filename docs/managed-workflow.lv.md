# Pārvaldītas datu kopas versijas

[English](./managed-workflow.md) · [Русский](./managed-workflow.ru.md) · **Latviešu**

Izveidojiet melnrakstu, pārbaudiet klašu ID un sadaliet attēlus CSV failā. Pirms publicēšanas novērsiet pārskatā norādītās bloķējošās kļūdas. Ielādējiet pabeigto versiju pārbaudei bezsaistē. Atjauninājumu sagatavojiet atsevišķā mapē un pārskatiet mainītās klases un jaunos attēlus.

Pilns eksports var pārcelt pabeigtos darbus uz pieņemšanu. Lai nemainītu CVAT, komandai `cveta2 fetch` pievienojiet `--no-skip-validation`.

## Sagatavošana

```bash
cveta2 dataset init ./first --clearml-project Quality/Steel --dataset-name defects \
  --api-url https://registry.example/classes \
  --source cvat:123 --source cvat:456 \
  --source s3://example-bucket/annotations/extra.csv
```

```yaml
clearml:
  project: Quality/Steel
  dataset: defects
  output_uri: s3://example-bucket/.clearml
```

```yaml
classes:
- api:
    id: 85
    number: 0
    name: person
    # techClass, isPeriodical, isCritical, threshold
  retired: false
  old_names: []
  is_empty: false
- api:
    id: 86
    number: 1
    name: bicycle
    # techClass, isPeriodical, isCritical, threshold
  retired: false
  old_names: []
  is_empty: false
```

```yaml
- api:
    id: 86
    number: 1
    name: bicycle
    # techClass, isPeriodical, isCritical, threshold
  retired: false
  old_names: []
  is_empty: true
```

```python
import pandas as pd

rows = pd.read_csv("first/dataset.csv", dtype=str, keep_default_na=False)
splits = {
    "000000000009.jpg": "train",
    "000000000025.jpg": "train",
    "000000000030.jpg": "train",
    "000000000034.jpg": "val",
    "000000000036.jpg": "train",
}
rows["split"] = rows["image_name"].map(splits).fillna("")
print(rows.loc[rows["split"] == "", "image_name"].unique())
rows.to_csv("first/dataset.csv", index=False)
```

## Pārbaude

```bash
cveta2 dataset verify ./first --for-publish
```

```csv
image_name,instance_label,bbox_x_tl,bbox_y_tl,bbox_x_br,bbox_y_br,issue_text,issue_state
000000000009.jpg,person,1.0,1.0,5.0,5.0,,
000000000009.jpg,bicycle,10,10,30,30,,
000000000009.jpg,car,40,10,60,30,"The box belongs to class 2 'car', which classes.yaml marks is_empty: true. Remove the box or change the expectation. Inspect this annotation and correct the reported problem.",new
```

## Publicēšana

```bash
cveta2 dataset publish ./first
```

## Ielāde

```bash
cveta2 dataset get Quality/Steel/defects --output ./published
```

```bash
cp -r ./published /home/user/offline/defects
cveta2 dataset verify /home/user/offline/defects
```

```python
import pandas as pd

obsolete = pd.read_csv("/home/user/offline/defects/extended/obsolete.csv.tar.gz")
print(obsolete[["image_name", "instance_label", "task_id"]])
```

## Atjaunināšana

```bash
cveta2 dataset update Quality/Steel/defects --output ./next
```

```python
import pandas as pd

rows = pd.read_csv("next/dataset.csv", dtype=str, keep_default_na=False)
print(rows.loc[rows["split"] == "", "image_name"].unique())
```

```bash
cveta2 dataset verify ./next --for-publish
cveta2 dataset publish ./next
```

```yaml
- api:
    id: 85
    number: 0
    name: pedestrian
    # techClass, isPeriodical, isCritical, threshold
  retired: false
  old_names:
  - person
  is_empty: false
```

## Labojumi

```bash
cveta2 upload -p 123 -d ./first-review/errors.csv --labels all \
  --name "defects review 1" --image-dir /data/cache-a/images --segment-size 20
```

```bash
cveta2 dataset update --from-dir ./first --output ./second
```

```bash
cveta2 dataset update Quality/Steel/defects --output ./second
```

```bash
cveta2 dataset verify ./second --for-publish
cveta2 dataset publish ./second
```

```bash
cveta2 dataset update Quality/Steel/defects --output ./next-2
```

```bash
cveta2 dataset publish ./first
```

[cveta2](../README.lv.md)
