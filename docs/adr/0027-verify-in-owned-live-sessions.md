# Verify a revision in an owned live session

The integration tests use CVAT, MinIO and ClearML in a fresh Kubernetes namespace. The normal pytest fixture creates and tears down its stand. A developer can keep a stand, connect to it for multiple test invocations and stop it explicitly. A checkout verifies the owner label and recorded namespace UID before acting on a kept stand. Deletion also carries UID and resource version preconditions.

[Stand lifecycle](../../tests/integration/lifecycle.py) · [Running the tests](../agents/kept-session.md)
