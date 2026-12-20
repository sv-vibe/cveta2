# cveta2 setup

**English** · [Русский](./setup.ru.md) · [Latviešu](./setup.lv.md)

Connect your personal configuration to an existing team YAML file. Mount the cache folders first. The wizard checks your CVAT credentials and needs at least one folder where it can create, read and remove a test file. Run it again to upgrade an old personal file or change accounts.

Check the available arguments with `cveta2 setup --help`.

## Command examples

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

## Restore a pre-migration backup

**Only run this to roll back a migration. It replaces the active configuration.**

```bash
cd ~/.config/cveta2
cp -p config.yaml config.yaml.before-restore
install -m 600 config.yaml.pre-migration.bak config.yaml
```

[cveta2](../../README.md) · [Workflows](../workflows.md)
