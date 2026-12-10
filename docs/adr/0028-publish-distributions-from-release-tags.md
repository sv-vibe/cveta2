# Publish distributions from validated release tags

A serialized workflow on `main` derives the version from merged commits and pushes a release commit and tag. Build from the tag and give the upload job a separate PyPI publishing identity so it can publish the checked artifacts without running repository code with publishing credentials. [Release workflow](../../.github/workflows/release.yml) · [PyPI build and publish jobs](../../.github/workflows/pypi.yml)

The wheel check validates installation metadata, the tag-linked README and the packaged license. Manual recovery from `main` takes a release tag and verifies it before building. Dependabot proposes grouped updates for uv dependencies and GitHub Actions through the normal PR flow. [Wheel check](../../scripts/check_wheel.sh) · [Package metadata](../../pyproject.toml) · [Update configuration](../../.github/dependabot.yml)
