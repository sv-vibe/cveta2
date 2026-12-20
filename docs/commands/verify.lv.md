# cveta2 verify

[English](./verify.md) · [Русский](./verify.ru.md) · **Latviešu**

Norādiet CSV failu bezsaistes pārbaudei vai pilna eksporta mapi ClearML komplekta sagatavošanai. Mapes sagatavošana izmanto ārējus pakalpojumus. Pārbaudiet noraidītās rindas, attēlu ceļus un klašu ID. Izlabojiet avotu un atkārtojiet pārbaudi pirms publicēšanas.

Pieejamos argumentus skatiet ar `cveta2 verify --help`.

## Opcijas

| Arguments | Nozīme |
|---|---|
| `--clean` | Atļaut noraidīto rindu noņemšanu. Failam norādiet jaunu izvades mapi. |
| `--no-clean` | Apturēt mapes sagatavošanu, ja vajadzīga tīrīšana |
| `--output-dir` | Izvades mape |
| `--profile` | CSV pārbaudes profils — cveta2 vai clearml-yolo |
| `--check-images` | Dekodēt vietējos attēlus un pārbaudīt izmērus |
| `--image-root` | Meklēt šeit, ja image_path ir tukšs |
| `--iou-threshold` | Pārklājuma slieksnis līdzīgiem objektiem un konfliktiem (noklusējums 0,99) |
| `--clearml-project` | Mērķa projekts ClearML |
| `--dataset-name` | Datu kopas nosaukums bez ceļa atdalītājiem |
| `--output-uri` | ClearML krātuves adrese |
| `--api-url` | Klašu reģistra adrese |
| `--local-root` | Atļaut papildu vietējo attēlu saknes mapi |
| `--s3-root` | Atļaut papildu S3 attēlu prefiksu |
| `--empty-class` | Izslēgt šo klases numuru no apmācības |
| `--include-class` | Atjaunot iepriekš izslēgtu klasi |
| `--non-interactive` | Apturēt izpildi, ja trūkst vajadzīgās izvēles |

## Komandu piemēri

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

[cveta2](../../README.lv.md) · [Darbplūsmas](../workflows.lv.md)
