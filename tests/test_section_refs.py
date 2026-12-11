"""Section-reference integrity: an in-repo section citation must resolve.

A citation is a backticked `.md` path plus `§ <name>` later on the same line,
for example `` `05_manuscript/advanced/Aitor-format.md` § Tables ``. When that
path resolves inside this repo, the named section has to exist as a heading in
that file; otherwise the reader is sent to a section that is not there.

Deliberately out of scope:
- anchors that point into the read-only MY-RULES / `{doc_root}` / `{CODES}`
  trees, whose headings live outside this repo and stay Chinese;
- numbered sections (`§0`, `§1c`, `§3`) and section ranges (`§2-§5`);
- a reference to a *named rule* that does not use the section sign.

The gate is a floor, not a proof: a prefix match on a heading counts as
resolved, so a citation is never flagged for an abbreviation that is a true
prefix of a real heading.
"""
from __future__ import annotations

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", "fixtures"}
# History entries name sections of the past on purpose.
SKIP_FILES = {"CHANGELOG.md"}
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*$")
PATH = re.compile(r"`([^`\n]*?\.md)`")
SECTION = re.compile(r"§\s*([^,;.()|§\u2014`]{1,60})")
NUMBERED = re.compile(r"^\d")
# "## 2. Validation (`VAL_MODE`)" is cited as "§ Validation".
ORDINAL = re.compile(r"^\s*\d+(?:\.\d+)*[.)]?\s*")
EXTERNAL_PREFIXES = (
    "{RULES}", "{doc_root}", "{lib_root}", "{CODES}", "{DEL}", "{RAW}",
    "{mem_root}", "{github_root}", "{doc_glossary}", "{doc_grants}",
)
# Lines that use `§` as the *subject* rather than as a citation, or that quote
# a section of a document this repo does not own. Each entry is (rel, snippet).
EXEMPT_LINES = (
    ("05_manuscript/advanced/references/ai_patterns.md", "section sign"),
    ("05_manuscript/advanced/references/ai_patterns.md", "Do not use `§`"),
    ("05_manuscript/advanced/references/ai_patterns.md", "§`"),
    ("05_manuscript/advanced/process/polisher-sections.md", "§` symbol"),
)


def _norm(text: str) -> str:
    return re.sub(r"[\s`*_]", "", text).lower()


def _variants(text: str) -> set[str]:
    """Normalised spellings of a heading or a citation, without a parenthetical."""
    bare = ORDINAL.sub("", text)
    return {
        v
        for v in {
            _norm(text),
            _norm(text.split("(")[0]),
            _norm(bare),
            _norm(bare.split("(")[0]),
        }
        if v
    }


def _markdown_files():
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        if set(path.relative_to(ROOT).parts) & SKIP_DIRS:
            continue
        if rel in SKIP_FILES or rel.startswith("tests/"):
            continue
        yield path, rel


def _headings() -> dict[str, set[str]]:
    index: dict[str, set[str]] = {}
    for path, rel in _markdown_files():
        found: set[str] = set()
        for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
            match = HEADING.match(line)
            if match:
                found |= _variants(match.group(1))
        index[rel] = found
    return index


def _resolve(raw: str, citing_rel: str) -> str | None:
    if raw.startswith(EXTERNAL_PREFIXES):
        return None
    candidate = raw.strip()
    for base in (Path(citing_rel).parent, Path("")):
        try:
            joined = (base / candidate).as_posix()
        except ValueError:
            continue
        parts: list[str] = []
        for part in joined.split("/"):
            if part == "..":
                if parts:
                    parts.pop()
            elif part not in ("", "."):
                parts.append(part)
        rel = "/".join(parts)
        if (ROOT / rel).is_file():
            return rel
    return None


def _resolves(cite: str, heading_variants: set[str]) -> bool:
    target = _norm(cite)
    if not target:
        return True
    for heading in heading_variants:
        if not heading:
            continue
        if heading == target or heading.startswith(target) or target.startswith(heading):
            return True
    return False


class SectionReferencesResolve(unittest.TestCase):
    def test_every_in_repo_section_citation_resolves(self) -> None:
        index = _headings()
        violations: list[str] = []
        for path, rel in _markdown_files():
            for number, line in enumerate(
                path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1
            ):
                if "§" not in line:
                    continue
                if any(r == rel and snippet in line for r, snippet in EXEMPT_LINES):
                    continue
                paths = [(m.end(), m.group(1)) for m in PATH.finditer(line)]
                if not paths:
                    continue
                for section in SECTION.finditer(line):
                    cite = section.group(1).strip()
                    # "§ Validation and `pipeline.md` § ..." cites two sections.
                    cite = re.sub(r"\s+(?:and|or|与|及)$", "", cite)
                    if not cite or NUMBERED.match(cite):
                        continue
                    before = [p for p in paths if p[0] <= section.start()]
                    if not before:
                        continue
                    raw = before[-1][1]
                    target = _resolve(raw, rel)
                    if target is None:
                        continue
                    if not _resolves(cite, index.get(target, set())):
                        violations.append(
                            f"{rel}:{number}: `{raw}` § {cite} -> no such heading"
                        )
        self.assertEqual(
            violations,
            [],
            "in-repo section citations that do not resolve to a heading:\n"
            + "\n".join(violations[:40]),
        )


if __name__ == "__main__":
    unittest.main()
