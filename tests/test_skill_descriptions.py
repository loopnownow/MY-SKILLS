"""Live skill descriptions state current capabilities, not history."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
HISTORY = re.compile(
    r"(?i)\b(former|formerly|absorbed|retired|promoted|previously|folded|moved|no longer)\b"
    r"|20\d{2}-\d{2}-\d{2}|\bt\d{3,}[a-z]?u?\b"
)


class SkillDescriptionHistory(unittest.TestCase):
    def test_live_descriptions_have_no_history_provenance(self) -> None:
        bad: list[str] = []
        for path in sorted(ROOT.rglob("*.md")):
            rel = path.relative_to(ROOT).as_posix()
            if rel.startswith("tests/") or path.name == "CHANGELOG.md":
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            if not text.startswith("---"):
                continue
            parts = text.split("---", 2)
            if len(parts) < 3:
                continue
            try:
                data = yaml.safe_load(parts[1])
            except yaml.YAMLError:
                continue
            if not isinstance(data, dict):
                continue
            desc = str(data.get("description", "") or "")
            if HISTORY.search(desc):
                bad.append(f"{rel}: {desc.strip()[:160]}")
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
