# Managed dataset lifecycle

**English** · [Русский](./managed-workflow.ru.md) · [Latviešu](./managed-workflow.lv.md)

Initialize a draft, check class IDs and assign splits in the CSV. Resolve blocking findings in the review report before publication. Retrieve the finalized version to verify it offline. Update into a separate directory and review changed classes and new images before publishing again.

A full fetch can move completed jobs to acceptance. Use `--no-skip-validation` on `cveta2 fetch` to avoid changing CVAT.

## Prepare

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

## Verify

```bash
cveta2 dataset verify ./first --for-publish
```

```csv
image_name,instance_label,bbox_x_tl,bbox_y_tl,bbox_x_br,bbox_y_br,issue_text,issue_state
000000000009.jpg,person,1.0,1.0,5.0,5.0,,
000000000009.jpg,bicycle,10,10,30,30,,
000000000009.jpg,car,40,10,60,30,"The box belongs to class 2 'car', which classes.yaml marks is_empty: true. Remove the box or change the expectation. Inspect this annotation and correct the reported problem.",new
```

## Publish

```bash
cveta2 dataset publish ./first
```

## Retrieve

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

## Update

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

## Corrections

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

[cveta2](../README.md)
