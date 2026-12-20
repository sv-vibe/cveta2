# cveta2 setup

[English](./setup.md) · [Русский](./setup.ru.md) · **Latviešu**

Pievienojiet personīgo konfigurāciju esošajam komandas YAML failam. Vispirms piemontējiet kešatmiņas mapes. Vednis pārbauda CVAT piekļuves datus. Vismaz vienā mapē jāvar izveidot, nolasīt un dzēst testa failu. Atkārtojiet iestatīšanu, lai atjauninātu vecu failu vai mainītu kontu.

Pieejamos argumentus skatiet ar `cveta2 setup --help`.

## Komandu piemēri

```bash
cveta2 setup
```

```bash
CVETA2_GLOBAL_CONFIG=/data/global.yaml cveta2 setup
```

```bash
CVETA2_CONFIG=/home/user/second.yaml cveta2 setup
```

## YAML

```yaml
schema_version: 2
global_config: /data/global.yaml
cvat:
  username: user
  password: <пароль CVAT>
```

## Iepriekšējās konfigurācijas atjaunošana

**Izmantojiet tikai migrācijas atsaukšanai. Aktīvā konfigurācija tiks aizstāta.**

```bash
cd ~/.config/cveta2
cp -p config.yaml config.yaml.before-restore
install -m 600 config.yaml.pre-migration.bak config.yaml
```

[cveta2](../../README.lv.md) · [Darbplūsmas](../workflows.lv.md)
