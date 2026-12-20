# Workflows

**English** · [Русский](./workflows.ru.md) · [Latviešu](./workflows.lv.md)

Export a project, assign one split per image, validate the CSV and convert to YOLO. For updates, merge by image before assigning new splits. The later examples create and delete CVAT tasks and publish to ClearML. **Run only the steps you need on a test project.**

A full fetch can move completed jobs to acceptance. Use `--no-skip-validation` on `cveta2 fetch` to avoid changing CVAT.

## First export

```bash
cveta2 fetch -p "Retail shelves" -o output/
```

```python
# assign_split.py
import sys

import pandas as pd

src, dst = sys.argv[1], sys.argv[2]
df = pd.read_csv(src, dtype=str, keep_default_na=False)

# Сначала переносим уже заданный split на остальные bbox того же изображения.
assigned = df.loc[df["split"] != "", ["image_name", "split"]].drop_duplicates()
conflicts = assigned.loc[assigned["image_name"].duplicated(), "image_name"]
if not conflicts.empty:
    raise SystemExit(f"Проверьте split у изображений: {', '.join(conflicts.unique())}")
split_of = assigned.set_index("image_name")["split"].to_dict()
missing = df.loc[~df["image_name"].isin(split_of), "image_name"].drop_duplicates()
images = missing.sample(frac=1.0, random_state=42).tolist()

n_train = max(1, int(len(images) * 0.8))
n_val = max(1, int(len(images) * 0.1))
for i, name in enumerate(images):
    if i < n_train:
        split_of[name] = "train"
    elif i < n_train + n_val:
        split_of[name] = "val"
    else:
        split_of[name] = "test"

df["split"] = df["image_name"].map(split_of)
df.to_csv(dst, index=False)
print(df.groupby("split")["image_name"].nunique())
```

```bash
python assign_split.py output/dataset.csv output/dataset-split.csv
```

```bash
cveta2 verify output/dataset-split.csv
```

```bash
cveta2 convert --to-yolo -d output/dataset-split.csv -o output/yolo --image-dir /home/user/data/images
```

## Update

```bash
cveta2 whats-new -p "Retail shelves" -d old/dataset.csv
```

```bash
cveta2 fetch -p "Retail shelves" -o output/new/
```

```bash
cveta2 merge --old old/dataset-split.csv --new output/new/dataset.csv \
  --deleted output/new/deleted.csv --in-progress output/new/in_progress.csv \
  -o merged.csv
```

```bash
python assign_split.py merged.csv merged-split.csv
cveta2 convert --to-yolo -d merged-split.csv -o output/yolo-v2 --image-dir /home/user/data/images
```

## Review predictions

```yaml
names:
  0: scratch
  1: dent
```

```bash
cveta2 convert --from-yolo -i output/predictions -o output/predictions.csv \
  --names-file names.yaml --image-dir /home/user/data/images
```

```bash
cveta2 upload -p "Retail shelves" -d output/predictions.csv --labels all \
  --name "shelves-preannot-01" --image-dir /home/user/data/images
```

```bash
cveta2 task status -p "Retail shelves" -t 30 --stage acceptance --state completed
```

```bash
cveta2 fetch-task -p "Retail shelves" -t 30 -o output/reviewed/
```

```bash
cveta2 task mark-deleted -p "Retail shelves" -t 30 --image shelf_0011.jpg
cveta2 task drop-label -p "Retail shelves" -t 30 --label dent --yes
```

```bash
cveta2 ignore -p "Retail shelves" --add 30 -d "предразметка, не проверена"
cveta2 ignore --list
```

```bash
cveta2 task delete -p "Retail shelves" -t 30 --yes
cveta2 ignore -p "Retail shelves" --remove 30
```

## Publish

```yaml
publication:
  clearml:
    project: Quality/Steel
    dataset: defects
  api_url: https://registry.example/classes
```

```bash
cveta2 fetch -p "Retail shelves" -o out/fetch
```

```bash
cveta2 verify out/fetch
```

```bash
python assign_split.py out/fetch-prepared/dataset.csv out/fetch-prepared/dataset.csv
```

```bash
cveta2 upload-dataset out/fetch-prepared
```

## Upgrade

```bash
cveta2 setup
```

```bash
cveta2 doctor
```

```bash
cveta2 fetch -p "Retail shelves" -o output/
```

[cveta2](../README.md)
