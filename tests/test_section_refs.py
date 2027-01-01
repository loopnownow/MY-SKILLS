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


# --- merged from test_rules_section_refs.py ---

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

import re
import unittest
from pathlib import Path

from tests.support import ROOT, lab_aliases, require_resolved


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


def _rules_markdown_files():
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

    def _case_every_live_rules_section_citation_resolves(self) -> None:
        violations: list[str] = []
        for path, rel in _rules_markdown_files():
            text = path.read_text(encoding="utf-8", errors="ignore")
            violations.extend(scan_text(text, self.rules, self.headings, self.letters, rel))
        self.assertEqual(
            violations,
            [],
            "stale MY-RULES section citations:\n" + "\n".join(violations[:60]),
        )

    def _case_scan_sees_citations(self) -> None:
        count = 0
        for path, _rel in _rules_markdown_files():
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

    def _case_gate_is_not_vacuous(self) -> None:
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
        good_range = "Rule: `{RULES}\\projects\\manuscript-docx.md` §M1–§M5."
        self.assertEqual(
            find_line_violations(
                good_range, self.rules, self.headings, self.letters
            ),
            [],
        )
        bad_range = "Rule: `{RULES}\\projects\\manuscript-docx.md` §M1–§M9."
        self.assertTrue(
            find_line_violations(
                bad_range, self.rules, self.headings, self.letters
            ),
            "§M1–§M9 must fail at the missing endpoint",
        )
        # A legitimate skill-local section citation is not this gate's target.
        local = "See `05_manuscript/advanced/Aitor-format.md` § Page."
        self.assertEqual(
            find_line_violations(local, self.rules, self.headings, self.letters),
            [],
        )

    def _case_fenced_code_blocks_are_ignored(self) -> None:
        text = "```\n`{RULES}\\My rule.md` §2.1\n```\n"
        self.assertEqual(
            scan_text(text, self.rules, self.headings, self.letters, "sample.md"),
            [],
        )
    def test_rules_section_references_resolve_contract(self) -> None:
        for label, case in (
            ("test_every_live_rules_section_citation_resolves", self._case_every_live_rules_section_citation_resolves),
            ("test_scan_sees_citations", self._case_scan_sees_citations),
            ("test_gate_is_not_vacuous", self._case_gate_is_not_vacuous),
            ("test_fenced_code_blocks_are_ignored", self._case_fenced_code_blocks_are_ignored),
        ):
            with self.subTest(label):
                case()
