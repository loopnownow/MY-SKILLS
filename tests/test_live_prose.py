"""Banned leftover vocabulary in the live tree.

Historical names may live in tests/retired_ids.py, CHANGELOG.md (brief notes),
route-contract must_not_contain lists, and LICENSE_NOTE provenance. They must
not reappear as live pack slugs, layer names, env vars, or triggers.
"""
from __future__ import annotations

from pathlib import Path
import re
import unittest

from tests.support import ROOT

SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", "tests"}
SCAN_SUFFIXES = {".md", ".yaml", ".yml", ".txt", ".tsv", ".py", ".json"}

# Brief CHANGELOG notes may mention a retired word once as history.
CHANGELOG_ALLOW = ROOT / "CHANGELOG.md"
REGISTRY_ALLOW = ROOT / "00_orchestrator" / "registry.yaml"
ROUTE_CONTRACT = ROOT / "00_orchestrator" / "route-contract.yaml"

HUMANIZE = re.compile(r"(?i)\bhumanize\b")

LITERALS = (
    "01_skill-integration",
    "04_analysis",
    "write-venue",
    "response-tone-polisher",
    "ODOC_CODE",
    "G-04",
    "G-CIT",
    "0doc",
    "0del",
    "0Grok",
    "00ds",
)

PERSONAL_LAYER = re.compile(
    r"(?i)("
    r"个人修订层"
    r"|personal layer"
    r"|`personal` layer"
    r"|layer name `personal`"
    r"|layer（personal"
    r"|layer \(personal"
    r"|advanced/personal style"
    r"|retired `personal` layer"
    r")"
)
MOUNT_WORDS = re.compile(r"(?i:(\bmount(?:ed)?\b)|\bMOUNTED\b)|\bPROPOSED\b")
HOUSE_TRIGGER = re.compile(r"(?i)(_house|Manuscript_\*?_house)")
JINSHAN_SLUG = re.compile(
    r"(?i)(jinshan-form-pack|jinshanyiyuan|jinshanquweijianwei|jinshan-form)"
)

PROVENANCE_NAMES = {"LICENSE_NOTE.txt", "polite_expressions.json"}


def _iter_files():
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in SCAN_SUFFIXES:
            continue
        if SKIP_DIRS & set(path.parts):
            continue
        yield path


class BannedWords(unittest.TestCase):
    def test_retired_tokens_absent_from_live_tree(self) -> None:
        bad: list[str] = []
        for path in _iter_files():
            rel = path.relative_to(ROOT).as_posix()
            text = path.read_text(encoding="utf-8", errors="ignore")
            is_changelog = path.resolve() == CHANGELOG_ALLOW.resolve()
            is_registry = path.resolve() == REGISTRY_ALLOW.resolve()
            is_route = path.resolve() == ROUTE_CONTRACT.resolve()
            is_prov = path.name in PROVENANCE_NAMES
            for i, line in enumerate(text.splitlines(), 1):
                loc = f"{rel}:{i}: {line.strip()[:160]}"
                for lit in LITERALS:
                    if lit not in line:
                        continue
                    if is_changelog:
                        continue
                    if is_route and lit in {"write-venue", "response-tone-polisher"}:
                        continue
                    if is_prov and lit == "response-tone-polisher":
                        continue
                    bad.append(loc)
                if HUMANIZE.search(line) and not is_changelog:
                    bad.append(loc)
                if PERSONAL_LAYER.search(line) and not is_changelog:
                    bad.append(loc)
                if MOUNT_WORDS.search(line):
                    if is_changelog:
                        continue
                    if is_registry and re.search(r"\bPROPOSED\b", line) and not re.search(r"(?i)\b(mount|mounted|MOUNTED)\b", line):
                        continue
                    # route / tests already skipped; allow "unmount" ? not listed
                    bad.append(loc)
                if HOUSE_TRIGGER.search(line) and not is_changelog:
                    bad.append(loc)
                if JINSHAN_SLUG.search(line) and not is_changelog:
                    bad.append(loc)
        # de-dup while preserving order
        seen = []
        seen_set = set()
        for item in bad:
            if item in seen_set:
                continue
            seen_set.add(item)
            seen.append(item)
        self.assertEqual(
            seen,
            [],
            "banned leftover vocabulary in the live tree:\n" + "\n".join(seen[:60]),
        )


# --- merged from test_history_policy.py ---

"""Live skill prose must not record change history."""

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


# --- merged from test_skill_descriptions.py ---

"""Live skill descriptions state current capabilities, not history."""

import re
import unittest
from pathlib import Path

import yaml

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


# --- merged from test_no_old_bucket_paths.py ---

"""禁止旧桶路径回归。

口径（{RULES}/database/db-library-layout.md）：家族目录只认 `_PHI` / `__zip`（学位目标落点 `__zip\\thesis`；勿再新建 `_thesis`）；
旧名 `_db` / `_share` / `modal_` 只允许出现在历史台账行（含 `PR #` 的说明）里。

匹配只针对「路径形态」：
- `_share/`、`_db/`（后接路径分隔符）
- 裸词 `_db`（前后都不是标识符字符）
- `modal_` 前缀

`verify_db`、`build_code_db.py`、`path_shared` 这类标识符天然不命中（前后是字母）。
"""


import re
from pathlib import Path

SCAN_SUFFIX = {".md", ".yaml", ".yml"}
SKIP_PARTS = {".git", "tests", "__pycache__", "node_modules", "_work"}
LEDGER_MARK = "PR #"

PATTERNS = [
    ("_share/", re.compile(r"(?<![A-Za-z0-9_])_share/")),
    ("_db/", re.compile(r"(?<![A-Za-z0-9_])_db/")),
    ("bare _db", re.compile(r"(?<![A-Za-z0-9_])_db(?![A-Za-z0-9_])")),
    ("modal_", re.compile(r"(?<![A-Za-z0-9_])modal_[A-Za-z0-9]")),
]


def _scan_files():
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in SCAN_SUFFIX:
            continue
        if any(part in SKIP_PARTS for part in path.relative_to(ROOT).parts):
            continue
        yield path


def test_no_old_bucket_paths():
    hits = []
    for path in _scan_files():
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            if LEDGER_MARK in line:
                continue
            for name, rx in PATTERNS:
                if rx.search(line):
                    hits.append(
                        f"{path.relative_to(ROOT).as_posix()}:{lineno}: [{name}] "
                        f"{line.strip()[:140]}"
                    )
                    break
    assert not hits, "旧桶路径残留（改用 _PHI / __zip，学位改挂 __zip/thesis）：\n" + "\n".join(hits)


# --- merged from test_stub_policy.py ---

"""Stub policy: pointer-only markdown must have a live consumer.

A "stub" is a leftover shell: a `.md` whose body is only a move/pointer cue
(`pointer stub`, `thin pointer`, `Body moved`, `moved to`, `已移至`). It is
transient, not a contract: either a live consumer still reads that exact path
(declared in ALLOW with a reason), or the file is deleted.

Entry names (SKILL.md / README.md / MODULE.md / INDEX.md) are navigation files,
not stubs, and are exempt by name.
"""

import re
import unittest
from pathlib import Path


ENTRY_NAMES = {"SKILL.md", "README.md", "MODULE.md", "INDEX.md"}

# Pointer-only files deliberately kept because a live consumer reads this exact
# path as its entry point. Key = repo-relative POSIX path, value = reason.
ALLOW = {
    "05_manuscript/base/vocab/L2/preferred.md":
        "base-layer L2 entry; 05_manuscript/SKILL.md and route.md read it as the base index",
}

CUE = re.compile(r"pointer stub|pointer shell|moved to|已移至|已迁移|Body moved|thin pointer", re.I)


def pointer_only(path: Path) -> bool:
    text = path.read_text(encoding="utf-8", errors="replace")
    body = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    lines = [ln for ln in body.splitlines()
             if ln.strip() and not ln.lstrip().startswith("#")]
    return len(lines) <= 5 and bool(CUE.search(body))


class TestStubPolicy(unittest.TestCase):
    def _case_no_pointer_only_stubs_without_consumer(self) -> None:
        hits = []
        for p in ROOT.rglob("*.md"):
            if ".git" in p.parts or p.name in ENTRY_NAMES:
                continue
            rel = p.relative_to(ROOT).as_posix()
            if rel in ALLOW:
                continue
            if pointer_only(p):
                hits.append(rel)
        self.assertEqual(
            hits, [],
            "pointer-only stubs without a live consumer: "
            f"{hits}; delete them, or add a reason to ALLOW in this file",
        )

    def _case_allow_entries_have_reason(self) -> None:
        for rel, reason in ALLOW.items():
            self.assertTrue(reason.strip(), f"{rel}: ALLOW needs a reason")
    def test_test_stub_policy_contract(self) -> None:
        for label, case in (
            ("test_no_pointer_only_stubs_without_consumer", self._case_no_pointer_only_stubs_without_consumer),
            ("test_allow_entries_have_reason", self._case_allow_entries_have_reason),
        ):
            with self.subTest(label):
                case()



# --- merged from test_qc_guards.py ---

"""QC guards added by CHG-20261029: retired lab tree, anchors, flow steps, punctuation wording.

Config
------
QC_SCAN_SUFFIX : text suffixes scanned
SKIP_FILES  : historical ledgers allowed to name retired things
"""

import difflib
import re
import unittest

from tests.support import ROOT

QC_SCAN_SUFFIX = (".md", ".yaml", ".py", ".json")
SKIP_FILES = {"VERSION.txt", "CHANGELOG.md"}
FENCE = re.compile(r"^```.*?^```", re.S | re.M)


def live_files(suffixes=QC_SCAN_SUFFIX):
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or p.suffix not in suffixes or p.name in SKIP_FILES:
            continue
        if ".git" in p.parts or "tests" in p.relative_to(ROOT).parts[:1]:
            continue
        yield p


def slug(h: str) -> str:
    h = re.sub(r"[`*_]", "", h.strip().lower())
    return re.sub(r"[^\w\u4e00-\u9fff\- ]", "", h).replace(" ", "-")


class RetiredLabTree(unittest.TestCase):
    PAT = re.compile(r"\{doc_root\}[\\/]+(?:0[0-9]-[a-z-]+)[\\/]")

    def test_no_numbered_doc_root_subtree(self) -> None:
        bad = [f"{p.relative_to(ROOT)}: {m.group(0)}" for p in live_files()
               for m in self.PAT.finditer(p.read_text(encoding="utf-8", errors="ignore"))]
        self.assertEqual(bad, [], "retired {doc_root}\\0N-* tree still cited; use an alias or {lib_root}")


class MarkdownAnchors(unittest.TestCase):
    LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s#]*)#([^)\s]+)\)")

    def test_anchor_targets_exist(self) -> None:
        heads = {}
        def heads_of(path):
            if path not in heads:
                t = FENCE.sub("", path.read_text(encoding="utf-8", errors="ignore"))
                heads[path] = {slug(m.group(1)) for m in re.finditer(r"^#{1,6}\s+(.*)$", t, re.M)}
            return heads[path]
        bad = []
        for p in live_files((".md",)):
            t = FENCE.sub("", p.read_text(encoding="utf-8", errors="ignore"))
            for m in self.LINK.finditer(t):
                tgt = (p.parent / m.group(1)).resolve() if m.group(1) else p
                if m.group(1) and not tgt.is_file():
                    bad.append(
                        f"missing target: {p.relative_to(ROOT)} -> {m.group(1)}"
                    )
                    continue
                if tgt.is_file() and tgt.suffix == ".md" and slug(m.group(2)) not in heads_of(tgt):
                    bad.append(f"{p.relative_to(ROOT)} -> {m.group(1)}#{m.group(2)}")
        self.assertEqual(bad, [])


class FlowSteps(unittest.TestCase):
    ITEM = re.compile(r"^\s*\d+[.)]\s+(.*\S)\s*$")

    def test_no_adjacent_duplicate_numbered_steps(self) -> None:
        bad = []
        for p in live_files((".md",)):
            prev = None
            for n, line in enumerate(FENCE.sub("", p.read_text(encoding="utf-8", errors="ignore")).splitlines(), 1):
                m = self.ITEM.match(line)
                cur = re.sub(r"[`*_]", "", m.group(1)).lower() if m else None
                if cur and prev and len(cur) > 12 and difflib.SequenceMatcher(None, prev, cur).ratio() >= 0.9:
                    bad.append(f"{p.relative_to(ROOT)}:{n}")
                prev = cur
        self.assertEqual(bad, [])


class PunctuationWording(unittest.TestCase):
    RETIRED = ("More than 2 em dashes per 1000 words", "en dashes, and colons as routine",
               "Prefer sentences, commas, semicolons", "comma, semicolon, parentheses",
               # owner t1683u 2026-11-06 reversed the 2026-10-30 en-dash ban; these
               # wordings must not come back into live prose.
               "Hard ban** en-dash", "never use en-dash", "En-dash is banned",
               "en-dash (U+2013) is banned", "En-dash (U+2013) is banned",
               "use ASCII `-` for all ranges", "always ASCII hyphen",
               # owner t1761u 2026-11-07 allowed U+2212; do not reintroduce a ban.
               "Unicode minus is banned", "U+2212) is banned", "hard ban** Unicode minus",
               "math minus `−` in formulas only")

    def _case_superseded_wording_absent(self) -> None:
        bad = [f"{p.relative_to(ROOT)}: {s}" for p in live_files((".md",))
               for s in self.RETIRED if s in p.read_text(encoding="utf-8", errors="ignore")]
        self.assertEqual(bad, [])

    def _case_en_dash_allowed_rule_has_one_home(self) -> None:
        # Rule home is ban-phrases.md; the derived docs must not reintroduce a ban.
        home = (ROOT / "05_manuscript" / "base" / "vocab" / "L1" / "ban-phrases.md").read_text(encoding="utf-8")
        self.assertIn("En-dash (U+2013) is **allowed**", home)
        aitor = (ROOT / "05_manuscript" / "advanced" / "Aitor-format.md").read_text(encoding="utf-8")
        self.assertIn("**En dash allowed**", aitor)

    def _case_unicode_minus_allowed_rule_has_one_home(self) -> None:
        # owner t1761u 2026-11-07: U+2212 allowed beside en-dash; em-dash / ≈ stay banned.
        home = (ROOT / "05_manuscript" / "base" / "vocab" / "L1" / "ban-phrases.md").read_text(encoding="utf-8")
        self.assertIn("Unicode minus (U+2212", home)
        self.assertIn("is **allowed**", home)
        aitor = (ROOT / "05_manuscript" / "advanced" / "Aitor-format.md").read_text(encoding="utf-8")
        self.assertIn("**Unicode minus allowed**", aitor)
    def test_punctuation_wording_contract(self) -> None:
        for label, case in (
            ("test_superseded_wording_absent", self._case_superseded_wording_absent),
            ("test_en_dash_allowed_rule_has_one_home", self._case_en_dash_allowed_rule_has_one_home),
            ("test_unicode_minus_allowed_rule_has_one_home", self._case_unicode_minus_allowed_rule_has_one_home),
        ):
            with self.subTest(label):
                case()
