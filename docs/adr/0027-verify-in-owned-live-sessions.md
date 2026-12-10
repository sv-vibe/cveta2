# Verify a revision in an owned live session

A simulated CVAT, object store or ClearML service cannot exercise all server interactions. Bind live acceptance to a revision, a run ID and an owned stand so concurrent runs can identify what they verified and reconcile interrupted teardown.

The task runner offers affected and full tests, property and mutation checks, and clean-tip acceptance. Supervised acceptance uses a detached checkout, quota admission, a run ID and durable receipts for test, teardown and cleanup outcomes. A kept session can be inspected or handed off. GitHub Issues now owns intake and dependencies, including imported SIP identifiers. [Task definitions](../../Taskfile.yml) · [Acceptance supervisor](../../scripts/acceptance.py) · [Stand lifecycle](../../tests/integration/lifecycle.py) · [Kept sessions](../agents/kept-session.md) · [Tracker policy](../agents/issue-tracker.md)
