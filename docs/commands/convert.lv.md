# cveta2 convert

[English](./convert.md) · [Русский](./convert.ru.md) · **Latviešu**

Pārveidojiet sadalītu CSV datni YOLO vai COCO formātā apmācībai vai pārvērtiet YOLO prognozes atpakaļ CSV formātā pārbaudei. Pārbaudiet attēlu ceļus un klašu atbilstību failā `dataset.yaml`. Pievērsiet uzmanību brīdinājumiem par taisnstūriem, kas apgriezti līdz attēla robežām.

Pieejamos argumentus skatiet ar `cveta2 convert --help`.

## Opcijas

| Arguments | Nozīme |
|---|---|
| `--to-yolo` | Pārveidot CSV uz YOLO |
| `--from-yolo` | Pārveidot YOLO uz CSV |
| `--to-coco` | Pārveidot CSV uz COCO |
| `--dataset` | Ievades CSV fails |
| `--input` | YOLO avota mape |
| `--output` | Darbības izvades fails vai mape |
| `--link-mode` | Attēlu izvietošanas metode (noklusējums `auto`) |
| `--image-dir` | Papildu mape attēlu meklēšanai |
| `--names-file` | Klašu nosaukumi YAML formātā, ja nav dataset.yaml |
| `--read-all-sizes` | Saderības opcija. Attēlu galvenes vienmēr tiek nolasītas. |

## Komandu piemēri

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

[cveta2](../../README.lv.md) · [Darbplūsmas](../workflows.lv.md)
