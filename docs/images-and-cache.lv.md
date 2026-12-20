# Attēlu un anotāciju kešatmiņa

[English](./images-and-cache.md) · [Русский](./images-and-cache.ru.md) · **Latviešu**

Pirms iestatīšanas piemontējiet kopīgās mapes. Pārbaudiet piekļuvi ar `cveta2 doctor`. Saglabāts attēls negarantē aktuālas anotācijas. Ar `fetch --no-cache` izlaidiet anotāciju kešatmiņu vai ar `--no-images` izlaidiet attēlu lejupielādi. Saglabājiet augšupielādes kontrolpunktus līdz pārtrauktā uzdevuma pārbaudei.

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

[cveta2](../README.lv.md)
