"""Namespace ownership and teardown behavior without a Kubernetes cluster."""

import json
import os
from pathlib import Path
from subprocess import CompletedProcess
from unittest.mock import Mock

import pytest

from tests.integration import conftest as live_fixtures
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


@pytest.mark.parametrize("kept", [False, True])
def test_failed_live_test_releases_its_own_stand_or_forwards(monkeypatch: pytest.MonkeyPatch, *, kept: bool) -> None:
    namespace = "cveta2-it-20261211-abcd"
    if kept:
        monkeypatch.setenv("CVETA2_TEST_NAMESPACE", namespace)
    else:
        monkeypatch.delenv("CVETA2_TEST_NAMESPACE", raising=False)
    monkeypatch.delenv("INTEGRATION_KEEP_DATA", raising=False)
    run = Mock(spec=lifecycle.Session, namespace=namespace, exported={})
    run.stop.return_value = 0
    prepare = Mock(return_value=run)
    connect = Mock(return_value=run)
    monkeypatch.setattr(lifecycle, "prepare", prepare)
    monkeypatch.setattr(lifecycle, "connect_kept_session", connect)
    monkeypatch.setattr(live_fixtures, "_notify", Mock())
    fixture = live_fixtures._live_session(Mock(), dict(os.environ))
    assert next(fixture) is run
    with pytest.raises(RuntimeError, match="test failure"):
        fixture.throw(RuntimeError("test failure"))
    if kept:
        prepare.assert_not_called()
        connect.assert_called_once_with(live_fixtures.REPO_ROOT, namespace)
        run.stop_forwards.assert_called_once_with()
        run.stop.assert_not_called()
    else:
        prepare.assert_called_once()
        connect.assert_not_called()
        run.stop.assert_called_once_with()
