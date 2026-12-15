"""Live skill prose must not record change history."""
from __future__ import annotations

import re
import unittest
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
T_ID_RE = re.compile(r"(?<![A-Za-z0-9])t\d{3,4}[a-z]?(?![A-Za-z0-9])")
HISTORY_RE = re.compile(
    r"此前|曾用|更名|formerly|原\s*My rule|原\s*§|旧\s*§"
    r"|已瘦身|已退休|已卸|已并入|已拆出",
    re.I,
)
FIXED_MANUALS = {
    "03_research/base/verify-refs/references/pubmed_search.md",
    "03_research/base/verify-refs/references/google_scholar_search.md",
    "03_research/base/verify-refs/references/metadata_extraction.md",
    "03_research/base/verify-refs/references/bibtex_formatting.md",
    "03_research/base/verify-refs/references/citation_validation.md",
    "03_research/base/verify-refs/references/core_workflow.md",
}


def _skip(rel: str) -> bool:
    path = PurePosixPath(rel)
    return (
        rel.startswith("tests/")
        or path.name.startswith(("CHANGELOG", "INTAKE"))
        or path.name == "THIRD_PARTY_NOTICES.md"
        or path.name == "NOTICE"
        or path.name.startswith("LICENSE")
        or rel in FIXED_MANUALS
    )


class LiveHistoryPolicy(unittest.TestCase):
    def test_live_prose_has_no_history_words_or_ticket_ids(self) -> None:
        bad: list[str] = []
        for path in sorted(ROOT.rglob("*")):
            if path.suffix.lower() not in (".md", ".yaml", ".yml") or not path.is_file():
                continue
            rel = path.relative_to(ROOT).as_posix()
            if _skip(rel):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for i, line in enumerate(text.splitlines(), 1):
                for pattern in (T_ID_RE, HISTORY_RE):
                    match = pattern.search(line)
                    if match:
                        bad.append(f"{rel}:{i}: {match.group(0)!r}")
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
