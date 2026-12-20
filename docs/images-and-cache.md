# Image and annotation caches

**English** · [Русский](./images-and-cache.ru.md) · [Latviešu](./images-and-cache.lv.md)

Mount the shared folders before setup. Check access with `cveta2 doctor`. A cached image does not guarantee current annotations. Use `fetch --no-cache` to bypass annotation caching or `--no-images` to skip image downloads. Keep upload checkpoints until an interrupted task has been reconciled.

```yaml
# общий файл
schema_version: 1
cvat:
  host: https://cvat.example
  organization: example-org
cache_folders:                  # порядок списка — порядок чтения
  - /data/cache-a
  - /data/cache-b
projects:
  retail:
    id: 123
```

[cveta2](../README.md)
