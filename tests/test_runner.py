"""End-to-end test for running the stub bot through the lab runner."""

import json
from pathlib import Path

import pytest

from parakh.lab.runner import run_suite


def test_runner_stub_on_dev_end_to_end(tmp_path: Path):
    report, out_path = run_suite(
        "stub",
        "dev",
        root=Path("."),
        results_dir=tmp_path,
    )

    assert out_path.exists()
    saved = json.loads(out_path.read_text(encoding="utf-8"))
    assert saved["bot"] == "stub"
    assert saved["set"] == "dev"
    assert saved["summary"]["total"] == 2
    assert saved["summary"]["passed"] == 1  # dev-unknown-01 passes, dev-travel-hotel-01 fails

    by_id = {c["id"]: c for c in saved["cases"]}
    assert by_id["dev-unknown-01"]["passed"] is True
    assert by_id["dev-travel-hotel-01"]["passed"] is False


def test_runner_refuses_heldout_without_final(tmp_path: Path):
    with pytest.raises(PermissionError, match="--final"):
        run_suite("stub", "heldout", root=Path("."), results_dir=tmp_path)
