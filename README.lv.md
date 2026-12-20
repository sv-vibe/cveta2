# cveta2

[English](./README.md) · [Русский](./README.ru.md) · **Latviešu**

Eksportējiet CVAT anotācijas CSV formātā, ielādējiet attēlus no S3 un sagatavojiet YOLO vai COCO datu kopas. Izmantojiet Python 3.12 vai 3.13.

## Instalēšana

```bash
uv add cveta2
```

Varat arī izpildīt `pip install cveta2`. Noskaidrojiet kopīgā YAML faila ceļu un piemontējiet attēlu kešatmiņas mapes.

## Pirmais eksports

**Pēc noklusējuma fetch pārceļ pabeigtos anotēšanas darbus uz pieņemšanu.** Lai nemainītu CVAT datus, pievienojiet komandai fetch opciju `--no-skip-validation`.

```bash
cveta2 setup
cveta2 fetch -p "Retail shelves" -o output/
```

Atveriet `output/dataset.csv` un katram attēlam piešķiriet kopas daļu. Pārējos trijos CSV failos pārbaudiet iepriekšējās, nepabeigtās un dzēstās anotācijas. Pārbaudiet un pārveidojiet rezultātu atbilstoši darbplūsmas aprakstam.

## Pamācības

- [Konfigurācija](docs/configuration.lv.md)
- [Datu kopas faili](docs/dataset-format.lv.md)
- [Attēlu un anotāciju kešatmiņa](docs/images-and-cache.lv.md)
- [Pārvaldītas datu kopas versijas](docs/managed-workflow.lv.md)
- [Python API](docs/python-api.lv.md)
- [Darbplūsmas](docs/workflows.lv.md)
- [Termini](GLOSSARY.lv.md)

## Komandas

- [`cveta2 setup`](docs/commands/setup.lv.md) — Pievienojiet personīgo konfigurāciju esošajam komandas YAML failam.
- [`cveta2 doctor`](docs/commands/doctor.lv.md) — Pēc iestatīšanas pārbaudiet konfigurāciju, S3 atslēgas, piekļuvi ClearML un kešatmiņas tiesības.
- [`cveta2 fetch`](docs/commands/fetch.lv.md) — Eksportējiet CVAT projektu un lejupielādējiet attēlus no S3.
- [`cveta2 fetch-task`](docs/commands/fetch-task.lv.md) — Eksportējiet atlasītos uzdevumus failos `dataset.csv` un `deleted.csv`.
- [`cveta2 whats-new`](docs/commands/whats-new.lv.md) — Salīdziniet pabeigtos CVAT uzdevumus ar iepriekšējo eksportu, nelejupielādējot anotācijas un attēlus.
- [`cveta2 labels`](docs/commands/labels.lv.md) — Pirms anotāciju filtrēšanas vai augšupielādes apskatiet projekta marķējumus.
- [`cveta2 ignore`](docs/commands/ignore.lv.md) — Izlaidiet uzdevumu eksportā, saglabājot to CVAT.
- [`cveta2 s3-sync`](docs/commands/s3-sync.lv.md) — Aizpildiet rakstāmās kopīgās kešatmiņas ar projekta krātuves failiem, arī attēliem bez anotācijām.
- [`cveta2 merge`](docs/commands/merge.lv.md) — Apvienojiet divus lokālos CSV failus, saglabājot katra attēla anotācijas kopā.
- [`cveta2 convert`](docs/commands/convert.lv.md) — Pārveidojiet sadalītu CSV datni YOLO vai COCO formātā apmācībai vai pārvērtiet YOLO prognozes atpakaļ CSV formātā pārbaudei.
- [`cveta2 upload`](docs/commands/upload.lv.md) — Izveidojiet jaunu CVAT uzdevumu no CSV, augšupielādējiet trūkstošos attēlus S3 un pārnesiet taisnstūrus un piezīmes.
- [`cveta2 task`](docs/commands/task.lv.md) — Mainiet kadrus, marķējumus vai darbu statusu vienā CVAT uzdevumā.
- [`cveta2 verify`](docs/commands/verify.lv.md) — Norādiet CSV failu bezsaistes pārbaudei vai pilna eksporta mapi ClearML komplekta sagatavošanai.
- [`cveta2 upload-dataset`](docs/commands/upload-dataset.lv.md) — Publicējiet ar `verify` sagatavoto mapi ClearML.
- [`cveta2 dataset`](docs/commands/dataset.lv.md) — Apvienojiet CVAT projektus un S3 CSV avotus pārvaldītā datu kopā.
