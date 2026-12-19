# Reuse image files and annotation entries under different validity rules

Image transfers are expensive and tasks can change while their images stay in place. Resolve images by project and source key in ordered shared cache folders, and validate annotation entries against live task and job state before reuse.

Fetch can target selected images or an explicit directory. `s3-sync` enumerates a whole project sync root, strips the configured prefix and rejects ambiguous destinations. A readable local copy can populate other writable folders. Otherwise one download can supply several. Current project name and CVAT ID scope the image directory. A renamed project can require downloading its images again. [Image transfers](../../cveta2/adapters/s3/images.py) · [Sync command](../../cveta2/interfaces/commands/s3_sync.py) · [Transfer outcomes](../../tests/test_image_downloader.py) · [Collision and failure cases](../../tests/test_review_storage.py)

Annotation reads try matching entries in folder order and can fall back to S3. Cache mode controls reuse, refresh or bypass. Shared folders can be unavailable or read-only, so callers distinguish a usable read from a successful write and report stale-entry risk after mutation. Team provisioning supplies roots and group access. Filesystem helpers protect shared writes and cache traversal beneath a configured root. [Folder-backed annotation cache](../../cveta2/adapters/s3/folder_task_cache.py) · [Shared filesystem operations](../../cveta2/adapters/files/cache_folders.py) · [Invalidation cases](../../tests/test_folder_task_cache.py) · [Cache folder cases](../../tests/test_cache_folders.py)

CVAT can advance every task timestamp after a project label edit. Shape entries record label fingerprints so a changed project label set can explain that timestamp change when all covered jobs still match and every referenced label retains its definition. This avoids rereading unrelated shapes. Refresh the entry against the new revision so a later task change without a label edit still causes a miss. Metadata and legacy entries without fingerprints keep the strict timestamp check. CVAT 2.82.0 can stamp every job with the project label edit time, masking earlier shape edits. Such job changes still require a live read.

Private fetch setup removes validated old per-task JSON files after backend construction.
Shared folders never used that representation. Invalidation and managed cache creation
must avoid this project-wide migration. The application cache port exposes only ongoing
operations, leaving setup to the [factory](../../cveta2/adapters/s3/folder_task_cache.py).
