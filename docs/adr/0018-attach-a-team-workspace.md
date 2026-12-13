# Attach personal credentials to one verified team configuration

Project identity, publication settings and ordered shared cache folders belong to the team. A personal file attaches an operator to that configuration and CVAT server, so the same project produces the same publication draft from Python and the CLI.

`setup` verifies a workspace read and probes each configured cache folder before saving the private attachment. One usable folder suffices. Migration preserves the original personal file in a backup and checks for concurrent edits. Runtime credential overrides stay transient. Reusing an attached login with a different global file requires the same server. [Verified attachment](../../cveta2/interfaces/commands/setup_attachment.py) · [Upgrade transaction](../../cveta2/interfaces/commands/setup_upgrade.py) · [Server binding](../../tests/test_config_personal_address.py) · [Setup scenarios](../../tests/test_setup_attachment.py)

Select projects by ID, name or supported definition key, with organization scoping. Team configuration writers preserve unrelated entries. `doctor` checks required configuration and reports optional S3, ClearML and cache diagnostics independently. `doctor --cache` can repair group access on owned paths. Diagnostics identify invalid credential-bearing input by its location. [Project selection](../../cveta2/application/use_cases/resolve.py) · [Diagnosis](../../cveta2/interfaces/commands/doctor.py) · [Global changes](../../tests/test_config_global_writers.py) · [Redacted diagnostics](../../tests/test_doctor_clearml.py) · [Ownership](../../tests/test_config_ownership.py)

The team file rejects the retired project-level `name` key. Remove it before upgrading
and retain the CVAT ID. Per-task names in the ignore list still identify ignored tasks.
