# cveta2 workflow verification plan

This replaces the live-stack recovery and managed dataset implementation, flow and status-update plans. Use an owned project, cache and ClearML destination for scenarios that write remote state. The [decision index](adr/README.md) records the source baseline `62da5461ffe4e57d390cb7c56cf38ae8dcf6f713`.

1. For configuration and standalone fetch, exercise personal attachment, migration backup, team project lookup, cache folder failures, full and task fetch, ignore and baseline comparisons. Include a mixed-stage task and a completed task that can be promoted. Compare CVAT jobs before and after the default and opt-out calls. Check all four CSV partitions and the draft. [Fetch promotion](../tests/test_fetch_skip_validation.py) · [Verified setup](../tests/test_setup_attachment.py)
2. For data exchange, round-trip a mixed-size image set with negative examples through CSV/YOLO, export COCO and merge two versions with deletion and split conflicts. Then interrupt an upload, resume from its manifest and check labels, shape counts, frame deletions, issue positions and job status through the public API. [Conversion cases](../tests/test_convert_yolo.py) · [Live upload](../tests/integration/test_upload.py)
3. Check standalone verification and bundle preparation separately from managed publication. Inspect reports and source archives, edit a prepared split, try a stale parent and check which rows or missing decisions block publication. [Bundle cases](../tests/bundle)
4. For the managed dataset cycle, initialize ordered CVAT and CSV sources, edit a winning image and class expectation, then update into a new directory. Check preserved reviewed rows, changed job statuses, source ties, registry rename/retirement and atomic output. Preview the publication, stage a review task using `errors.csv`, publish, simulate a lost response and check out the finalized version. Verify it without network or cached images. [Managed cases](../tests/managed) · [Live review cases](../tests/integration/test_managed_review.py) · [Update cycles](../tests/integration/test_managed_cycles.py)
5. Run `prek run --stage pre-push --all-files` for the CPU checks. Exercise live behavior using the [stand guide](agents/kept-session.md). Check a changed release payload with `bash scripts/check_wheel.sh`. [Dated evidence reports](evidence) record earlier exercises.

## Testing a contract change before publication

With the sibling checkouts synced, run `../detection-dataset-contract/scripts/paired python -m pytest --ignore=tests/integration` from cveta2. Use the same launcher before `cveta2` to exercise a command. The launcher selects the unpublished contract for that invocation.

Run `uv run --locked python scripts/check_workflow.py` from detection-dataset-contract for the cross-project handoff. This exercises the managed preview, CY inventory selection, conversion, cache reuse and fixed scoring with local images and simulated services. The [four-file upload case](../tests/bundle/test_upload.py) separately checks the older publication layout. Once the contract release is available, raise the minimum dependency, refresh the lock and repeat from the installed wheels before publishing cveta2.

## Earlier plans

- [Restore live-stack testing](superpowers/plans/2026-11-30-live-stack-recovery.md) → [ADR 0027](adr/0027-verify-in-owned-live-sessions.md).
- [Managed dataset lifecycle](superpowers/plans/2026-12-01-managed-dataset-flow.md) → [ADR 0024](adr/0024-retain-source-history.md), [ADR 0025](adr/0025-freeze-class-expectations-and-reconcile-publication.md).
- [Managed dataset implementation plan](superpowers/plans/2026-12-01-managed-dataset.md) → [ADR 0024](adr/0024-retain-source-history.md), [ADR 0025](adr/0025-freeze-class-expectations-and-reconcile-publication.md).
- [Status-based CVAT updates for managed datasets](superpowers/plans/2026-12-02-cvat-status-updates.md) → [ADR 0019](adr/0019-partition-completed-results.md), [ADR 0024](adr/0024-retain-source-history.md).

The [historical ticket diagram](superpowers/plans/2026-12-01-managed-dataset-tickets.svg) accompanied the superseded managed dataset implementation plan.
