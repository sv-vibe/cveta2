# cveta2 doctor

[English](./doctor.md) · [Русский](./doctor.ru.md) · **Latviešu**

Pēc iestatīšanas pārbaudiet konfigurāciju, S3 atslēgas, piekļuvi ClearML un kešatmiņas tiesības. Sāciet bez parametriem. **Opcija `--cache` maina piekļuves tiesības**, piešķirot grupai jūsu failu lasīšanas un rakstīšanas tiesības un piekļuvi mapēm. Par citiem ceļiem sazinieties ar norādītajiem īpašniekiem.

Pieejamos argumentus skatiet ar `cveta2 doctor --help`.

## Opcijas

| Arguments | Nozīme |
|---|---|
| `--cache` | Labot grupas atļaujas saviem kešatmiņas ierakstiem |

## Komandu piemēri

```bash
cveta2 doctor
```

```bash
cveta2 doctor --cache
```

```bash
CVETA2_CONFIG=~/alt/config.yaml cveta2 doctor
```

## Python API

```python
import cveta2

try:
    cveta2.CvatConfig.load().require_credentials()
except cveta2.MissingCredentialsError as error:
    print(error)
```

[cveta2](../../README.lv.md) · [Darbplūsmas](../workflows.lv.md)
