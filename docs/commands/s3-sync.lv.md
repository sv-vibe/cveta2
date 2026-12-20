# cveta2 s3-sync

[English](./s3-sync.md) · [Русский](./s3-sync.ru.md) · **Latviešu**

Aizpildiet rakstāmās kopīgās kešatmiņas ar projekta krātuves failiem, arī attēliem bez anotācijām. Pārbaudiet brīvo vietu diskā. Ar `--root` ierobežojiet avota prefiksu. Kopsavilkumā pārbaudiet lejupielādēto un atkārtoti izmantoto failu skaitu.

Pieejamos argumentus skatiet ar `cveta2 s3-sync --help`.

## Opcijas

| Arguments | Nozīme |
|---|---|
| `--project` | CVAT projekta nosaukums vai ID |
| `--root` | Ierobežot sinhronizāciju ar šo krātuves prefiksu |

## Komandu piemēri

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

[cveta2](../../README.lv.md) · [Darbplūsmas](../workflows.lv.md)
