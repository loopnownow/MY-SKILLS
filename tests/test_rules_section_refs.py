"""Cross-repo RULES section-anchor gate.

A live MY-SKILLS line that names a MY-RULES markdown file and then cites a
section with the section sign must point at a section that exists in that
MY-RULES file:

- numeric tokens (``§0``, ``§2``, ``§2.1``) must match a numbered heading
  (``# 2 ...`` / ``## 2.1 ...``);
- letter IDs (``§W6``, ``§S2``, ``§M1``) must have exactly one ``**§ID**``
  definition in the target file;
- both endpoints of a range (``§M1–§M4``) must resolve.

Fenced code blocks are ignored, and citations to skill-local markdown are not
this gate's business. A missing MY-RULES sibling fails loud, matching the
other cross-repo contract tests; set MY_SKILLS_ALLOW_MISSING_SIBLINGS=1 only on
a partial checkout.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

from tests.support import ROOT, lab_aliases, require_resolved

SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", "fixtures"}
SKIP_FILES = {"CHANGELOG.md"}

HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*$")
NUMBERED_HEADING = re.compile(r"^(\d+(?:\.\d+)*)(?:[.)])?(?:\s|$)")
LETTER_DEF = re.compile(r"\*\*§([A-Z]+\d+)\*\*")
SECTION_TOKEN = re.compile(r"§\s*([A-Za-z]+\d+|\d+(?:\.\d+)*)")
RANGE_SEP = re.compile(r"\s*[\u2013\u2014-]\s*§?\s*([A-Za-z]+\d+|\d+(?:\.\d+)*)")
RULES_PREFIX = "{RULES}"

BACKTICK = re.compile(r"`([^`\n]+)`")
RAW_RULES_PATH = re.compile(r"\{RULES\}[\\/][A-Za-z0-9_.\-\\/ ]*?\.md")
RAW_MY_RULE = re.compile(r"(?<![\w/\\`])My rule\.md")


def _rules_sibling() -> Path | None:
    """MY-RULES checkout: git sibling beside MY-SKILLS, else the {RULES} alias."""
    sibling = ROOT.parent / "MY-RULES"
    if sibling.is_dir():
        return sibling
    try:
        aliases = lab_aliases()
    except AssertionError:
        return None
    raw = str(aliases.get("RULES") or "").strip()
    if raw:
        path = Path(raw)
        if path.is_dir():
            return path
    return None


def _live_lines(text: str) -> list[str]:
    """Text lines with fenced-code-block lines blanked out (line count kept)."""
    out: list[str] = []
    in_fence = False
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith(("```", "~~~")):
            in_fence = not in_fence
            out.append("")
            continue
        out.append("" if in_fence else line)
    return out


def _markdown_files():
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        if set(path.relative_to(ROOT).parts) & SKIP_DIRS:
            continue
        if rel in SKIP_FILES or rel.startswith("tests/"):
            continue
        yield path, rel


def md_candidates(line: str) -> list[tuple[int, int, str]]:
    """Every markdown path candidate on a line, with its start/end offsets."""
    spans: list[tuple[int, int, str]] = []
    covered = [False] * len(line)
    for match in BACKTICK.finditer(line):
        content = match.group(1)
        if ".md" not in content:
            continue
        spans.append((match.start(1), match.end(1), content))
        for i in range(match.start(1), match.end(1)):
            covered[i] = True
    for pattern in (RAW_RULES_PATH, RAW_MY_RULE):
        for match in pattern.finditer(line):
            if any(covered[i] for i in range(match.start(), match.end())):
                continue
            spans.append((match.start(), match.end(), match.group(0)))
    spans.sort()
    return spans


def resolve_rules_target(token: str, rules_root: Path) -> Path | None:
    """Resolve a citation path to a file inside MY-RULES, or None."""
    text = token.strip().strip("`").strip().replace("\\", "/")
    if not text.lower().endswith(".md"):
        return None
    if text.startswith(RULES_PREFIX):
        text = text[len(RULES_PREFIX):].lstrip("/")
    if not text or text.startswith("/") or ":" in text:
        return None
    root = rules_root.resolve()
    candidate = (root / text).resolve()
    try:
        candidate.relative_to(root)
    except ValueError:
        return None
    return candidate if candidate.is_file() else None


def build_rules_index(rules_root: Path) -> tuple[dict[Path, set[str]], dict[Path, dict[str, int]]]:
    headings: dict[Path, set[str]] = {}
    letters: dict[Path, dict[str, int]] = {}
    for path in sorted(rules_root.rglob("*.md")):
        if any(part in {".git", "__pycache__", ".pytest_cache"} for part in path.parts):
            continue
        numbers: set[str] = set()
        definitions: dict[str, int] = {}
        for line in _live_lines(path.read_text(encoding="utf-8", errors="ignore")):
            heading = HEADING.match(line)
            if heading:
                numbered = NUMBERED_HEADING.match(heading.group(1))
                if numbered:
                    numbers.add(numbered.group(1))
            for match in LETTER_DEF.finditer(line):
                key = match.group(1)
                definitions[key] = definitions.get(key, 0) + 1
        resolved = path.resolve()
        headings[resolved] = numbers
        letters[resolved] = definitions
    return headings, letters


def _token_resolves(
    token: str,
    target: Path,
    headings: dict[Path, set[str]],
    letters: dict[Path, dict[str, int]],
) -> bool:
    if token[0].isdigit():
        return token in headings.get(target, set())
    return letters.get(target, {}).get(token, 0) == 1


def find_line_violations(
    line: str,
    rules_root: Path,
    headings: dict[Path, set[str]],
    letters: dict[Path, dict[str, int]],
) -> list[str]:
    """Violations for one line (without location prefix)."""
    if "§" not in line:
        return []
    candidates = md_candidates(line)
    if not candidates:
        return []
    resolved: list[tuple[int, Path | None, str]] = [
        (start, resolve_rules_target(token, rules_root), token)
        for start, _end, token in candidates
    ]
    violations: list[str] = []
    seen: set[str] = set()
    for section in SECTION_TOKEN.finditer(line):
        following = [item for item in resolved if item[0] > section.end()]
        if following and re.fullmatch(
            r"\s*(?:of|in|from|at|for)\s*`?\s*",
            line[section.end():following[0][0]],
            re.I,
        ):
            # `§8 of {RULES}\...md` names the target after the section token.
            _start, target, raw_path = following[0]
        else:
            prior = [item for item in resolved if item[0] <= section.start()]
            if not prior:
                continue
            _start, target, raw_path = prior[-1]
        if target is None:
            continue
        token = section.group(1)
        if not _token_resolves(token, target, headings, letters):
            message = (
                f"`{raw_path}` §{token} -> no unique definition in "
                f"{target.relative_to(rules_root.resolve()).as_posix()}"
            )
            if message not in seen:
                seen.add(message)
                violations.append(message)
        range_match = RANGE_SEP.match(line, section.end())
        if range_match:
            endpoint = range_match.group(1)
            if not _token_resolves(endpoint, target, headings, letters):
                message = (
                    f"`{raw_path}` §{token} range endpoint §{endpoint} -> "
                    f"no unique definition in "
                    f"{target.relative_to(rules_root.resolve()).as_posix()}"
                )
                if message not in seen:
                    seen.add(message)
                    violations.append(message)
    return violations


def scan_text(
    text: str,
    rules_root: Path,
    headings: dict[Path, set[str]],
    letters: dict[Path, dict[str, int]],
    rel: str,
) -> list[str]:
    violations: list[str] = []
    for number, line in enumerate(_live_lines(text), 1):
        for message in find_line_violations(line, rules_root, headings, letters):
            violations.append(f"{rel}:{number}: {message}")
    return violations


class RulesSectionReferencesResolve(unittest.TestCase):
    def setUp(self) -> None:
        self.rules = require_resolved(_rules_sibling(), "MY-RULES sibling")
        self.headings, self.letters = build_rules_index(self.rules)

    def test_every_live_rules_section_citation_resolves(self) -> None:
        violations: list[str] = []
        for path, rel in _markdown_files():
            text = path.read_text(encoding="utf-8", errors="ignore")
            violations.extend(scan_text(text, self.rules, self.headings, self.letters, rel))
        self.assertEqual(
            violations,
            [],
            "stale MY-RULES section citations:\n" + "\n".join(violations[:60]),
        )

    def test_scan_sees_citations(self) -> None:
        count = 0
        for path, _rel in _markdown_files():
            text = path.read_text(encoding="utf-8", errors="ignore")
            for line in _live_lines(text):
                if "§" not in line:
                    continue
                count += sum(
                    1
                    for _start, target, _token in (
                        (start, resolve_rules_target(token, self.rules), token)
                        for start, _end, token in md_candidates(line)
                    )
                    if target is not None
                )
        self.assertGreater(count, 0, "the RULES section scan saw no citations")

    def test_gate_is_not_vacuous(self) -> None:
        """A stale numeric token fails; a valid letter ID passes."""
        stale = "Grilling policy: `{RULES}\\My rule.md` §2.1 (grilling)."
        self.assertTrue(
            find_line_violations(stale, self.rules, self.headings, self.letters),
            "§2.1 must not resolve against My rule.md",
        )
        good = "Grilling policy: `{RULES}\\core\\execution.md` §W6 (grilling)."
        self.assertEqual(
            find_line_violations(good, self.rules, self.headings, self.letters),
            [],
            "§W6 must resolve against execution.md",
        )
        # Numeric heading that does exist passes.
        numeric = "Write gate: `{RULES}\\My rule.md` §2."
        self.assertEqual(
            find_line_violations(numeric, self.rules, self.headings, self.letters),
            [],
        )
        # A letter ID that is absent fails.
        missing_letter = "Owner-edit stop: `{RULES}\\My rule.md` §W9."
        self.assertTrue(
            find_line_violations(
                missing_letter, self.rules, self.headings, self.letters
            ),
            "§W9 must not resolve against My rule.md",
        )
        # A range must resolve at both endpoints.
        good_range = "Rule: `{RULES}\\projects\\manuscript-docx.md` §M1–§M4."
        self.assertEqual(
            find_line_violations(
                good_range, self.rules, self.headings, self.letters
            ),
            [],
        )
        bad_range = "Rule: `{RULES}\\projects\\manuscript-docx.md` §M1–§M5."
        self.assertTrue(
            find_line_violations(
                bad_range, self.rules, self.headings, self.letters
            ),
            "§M1–§M5 must fail at the missing endpoint",
        )
        # A legitimate skill-local section citation is not this gate's target.
        local = "See `05_manuscript/advanced/Aitor-format.md` § Page."
        self.assertEqual(
            find_line_violations(local, self.rules, self.headings, self.letters),
            [],
        )

    def test_fenced_code_blocks_are_ignored(self) -> None:
        text = "```\n`{RULES}\\My rule.md` §2.1\n```\n"
        self.assertEqual(
            scan_text(text, self.rules, self.headings, self.letters, "sample.md"),
            [],
        )


if __name__ == "__main__":
    unittest.main()
