"""Namespace ownership and teardown behavior without a Kubernetes cluster."""

import json
from pathlib import Path
from subprocess import CompletedProcess
from unittest.mock import Mock

import pytest

from tests.integration import lifecycle


def test_teardown_only_requests_the_owned_namespace_generation(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    namespace = "cveta2-it-20261211-abcd"
    labels = dict([lifecycle.PART_OF])
    labels.update({lifecycle.OWNER_LABEL: lifecycle._owner(tmp_path), lifecycle.SESSION_TOKEN_LABEL: "test-token"})
    meta = {"name": namespace, "uid": "uid-1", "resourceVersion": "23", "labels": labels}
    read = CompletedProcess([], 0, json.dumps({"metadata": meta}), "")
    deleted = CompletedProcess([], 0, "", "")
    kubectl = Mock(side_effect=[read, read, deleted])
    monkeypatch.setattr(lifecycle, "kubectl", kubectl)
    with pytest.raises(lifecycle.LifecycleError, match="does not belong"):
        lifecycle.request_deletion(namespace, tmp_path / "other", "test-token")
    kubectl.assert_called_once()
    assert lifecycle.request_deletion(namespace, tmp_path, "test-token")
    call = kubectl.call_args
    assert "/api/v1/namespaces/" + namespace in call.args
    assert json.loads(call.kwargs["stdin"])["preconditions"] == {"uid": "uid-1", "resourceVersion": "23"}
