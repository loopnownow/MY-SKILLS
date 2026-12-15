"""Runnable code belongs in MY-CODES; MY-SKILLS keeps prose and its tests.

Only the test tree may carry code here. A helper dropped into a pack or a
skill-level tools/ directory would become a second source for executable
behaviour, so this gate rejects it. In-pack scripts/ directories are gone too;
their former pointer READMEs only repeated the MY-CODES mapping.
"""
from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODE_SUFFIXES = {
    ".py", ".pyw", ".ipynb",
    ".js", ".mjs", ".cjs", ".ts",
    ".ps1", ".sh", ".bat", ".cmd",
}


def _tracked_files() -> list[str]:
    raw = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "-z"],
        check=True,
        capture_output=True,
    ).stdout
    return [p for p in raw.decode("utf-8", "replace").split("\0") if p]


def _code_files(relpaths: list[str]) -> list[str]:
    bad: list[str] = []
    for rel in relpaths:
        path = Path(rel)
        if path.suffix.lower() not in CODE_SUFFIXES:
            continue
        if path.parts and path.parts[0] == "tests":
            continue
        bad.append(rel)
    return sorted(bad)


class CodeBoundary(unittest.TestCase):
    def test_code_only_under_tests(self) -> None:
        violations = _code_files(_tracked_files())
        self.assertEqual(
            violations,
            [],
            "runnable code must live in MY-CODES (only tests/ may hold code in MY-SKILLS):\n"
            + "\n".join(violations[:40]),
        )

    def test_gate_catches_known_drift(self) -> None:
        self.assertEqual(
            _code_files(["05_manuscript/advanced/lab-ste/tools/build_spec_html.py"]),
            ["05_manuscript/advanced/lab-ste/tools/build_spec_html.py"],
        )
        self.assertEqual(
            _code_files(["02_data-processing/base/clean-data/scripts/helper.py"]),
            ["02_data-processing/base/clean-data/scripts/helper.py"],
        )
        self.assertEqual(_code_files(["tests/test_x.py"]), [])
        self.assertEqual(
            _code_files(["05_manuscript/advanced/lab-ste/README.md"]), []
        )

    def test_no_scripts_directories(self) -> None:
        dirs: list[str] = []
        skip_parts = {".git", "__pycache__", ".pytest_cache", "tests"}
        for path in ROOT.rglob("scripts"):
            if not path.is_dir() or set(path.parts) & skip_parts:
                continue
            dirs.append(path.relative_to(ROOT).as_posix())
        self.assertEqual(
            sorted(dirs),
            [],
            "scripts/ helpers and their pointer shells moved to MY-CODES:\n"
            + "\n".join(sorted(dirs)),
        )


if __name__ == "__main__":
    unittest.main()
