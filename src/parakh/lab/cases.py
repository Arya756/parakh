"""Test case format, YAML loader, and dataset validation."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any

import yaml

VALID_SETS = {"dev", "regression", "heldout"}
VALID_ORIGINS = {"hand", "friend", "fake_user"}


@dataclass
class Case:
    """A single multi-turn test case."""

    id: str
    set: str
    category: str
    turns: list[str]
    origin: str = "hand"
    persona: str = "standard"
    as_of: str | None = None
    depends_on: list[str] = field(default_factory=list)
    expected: dict[str, Any] = field(default_factory=dict)


def _normalize_as_of(value: Any) -> str | None:
    if value is None:
        return None
    if isinstance(value, date):
        return value.isoformat()
    return str(value)


def _resolve_cases_dir(root: str | Path) -> Path:
    root_path = Path(root)
    nested = root_path / "data" / "cases"
    if nested.is_dir():
        return nested
    return root_path


def load_cases(root: str | Path, only_set: str | None = None) -> list[Case]:
    """Load and validate test cases from data/cases/<set>/*.yaml.

    The set name comes from the folder name.
    """
    if only_set is not None and only_set not in VALID_SETS:
        raise ValueError(f"Unknown set: {only_set!r}")

    cases_dir = _resolve_cases_dir(root)
    if not cases_dir.is_dir():
        return []

    if only_set is not None:
        set_dirs = [cases_dir / only_set] if (cases_dir / only_set).is_dir() else []
    else:
        set_dirs = sorted(p for p in cases_dir.iterdir() if p.is_dir())

    loaded: list[Case] = []
    seen_ids: set[str] = set()

    for set_dir in set_dirs:
        set_name = set_dir.name
        if set_name not in VALID_SETS:
            raise ValueError(f"Unknown set: {set_name!r}")

        for yaml_path in sorted(set_dir.glob("*.yaml")):
            raw = yaml.safe_load(yaml_path.read_text(encoding="utf-8"))
            if raw is None:
                continue

            if isinstance(raw, dict) and "cases" in raw:
                items = raw["cases"]
            elif isinstance(raw, list):
                items = raw
            elif isinstance(raw, dict):
                items = [raw]
            else:
                raise ValueError(f"Unexpected YAML structure in {yaml_path}")

            for item in items:
                case_id = str(item["id"])
                if case_id in seen_ids:
                    raise ValueError(f"Duplicate case id: {case_id!r}")
                seen_ids.add(case_id)

                origin = str(item.get("origin", "hand"))
                if origin not in VALID_ORIGINS:
                    raise ValueError(f"Unknown origin {origin!r} in case {case_id!r}")

                if set_name == "heldout" and origin == "fake_user":
                    raise ValueError(
                        f"Case {case_id!r}: fake-user failures must never go into heldout"
                    )

                turns = [str(t) for t in (item.get("turns") or [])]
                if not turns:
                    raise ValueError(f"Case {case_id!r} has empty turns")

                loaded.append(
                    Case(
                        id=case_id,
                        set=set_name,
                        category=str(item.get("category", "general")),
                        turns=turns,
                        origin=origin,
                        persona=str(item.get("persona", "standard")),
                        as_of=_normalize_as_of(item.get("as_of")),
                        depends_on=[str(c) for c in (item.get("depends_on") or [])],
                        expected=dict(item.get("expected") or {}),
                    )
                )

    return loaded
