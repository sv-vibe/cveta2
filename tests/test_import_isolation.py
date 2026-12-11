"""Importing the package and its inner modules loads no storage, CVAT or prompt SDK."""

import subprocess
import sys
from pathlib import Path

SOURCE = """
import importlib.abc
import sys
class RejectSDK(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        blocked = {'cvat_sdk', 'boto3', 'botocore', 'clearml', 'questionary'}
        if fullname.split('.')[0] in blocked:
            raise AssertionError('Inner import reached SDK: ' + fullname)
sys.meta_path.insert(0, RejectSDK())
import cveta2
assert set(cveta2.__all__).issubset(dir(cveta2))
from cveta2 import ManagedDataset
import cveta2.domain.models
import cveta2.domain.partition
import cveta2.application.ports.cvat
import cveta2.application.client
import cveta2.application.use_cases.fetch
import cveta2.application.use_cases.upload
import cveta2.application.use_cases.convert
import cveta2.domain.verification.validation
import cveta2.domain.bundle.validation
import cveta2.application.use_cases.dataset_bundle
"""


def test_inner_imports_do_not_load_optional_or_network_sdks() -> None:
    # The isolated interpreter executes only the fixed source above.
    result = subprocess.run(  # noqa: S603
        [sys.executable, "-c", SOURCE],
        cwd=Path(__file__).parents[1],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
