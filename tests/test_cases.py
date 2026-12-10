"""Tests for test case loading and validation rules."""

from pathlib import Path

import pytest

from parakh.lab.cases import load_cases


def test_load_sample_dev_cases():
    cases = load_cases(Path("."), only_set="dev")
    assert len(cases) == 2
    assert {c.id for c in cases} == {"dev-travel-hotel-01", "dev-unknown-01"}
    assert all(c.set == "dev" for c in cases)


def test_heldout_rejects_fake_user(tmp_path: Path):
    heldout_dir = tmp_path / "data" / "cases" / "heldout"
    heldout_dir.mkdir(parents=True)
    (heldout_dir / "bad.yaml").write_text(
        "- id: h-1\n"
        "  category: policy_qa\n"
        "  origin: fake_user\n"
        "  turns:\n"
        "    - 'Hello'\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="fake-user"):
        load_cases(tmp_path)


def test_duplicate_ids_rejected(tmp_path: Path):
    dev_dir = tmp_path / "data" / "cases" / "dev"
    dev_dir.mkdir(parents=True)
    (dev_dir / "dup.yaml").write_text(
        "- id: dup-1\n"
        "  category: general\n"
        "  turns: ['Hi']\n"
        "- id: dup-1\n"
        "  category: general\n"
        "  turns: ['Hello']\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Duplicate"):
        load_cases(tmp_path)
