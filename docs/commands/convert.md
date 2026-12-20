# cveta2 convert

**English** · [Русский](./convert.ru.md) · [Latviešu](./convert.lv.md)

Convert a split CSV to YOLO or COCO for training, or convert YOLO predictions back to CSV for review. Check image paths and the class mapping in `dataset.yaml` before using the output. Inspect warnings about boxes clipped to image bounds.

Check the available arguments with `cveta2 convert --help`.

## Options

| Argument | Purpose |
|---|---|
| `--to-yolo` | Convert CSV to YOLO |
| `--from-yolo` | Convert YOLO to CSV |
| `--to-coco` | Convert CSV to COCO |
| `--dataset` | Input CSV file |
| `--input` | YOLO source directory |
| `--output` | Output file or directory for this operation |
| `--link-mode` | Image placement method (default `auto`) |
| `--image-dir` | Additional image search directory |
| `--names-file` | YAML class names when dataset.yaml is absent |
| `--read-all-sizes` | Compatibility option. Image headers are always read. |

## Command examples

```bash
cveta2 convert --to-yolo -d ~/data/merged.csv -o output/yolo --image-dir ~/data/images
```

```bash
cveta2 convert --to-coco -d ~/data/merged.csv -o output/coco --image-dir ~/data/images
```

```bash
cveta2 convert --from-yolo -i output/predictions -o output/predictions.csv \
  --names-file ~/data/names.yaml --image-dir ~/data/images
```

## YAML

```yaml
names:
  0: dent
  1: rust
  2: scratch
path: /home/user/output/yolo
test: images/test
train: images/train
val: images/val
```

## JSON

```json
{
  "images": [{"id": 1, "file_name": "shelf_004.jpg", "width": 640, "height": 488}],
  "annotations": [
    {"id": 1, "image_id": 1, "category_id": 2, "bbox": [130.13, 51.85, 48.08, 57.24], "area": 2752.1, "iscrowd": 0}
  ],
  "categories": [{"id": 1, "name": "dent", "supercategory": "none"}, {"id": 2, "name": "rust", "supercategory": "none"}]
}
```

## Python API

```python
cveta2.convert_to_yolo(dataset, output_dir, *, image_dirs=None, link_mode="auto") -> pathlib.Path
cveta2.convert_to_coco(dataset, output_dir, *, image_dirs=None, link_mode="auto") -> pathlib.Path
cveta2.convert_from_yolo(input_dir, output_csv, *, names_file=None, read_all_sizes=True, image_dirs=None) -> pathlib.Path
```

```python
import cveta2

out = cveta2.convert_to_yolo(
    "data/merged.csv",
    "output/yolo",
    image_dirs=["data/images"],
    link_mode="hardlink",
)
print(out / "dataset.yaml")
```

[cveta2](../../README.md) · [Workflows](../workflows.md)
