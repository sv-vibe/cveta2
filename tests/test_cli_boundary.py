"""The CLI boundary turns failures of any command into a clean exit message."""

import os
import subprocess
import sys
from pathlib import Path

from tests.helpers import csv_row, write_dataset_csv


def test_a_filesystem_error_exits_with_a_message_instead_of_a_traceback(tmp_path: Path) -> None:
    old = write_dataset_csv(tmp_path / "a.csv", [csv_row("a.jpg")])
    new = write_dataset_csv(tmp_path / "b.csv", [csv_row("b.jpg")])
    output = tmp_path / "merged"
    output.mkdir()
    env = {**os.environ, "CVETA2_CONFIG": str(tmp_path / "config.yaml")}

    result = subprocess.run(  # noqa: S603 - exercise the local module with test-owned files.
        [sys.executable, "-m", "cveta2", "merge", "--old", str(old), "--new", str(new), "-o", str(output)],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
        env=env,
    )

    assert result.returncode == 1
    assert "Traceback" not in result.stderr
    assert "Ошибка ввода-вывода: IsADirectoryError: " in result.stderr
    assert str(output) in result.stderr
    assert "Укажите путь к файлу" in result.stderr
    assert list(output.iterdir()) == []


def test_long_error_keeps_cause_and_recovery() -> None:
    from cveta2.domain.errors import Cveta2Error
    from cveta2.interfaces.diagnostics import command_diagnostic

    error = Cveta2Error("Причина: " + "x" * 5000 + " file.csv\n" + "detail\n" * 1000 + "Исправьте CSV.")
    lines = command_diagnostic(error).splitlines()
    assert len(lines) == 7
    assert lines[0].startswith("Причина: ")
    assert lines[0].endswith("file.csv")
    assert len(lines[0]) <= 400
    assert "пропущено строк: 996" in lines[4]
    assert lines[-1] == "Исправьте CSV."


def test_config_preview_counts_omitted_fields_without_losing_log_details() -> None:
    import pytest
    from pydantic import TypeAdapter, ValidationError

    from cveta2.interfaces.diagnostics import command_diagnostic, validation_diagnostic

    with pytest.raises(ValidationError) as caught:
        TypeAdapter(list[int]).validate_python(["SECRET"] * 50)
    message = command_diagnostic(caught.value)
    full = validation_diagnostic(caught.value)
    assert "ещё ошибок: 45" in message
    assert "49:" in full
    assert "49:" not in message
    assert "SECRET" not in message + full
