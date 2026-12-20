# cveta2 s3-sync

**English** · [Русский](./s3-sync.ru.md) · [Latviešu](./s3-sync.lv.md)

Populate writable shared caches with all files in the project storage, including unannotated images. Check available disk space. Use `--root` to restrict the source prefix. Verify the number of downloaded and reused files in the summary.

Check the available arguments with `cveta2 s3-sync --help`.

## Options

| Argument | Purpose |
|---|---|
| `--project` | CVAT project name or ID |
| `--root` | Limit synchronization to this storage prefix |

## Command examples

```bash
cveta2 s3-sync -p "Retail shelves"
```

```bash
cveta2 s3-sync -p "Retail shelves" --root s3://example-bucket/images/2026
```

```bash
LOGURU_LEVEL=TRACE cveta2 s3-sync -p 'Retail shelves' 2> s3-sync.log
```

## Python API

```python
cveta2.s3_sync(
    project: int | str,
    target_dir: str | Path | None = None,
    *,
    root: str | None = None,
    connection: Connection | None = None,
) -> DownloadStats
```

```python
import cveta2

stats = cveta2.s3_sync("Retail shelves", "output/images")
print(stats.downloaded, stats.cached, stats.failed, stats.total)
```

[cveta2](../../README.md) · [Workflows](../workflows.md)
