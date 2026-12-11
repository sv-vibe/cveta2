# Running the live integration tests

Run `uv run --locked task integration` for a fresh stand. The fixture provisions CVAT, MinIO and ClearML in its own namespace, seeds the project, runs the tests and requests teardown on failure or success. The read-only preflight requires the Docker Desktop Kubernetes context. Exit 0 means capacity is available, 3 means the cluster is temporarily unavailable and 1 means the local configuration needs attention.

To reuse the same stand for several test commands, run the following in a subshell from the checkout. The environment command exports credentials and loopback endpoints to that shell. Keep its output private.

```bash
(
  set -e
  stand=(uv run --locked python -m tests.integration.lifecycle)
  "${stand[@]}" check
  "${stand[@]}" up
  trap '"${stand[@]}" stop' EXIT
  exports=$("${stand[@]}" env)
  eval "$exports"
  uv run --locked pytest tests/integration -n 2 --dist loadgroup
)
```

The exported `CVETA2_TEST_NAMESPACE` tells pytest to connect to the existing stand. An explicit `stop` disposes of a kept stand after a failed test too. To reconnect from a new shell in the same checkout, evaluate the output of `env` again. The local session record holds its name, UID and ports. Credentials stay in Kubernetes Secrets.
