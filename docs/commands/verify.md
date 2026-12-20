# cveta2 verify

**English** · [Русский](./verify.ru.md) · [Latviešu](./verify.lv.md)

Pass a CSV file for offline validation or a full export directory to prepare a ClearML bundle. Directory preparation uses external services. Inspect rejected rows, image paths and class IDs. Correct the source and verify again before publishing.

Check the available arguments with `cveta2 verify --help`.

## Options

| Argument | Purpose |
|---|---|
| `--clean` | Allow removal of rejected rows. For a file, specify a new output directory. |
| `--no-clean` | Stop directory preparation if cleaning is required |
| `--output-dir` | Output directory |
| `--profile` | CSV validation profile, cveta2 or clearml-yolo |
| `--check-images` | Decode local images and verify dimensions |
| `--image-root` | Search here if image_path is blank |
| `--iou-threshold` | Overlap threshold for near-duplicates and conflicts (default 0.99) |
| `--clearml-project` | Destination project in ClearML |
| `--dataset-name` | Dataset name without path separators |
| `--output-uri` | ClearML storage destination |
| `--api-url` | Class registry endpoint |
| `--local-root` | Allow an additional local image root |
| `--s3-root` | Allow an additional S3 image prefix |
| `--empty-class` | Exclude this class number from training |
| `--include-class` | Restore an excluded class number |
| `--non-interactive` | Fail if a required decision is missing |

## Command examples

```bash
cveta2 verify output/dataset.csv
```

```bash
cveta2 verify output/train.csv --profile clearml-yolo --check-images --clean --output-dir output/verify-1
```

```bash
cveta2 verify out/fetch
```

```bash
cveta2 verify ~/data/fetch \
  --clearml-project "Quality/Steel" --dataset-name defects \
  --api-url https://registry.example/classes \
  --local-root ~/data/images --s3-root s3://example-bucket/images \
  --empty-class 10 --output-dir output/prepared-1 --non-interactive
```

```bash
cveta2 verify out/fetch --include-class 12 --no-clean
```

```bash
cveta2 fetch -p "Retail shelves" -o out/fetch   # четыре CSV и черновик dataset.yaml
cveta2 verify out/fetch                         # пишет out/fetch-prepared/
# заполните split в out/fetch-prepared/dataset.csv, при необходимости поправьте dataset.yaml
cveta2 upload-dataset out/fetch-prepared
```

## Python API

```python
def verify(
    path: str | Path,
    *,
    profile: Profile = "cveta2",
    options: ValidationOptions | None = None,
    output_dir: str | Path | None = None,
    clean: bool = False,
) -> ValidationResult

def verify_dataframe(
    frame: pd.DataFrame,
    *,
    profile: Profile = "cveta2",
    options: ValidationOptions | None = None,
) -> ValidationResult

def prepare_dataset(
    source: str | Path,
    *,
    output_dir: str | Path | None = None,
    options: PrepareOptions | None = None,
) -> PreparedDataset
```

```python
import cveta2

result = cveta2.verify(
    "output/train.csv",
    profile="clearml-yolo",
    options=cveta2.ValidationOptions(check_images=True, emit_warnings=False),
)
print(result.is_valid, len(result.clean), len(result.broken))
for issue in result.issues:
    print(issue.code, issue.row_position, issue.message)

try:
    # Назначение, API классов и корни берутся из черновика output/fetch/dataset.yaml.
    prepared = cveta2.prepare_dataset(
        "output/fetch",  # ~ в пути не раскрывается
        options=cveta2.PrepareOptions(class_empty={10: True, 12: False}),
    )
    print(prepared.ready, prepared.directory)  # абсолютный путь к output/fetch-prepared
    for item in prepared.pending:
        print("перед публикацией:", item)
except cveta2.MissingDecisions as error:
    for decision in error.decisions:
        print(decision.kind, decision.message)
```

[cveta2](../../README.md) · [Workflows](../workflows.md)
