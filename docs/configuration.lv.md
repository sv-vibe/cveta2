# Konfigurācija

[English](./configuration.md) · [Русский](./configuration.ru.md) · **Latviešu**

CVAT piekļuves datus glabājiet personīgajā YAML failā. Kopīgais fails nosaka serveri, organizāciju, kešatmiņas mapes un projektu iestatījumus. Citu personīgo failu norādiet ar `CVETA2_CONFIG`, bet kopīgo iestatīšanas laikā ar `CVETA2_GLOBAL_CONFIG`. Pārbaudiet ar `cveta2 doctor`.

## Personīgais fails

```yaml
schema_version: 2
global_config: /data/global.yaml
cvat:
  username: user
  password: "<пароль CVAT>"
```

## Kopīgā konfigurācija

```yaml
cvat:
  host: https://cvat.example
cache_folders:
  - /data/cache-a
```

```yaml
schema_version: 1

cvat:
  host: https://cvat.example            # только http(s), без логина и пароля в адресе
  organization: example-org             # пусто или null — личное пространство

cache_folders:                          # порядок списка — порядок чтения
  - /data/cache-a
  - /data/cache-b

projects:
  shelves:                              # ключ: латиница, цифры, _ и -
    id: 123                             # ID проекта в CVAT
    sync_root: s3://example-bucket/images        # sync root
    ignored_prefix: images/                      # префикс ключей S3, который отбрасывается
    task_cache_s3: s3://example-bucket/task-cache  # кэш аннотаций в S3
    ignore:                             # список игнорируемых задач
      - id: 15
        name: "batch 7"
        description: "повторная разметка"
        silent: false
    publication:                        # необязательный блок: настройки публикации
      clearml:
        project: Quality/Steel          # обязателен в блоке
        dataset: defects                # обязателен в блоке
        output_uri: s3://example-bucket/clearml  # необязателен
      api_url: https://registry.example/classes  # обязателен в блоке
      empty_classes: [12]               # необязателен, по умолчанию []
      s3_roots: [s3://example-bucket/images]     # необязателен
```

[cveta2](../README.lv.md)
