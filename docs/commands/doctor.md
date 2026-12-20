# cveta2 doctor

**English** · [Русский](./doctor.ru.md) · [Latviešu](./doctor.lv.md)

Check configuration, S3 keys, ClearML connectivity and cache permissions after setup. Run without options first. **The `--cache` option changes permissions** on files you own, granting group read and write access and directory traversal. Ask the listed owners to repair other paths.

Check the available arguments with `cveta2 doctor --help`.

## Options

| Argument | Purpose |
|---|---|
| `--cache` | Repair group permissions on owned cache entries |

## Command examples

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

[cveta2](../../README.md) · [Workflows](../workflows.md)
