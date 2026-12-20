# cveta2

**English** · [Русский](./README.ru.md) · [Latviešu](./README.lv.md)

Export CVAT annotations to CSV, retrieve images from S3 and prepare YOLO or COCO datasets. Use Python 3.12 or 3.13.

## Installation

```bash
uv add cveta2
```

Or run `pip install cveta2`. Ask the project owner for the shared YAML path and mount the image cache directories.

## First export

**By default, fetch moves completed annotation jobs to acceptance.** Append `--no-skip-validation` to the fetch command to leave CVAT unchanged.

```bash
cveta2 setup
cveta2 fetch -p "Retail shelves" -o output/
```

Open `output/dataset.csv` and assign a split to each image. Check the other three CSVs for older, unfinished and deleted records. Follow the workflow guide to verify and convert the result.

## Guides

- [Configuration](docs/configuration.md)
- [Dataset files](docs/dataset-format.md)
- [Image and annotation caches](docs/images-and-cache.md)
- [Managed dataset lifecycle](docs/managed-workflow.md)
- [Python API](docs/python-api.md)
- [Workflows](docs/workflows.md)
- [Glossary](GLOSSARY.md)

## Commands

- [`cveta2 setup`](docs/commands/setup.md) — Connect your personal configuration to an existing team YAML file.
- [`cveta2 doctor`](docs/commands/doctor.md) — Check configuration, S3 keys, ClearML connectivity and cache permissions after setup.
- [`cveta2 fetch`](docs/commands/fetch.md) — Export a CVAT project and download images from S3.
- [`cveta2 fetch-task`](docs/commands/fetch-task.md) — Export selected tasks to `dataset.csv` and `deleted.csv`.
- [`cveta2 whats-new`](docs/commands/whats-new.md) — Compare completed CVAT tasks with an earlier export without downloading annotations or images.
- [`cveta2 labels`](docs/commands/labels.md) — List project labels before filtering or uploading annotations.
- [`cveta2 ignore`](docs/commands/ignore.md) — Exclude a task from fetches without deleting it from CVAT.
- [`cveta2 s3-sync`](docs/commands/s3-sync.md) — Populate writable shared caches with all files in the project storage, including unannotated images.
- [`cveta2 merge`](docs/commands/merge.md) — Combine two local CSV files while keeping each image’s annotations together.
- [`cveta2 convert`](docs/commands/convert.md) — Convert a split CSV to YOLO or COCO for training, or convert YOLO predictions back to CSV for review.
- [`cveta2 upload`](docs/commands/upload.md) — Create a new CVAT task from a CSV, upload missing images to S3 and transfer boxes and issues.
- [`cveta2 task`](docs/commands/task.md) — Change frames, labels or the status of jobs in one CVAT task.
- [`cveta2 verify`](docs/commands/verify.md) — Pass a CSV file for offline validation or a full export directory to prepare a ClearML bundle.
- [`cveta2 upload-dataset`](docs/commands/upload-dataset.md) — Publish the prepared directory produced by `verify` to ClearML.
- [`cveta2 dataset`](docs/commands/dataset.md) — Combine CVAT projects and S3 CSV sources into a managed dataset.
