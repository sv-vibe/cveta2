# cveta2 decisions

These decisions describe `main` at `62da5461ffe4e57d390cb7c56cf38ae8dcf6f713`. Use the [product glossary](../../GLOSSARY.md) for the distinction between a fetch partition, a prepared bundle and a managed dataset. Each record links to the implementing operation and its regression cases.

- [0018 · Attach personal credentials to one verified team configuration](0018-attach-a-team-workspace.md)
- [0019 · Partition full fetch by the latest completed result per image](0019-partition-completed-results.md)
- [0020 · Reuse image files and annotation entries under different validity rules](0020-share-images-and-validate-annotations.md)
- [0021 · Checkpoint CVAT uploads and scope later edits to their target](0021-resume-cvat-writes.md)
- [0022 · Resolve whole images before translating detection coordinates](0022-merge-images-convert-at-boundaries.md)
- [0023 · Verify the current editable bundle against its parent](0023-publish-current-bundle.md)
- [0024 · Keep managed source precedence and review history with each generation](0024-retain-source-history.md)
- [0025 · Freeze managed class expectations and reconcile unfinished publications](0025-freeze-class-expectations-and-reconcile-publication.md)
- [0026 · Share application operations behind separate CLI and Python interfaces](0026-keep-cli-and-api-at-edges.md)
- [0027 · Verify a revision in an owned live session](0027-verify-in-owned-live-sessions.md)
- [0028 · Publish distributions from validated release tags](0028-publish-distributions-from-release-tags.md)

[Current verification plan](../current-plan.md)

## Superseded records

| Earlier record | Current decisions |
| --- | --- |
| [0001 · Validate the current files at publication](0001-validate-current-files-no-hash-lock.md) | [0023](0023-publish-current-bundle.md), [0025](0025-freeze-class-expectations-and-reconcile-publication.md) |
| [0002 · Preserve the user’s published split for each image](0002-the-split-belongs-to-the-user.md) | [0023](0023-publish-current-bundle.md), [0025](0025-freeze-class-expectations-and-reconcile-publication.md) |
| [0003 · The team owns project publication settings](0003-local-overrides-are-opt-in-and-publication-only.md) | [0018](0018-attach-a-team-workspace.md) |
| [0004 · Name the location of a value that can hold a secret](0004-error-texts-never-echo-input-values.md) | [0018](0018-attach-a-team-workspace.md), [0026](0026-keep-cli-and-api-at-edges.md) |
| [0005 · Attach one team configuration through verified setup](0005-configuration-and-project-selection.md) | [0018](0018-attach-a-team-workspace.md) |
| [0006 · Use completed CVAT results to decide which image annotations are current](0006-fetch-and-partition.md) | [0019](0019-partition-completed-results.md) |
| [0007 · Use separate identities for annotation reuse and image transfers](0007-image-and-annotation-caches.md) | [0020](0020-share-images-and-validate-annotations.md) |
| [0008 · Make CVAT task creation resumable and scope edits to the selected CVAT entity](0008-cvat-task-creation-and-edits.md) | [0021](0021-resume-cvat-writes.md) |
| [0009 · Merge whole images and convert detection coordinates at format boundaries](0009-csv-merge-and-detection-formats.md) | [0022](0022-merge-images-convert-at-boundaries.md) |
| [0010 · Keep verification evidence alongside an editable publication payload](0010-verification-and-bundle-publication.md) | [0023](0023-publish-current-bundle.md) |
| [0012 · Keep a noninteractive Python API behind stable public names](0012-public-python-and-cli-boundaries.md) | [0026](0026-keep-cli-and-api-at-edges.md) |
| [0013 · Enforce inward dependencies and isolate external effects](engineering/0013-dependency-and-side-effect-boundaries.md) | [0026](0026-keep-cli-and-api-at-edges.md) |
| [0014 · Give fast local checks and clean-tip acceptance distinct entry points](engineering/0014-verification-workflows.md) | [0027](0027-verify-in-owned-live-sessions.md) |
| [0015 · Upload each release to PyPI from its tag and derive releases from merged changes](engineering/0015-packaging-release-and-github-automation.md) | [0028](0028-publish-distributions-from-release-tags.md) |
| [0016 · Track work in Linear and make concurrent sessions visible](engineering/0016-repository-coordination.md) | [0027](0027-verify-in-owned-live-sessions.md) |
| [0017 · Keep a managed dataset’s update sources and class snapshot with each version](0017-managed-dataset-sources-and-publication.md) | [0024](0024-retain-source-history.md), [0025](0025-freeze-class-expectations-and-reconcile-publication.md) |
