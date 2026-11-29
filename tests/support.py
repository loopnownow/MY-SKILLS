"""Shared fixtures for the contract test suite.

Config
------
ROOT / ONE / GATES : repository root, control-plane folder, gate table
read               : UTF-8-sig tolerant file reader

Run
---
    python -B -m unittest discover -s tests -v
"""
from __future__ import annotations

import os
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
ONE = ROOT / "00_orchestrator"
GATES = ROOT / "00_orchestrator" / "gates.md"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="ignore")


ALLOW_MISSING_SIBLINGS_ENV = "MY_SKILLS_ALLOW_MISSING_SIBLINGS"


def allow_missing_siblings() -> bool:
    """True only when MY_SKILLS_ALLOW_MISSING_SIBLINGS is set (partial checkout)."""
    return os.environ.get(ALLOW_MISSING_SIBLINGS_ENV, "").strip().lower() in (
        "1",
        "true",
        "yes",
    )


def require_resolved(value, what: str, hint: str = ""):
    """Return `value` when resolved; skip only on an explicit partial checkout.

    Default is fail: a missing MY-CODES tool or sibling checkout must redden the
    suite, never go green as a silent skip.
    """
    if value is not None:
        return value
    if allow_missing_siblings():
        raise unittest.SkipTest(f"{what} absent (allowed by {ALLOW_MISSING_SIBLINGS_ENV})")
    raise AssertionError(
        f"{what} not found{hint}; clone the sibling repo or set "
        f"{ALLOW_MISSING_SIBLINGS_ENV}=1 only on a partial checkout"
    )


def codes_root() -> Path | None:
    """MY-CODES root: lab-paths `{code_stats}` if that tree exists, else the sibling clone.

    Live aliases may name `{github_root}` before the disk cutover; sibling lookup
    must still find the current checkout (ROOT.parent / MY-CODES).
    """
    lab = ONE / "references" / "lab-paths.yaml"
    aliases = (yaml.safe_load(lab.read_text(encoding="utf-8")) or {}).get("aliases") or {}
    raw = str(aliases.get("code_stats") or "").strip()
    if raw:
        path = Path(raw)
        if path.is_dir():
            return path
    sibling = ROOT.parent / "MY-CODES"
    if sibling.is_dir():
        return sibling
    return None
