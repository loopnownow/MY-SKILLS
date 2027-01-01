
"""Documented paths resolve, owners resolve, no external renderer.

Merged from: `test_inline_paths_exist.py`, `test_owner_fields.py`, `test_no_external_renderer.py`.
"""
from __future__ import annotations

import os
import posixpath
import re
import unittest
from pathlib import Path

from tests.support import (
    ALLOW_MISSING_SIBLINGS_ENV,
    MOCK_ROOT_ENV,
    ONE,
    ROOT,
    allow_missing_siblings,
    facility_aliases,
    facility_split,
    lab_aliases,
    mock_root,
    skeleton_sections,
)

BT = re.compile(r"`([^`\n]+)`")
FENCE = re.compile(r"^```.*?^```", re.S | re.M)
TOPS = (
    "00_orchestrator/",
    "02_data-processing/",
    "03_research/",
    "05_manuscript/",
    "06_review/",
    "07_response/",
    "tests/",
    "docs/",
)
ALLOW_MISSING = {
    "docs/",  # optional viz outputs; often regenerated locally
    # Explicit "do NOT create this parallel file" example in coding-qc.md.
    # Not a pointer; keep the token so the ban stays readable.
    "02_data-processing/code-qc.md",
}
SKIP_FILE_PREFIXES = (
    "VERSION.txt",
    "CHANGELOG.md",
)
FORBIDDEN_BARE_RELATIVE = (
    "qc/local-checks.md",
)
OWNER_RE = re.compile(r"^owner:\s*[\"']?([^\"'\n]+)[\"']?\s*$", re.M)
ALLOW_OWNER_VALUES: set[str] = set()
HIST = re.compile(r"deleted|removed|former|archived|retired|no external renderer", re.I)
ALLOW_FILES = {"CHANGELOG.md"}
SKIP_DIRS = {".git", "__pycache__", ".pytest_cache"}
ALLOW_MISSING.add(r"{doc_root}\_templates\EXTRACT-LOG.md")  # optional write target; may not exist yet
# Explicit "do NOT create" ban in `00_orchestrator/harvest/SKILL.md` §8: round working directories
# live under `{DEL}`, so a `{doc_root}\_harvest\rounds\` floor must stay absent. Both cites are the
# ban itself (a negative example), not a pointer; they cannot resolve by design.
ALLOW_MISSING.add("{doc_root}\\_harvest\\rounds\\")

ALIASES = facility_aliases()
ALIAS_TOKEN = re.compile(r"\{([A-Za-z0-9_]+)\}([^`]*)")


def _raw_aliases() -> dict:
    """RULES `paths.yaml` verbatim — the live-disk targets, never the CI mock."""
    return lab_aliases()


def _slash(value: str) -> str:
    return value.replace(chr(92), "/")


def _rest_path(raw: str) -> str:
    """Path part of a `{alias}...` token; later words are CLI arguments.

    `My rule.md` is the one alias-relative path with a space, so keep that pair;
    every other whitespace ends the path.
    """
    stripped = raw.strip()
    if stripped.startswith(("&&", "|")):
        return ""
    parts = stripped.split()
    if len(parts) >= 2 and parts[0].endswith(("\\My", "/My")) and parts[1] == "rule.md":
        return parts[0] + " " + parts[1]
    return parts[0] if parts else ""


def _alias_problems(rel: str, tok: str) -> list[str]:
    problems: list[str] = []
    for match in ALIAS_TOKEN.finditer(tok):
        key = match.group(1)
        if key not in ALIASES:
            continue
        root = Path(_slash(str(ALIASES[key])))
        rest = _slash(_rest_path(match.group(2))).lstrip("/")
        if not rest or re.search(r"[<>*?\[\]{}]", rest):
            continue
        # `{DEL}` is a park: its contents may already be gone, so a citation
        # there is not a live path this gate should require.
        if key == "DEL":
            continue
        # Placeholders, not paths: "…" continuations and XX year/version slots.
        if "…" in rest or re.search(r"X{2,}", rest):
            continue
        if "{" + key + "}" + match.group(2) in ALLOW_MISSING:
            continue
        if not root.exists():
            continue
        # {github_root} holds the three clones. {doc_root} is the library root
        # (former _Docs, with _library flattened). Inventory off-git library
        # files only when the real {doc_root} tree is present.
        if key == "doc_root" and not any(
            (root / marker).exists()
            for marker in ("_library", "_harvest", "_templates", "README.md")
        ):
            continue
        if not (root / rest).exists():
            problems.append(f"{rel}: `{{{key}}}{match.group(2)}` (alias target missing)")
    return problems


class InlinePathsExist(unittest.TestCase):
    def test_backtick_repo_paths_exist_or_allowlisted(self) -> None:
        missing: list[str] = []
        for path in ROOT.rglob("*.md"):
            if any(part in SKIP_DIRS for part in path.parts):
                continue
            if path.parts[0] == "tests":
                continue
            rel = path.relative_to(ROOT).as_posix()
            if rel in SKIP_FILE_PREFIXES or rel.startswith(SKIP_FILE_PREFIXES):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for m in BT.finditer(FENCE.sub("", text)):
                tok = m.group(1).strip()
                missing.extend(_alias_problems(rel, tok))
                if ALIAS_TOKEN.search(tok):
                    continue
                if "/" not in tok and "\\" not in tok:
                    continue
                if tok.startswith(
                    ("http://", "https://", "D:", "L:", "C:", "{", "<", "#", "mailto:", "file:")
                ):
                    continue
                clean = tok.split()[0].rstrip(".,);:\"'")
                clean = clean.replace("\\", "/").split("#", 1)[0]
                if clean.startswith("./"):
                    clean = clean[2:]
                if not clean.startswith(TOPS):
                    continue
                if clean in ALLOW_MISSING:
                    continue
                if not (ROOT / clean).exists():
                    missing.append(f"{rel}: `{clean}`")
        self.assertEqual(
            missing,
            [],
            "inline paths missing (add to ALLOW_MISSING only with cause):\n"
            + "\n".join(missing[:50]),
        )
class BareRelativeCites(unittest.TestCase):
    def test_no_forbidden_bare_relative_cites(self) -> None:
        hits: list[str] = []
        for path in ROOT.rglob("*.md"):
            if any(part in {".git", "__pycache__", ".pytest_cache"} for part in path.parts):
                continue
            rel = path.relative_to(ROOT).as_posix()
            if rel.startswith("tests/") or rel in SKIP_FILE_PREFIXES or rel.startswith(SKIP_FILE_PREFIXES):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for bare in FORBIDDEN_BARE_RELATIVE:
                needle = f"`{bare}`"
                if needle in text:
                    hits.append(f"{rel}: {needle}")
        self.assertEqual(hits, [], "forbidden bare relative cites:\n" + "\n".join(hits[:40]))
class OwnerFields(unittest.TestCase):
    def test_base_owner_fields_resolve(self) -> None:
        missing: list[str] = []
        seen = 0
        for path in ROOT.rglob("*"):
            if not path.is_file() or path.name not in ("SKILL.md", "MODULE.md"):
                continue
            rel_parts = path.relative_to(ROOT).parts
            if "base" not in rel_parts and "qc" not in rel_parts:
                continue
            if any(p.startswith(".") for p in rel_parts):
                continue
            text = path.read_text(encoding="utf-8")
            for m in OWNER_RE.finditer(text):
                seen += 1
                owner = m.group(1).strip().strip("\"'")
                if owner in ALLOW_OWNER_VALUES:
                    continue
                # owners are repo-relative posix paths
                target = ROOT / owner
                if not target.exists():
                    rel = path.relative_to(ROOT).as_posix()
                    missing.append(f"{rel}: owner={owner}")
        self.assertGreaterEqual(seen, 20, "expected many owner: fields under base/")
        self.assertEqual(missing, [], "owner paths missing:\n" + "\n".join(missing))
class NoExternalRendererReference(unittest.TestCase):
    def test_no_live_archify_reference(self) -> None:
        hits: list[str] = []
        for path in ROOT.rglob("*"):
            if not path.is_file() or path.suffix not in {".md", ".yaml", ".yml", ".py", ".mmd"}:
                continue
            if set(path.parts) & SKIP_DIRS:
                continue
            rel = path.relative_to(ROOT).as_posix()
            if rel in ALLOW_FILES or rel.startswith("tests/"):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for i, line in enumerate(text.splitlines(), 1):
                if "archify" not in line.lower():
                    continue
                if HIST.search(line):
                    continue
                hits.append(f"{rel}:{i}: {line.strip()[:110]}")
        self.assertEqual(hits, [], "live external-renderer references:\n" + "\n".join(hits[:20]))


NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{2,58}\.md$")
TICK_RE = re.compile(r"`([^`]{2,90})`")
HIST_LINE = re.compile(
    r"archived|historical|legacy|former|formerly|merged|absorbed|retired|relocated|"
    r"pruned|not on disk|do not recreate|do not create|distill of|dated snapshot|"
    r"勿建|do not recreate|不另建|do not create separately|归档|archive|archived|已并入|merged into|历史|historical",
    re.I,
)

# Documents that live on the lab disk (`{doc_root}`), in an upstream skill, in MY-RULES,
# or in a dated snapshot note, not in this repo.
EXTERNAL = {
    "Lab-STE-SPEC.md",
    "acceptance-gate.md",
    "gate_mechanical.md",
    "citation-formats.md",
    "api-documentation.md",
    "experiment-integrity.md",
    "evidence-precheck.md",
    "evidence-request.md",
    "skills.md",
    "coding-principles.md",
    "changelog.md",
    "CHANGELOG_*.md",
    "manuscript-revision.md",
    "EXECUTION.md",
    "workspace-layout.md",
    "structures.md",
    "examples.md",
    "literature-evidence-2023-2026.md",
    "INTEGRATION_MAP-20261007.md",
    "INTEGRATION_MAP.archive.md",
    "INTEGRATION_MAP-YYYYMMDD.md",
    "INDEX-thesis.md",
    "themes.md",
    "HARVEST-STANDARD.md",
    "harvest-projects-cut.md",
    "harvest-verified-links.md",
    "03-001-hospital-campus-research-fund.md",
    "03-002-national-science-foundation-youth.md",
    "03-003-university-phd-research-plan.md",
    "03-004-district-health-commission.md",
    "03-005-hospital-graduate-proposal.md",
    "03-006-hospital-graduate-proposal-2.md",
    "03-007-hospital-graduate-proposal-3.md",
    "03-008-hospital-research-fund.md",
    "03-009-hospital-youth-startup-clinical.md",
}

# Report artifacts the running task writes; they are names, not repo files.
ARTIFACTS = {
    "RESUBMIT_REPORT.md",
    "PAPER_CLAIM_AUDIT.md",
    "CLAIMS_FROM_RESULTS.md",
    "figure-manifest.md",
    "journals-submitted.md",
    "house-format.md",
}


def _iter_md():
    for path in ROOT.rglob("*"):
        if path.is_file() and path.suffix == ".md" and not (SKIP_DIRS & set(path.parts)):
            yield path


class BareMdCites(unittest.TestCase):
    def test_bare_md_names_resolve(self) -> None:
        known = {path.name for path in ROOT.rglob("*") if path.is_file()}
        missing: list[str] = []
        for path in _iter_md():
            rel = path.relative_to(ROOT).as_posix()
            for line_no, line in enumerate(
                path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1
            ):
                if HIST_LINE.search(line):
                    continue
                for match in TICK_RE.finditer(line):
                    token = match.group(1).strip()
                    if not NAME_RE.match(token) or "/" in token:
                        continue
                    if token in known or token in EXTERNAL or token in ARTIFACTS:
                        continue
                    missing.append(f"{rel}:{line_no}: `{token}`")
        self.assertEqual(
            missing,
            [],
            "bare .md cites that resolve nowhere (add the file, fix the cite, or "
            "list it in EXTERNAL/ARTIFACTS):\n" + "\n".join(missing[:40]),
        )

# Bare relative tokens (`references/x.md`, `advanced/y.md`) are resolved against the
# citing file's directory first. When that fails they must carry an explicit seat or
# module prefix, name an alias/{doc_root} root, or sit on a line that marks the target as
# history. Guards the 2026-10-26 pointer sweep from regressing.
BARE_SKIP_PREFIXES = (
    "ref/",
    "{lib_root}/",
    "_library/",
    "_meta/",
    "MY-SKILLS/",
    "~/",
    "templates/",
    "scripts/",
    "archive/",
    "01_skill-integration/",
    "04_analysis/",
    "03-research/",
)
BARE_ALIAS_ROOTS = ("{doc_root}", "{lib_root}", "{github_root}", "{mem_root}", "{RULES}", "{SKILLS}", "{DEL}", "{RAW}", "{code_")
BARE_HISTORY = re.compile(
    r"former|prior path|moved from|now in park|lived at|not vendored|not on disk|no longer|"
    r"deleted|removed|archived|historical|absorbed|pruned|retired|distill of|used to live|"
    r"renamed|park\b|仓内无此|历史|已吸收|已归档",
    re.I,
)


def _bare_tokens(line: str) -> list[str]:
    tokens: list[str] = []
    for match in TICK_RE.finditer(line):
        raw = match.group(1).strip()
        if raw.startswith(("http", "D:", "C:", "L:", "{", "<", "#", "mailto:", "file:", "~")):
            continue
        token = raw.split()[0].rstrip(".,);:\"'").replace("\\", "/").split("#")[0]
        if not token.endswith(".md") or "/" not in token:
            continue
        if any(ch in token for ch in "<>*"):
            continue
        if token.startswith(TOPS) or token.startswith("./"):
            continue
        tokens.append(token)
    return tokens


class BareRelativeResolves(unittest.TestCase):
    def test_bare_relative_pointers_resolve_from_citing_file(self) -> None:
        files = {
            path.relative_to(ROOT).as_posix()
            for path in ROOT.rglob("*")
            if path.is_file() and not (SKIP_DIRS & set(path.parts))
        }
        problems: list[str] = []
        for path in _iter_md():
            rel = path.relative_to(ROOT).as_posix()
            if rel.startswith("tests/"):
                continue
            base = rel.rsplit("/", 1)[0] if "/" in rel else ""
            for line_no, line in enumerate(
                path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1
            ):
                for token in _bare_tokens(line):
                    if posixpath.normpath(posixpath.join(base, token)) in files:
                        continue
                    if token.startswith(BARE_SKIP_PREFIXES):
                        continue
                    if BARE_HISTORY.search(line) or any(root in line for root in BARE_ALIAS_ROOTS):
                        continue
                    suffix = [name for name in files if name.endswith("/" + token)]
                    if len(suffix) == 1:
                        problems.append(f"{rel}:{line_no}: `{token}` -> write `{suffix[0]}`")
                    else:
                        problems.append(f"{rel}:{line_no}: `{token}` -> no unique target ({len(suffix)})")
        self.assertEqual(
            problems,
            [],
            "bare relative pointers must resolve from the citing file, carry a seat "
            "prefix, or be marked as history:\n" + "\n".join(problems[:40]),
        )



class AliasGateIsLive(unittest.TestCase):
    """The facility alias gate must actually check something.

    `_alias_problems` returns early whenever an alias root is absent, so on a
    runner that has no `D:\\MyProjects\\_DataBase` (and no `.Del`,
    `.Mem`) every alias pointing under those trees went unchecked: the gate was
    green because it did nothing. CI sets MY_SKILLS_MOCK_ROOT and repoints those
    aliases at a materialized mock tree; these tests pin both halves of the fix
    so the gate cannot quietly go blind again.
    """

    def test_facility_alias_roots_exist(self) -> None:
        """Every facility-rooted alias must resolve, or the gate silently skips it."""
        raw = _raw_aliases()
        missing = [
            f"{key}={ALIASES.get(key, value)}"
            for key, value in raw.items()
            if facility_split(value, raw) is not None
            and not Path(_slash(str(ALIASES.get(key, value)))).exists()
        ]
        if missing and allow_missing_siblings():
            self.skipTest(
                "facility alias roots absent (allowed by "
                f"{ALLOW_MISSING_SIBLINGS_ENV} on a partial checkout)"
            )
        self.assertEqual(
            missing,
            [],
            "facility alias roots do not exist, so the alias gate would silently "
            "skip every citation under them (set MY_SKILLS_MOCK_ROOT on CI):\n"
            + "\n".join(missing),
        )

    def test_skeleton_covers_every_facility_cite(self) -> None:
        """No facility cite may be left unchecked for want of a skeleton entry."""
        unchecked = _facility_cites_not_covered()
        if unchecked and mock_root() is None:
            self.skipTest(f"{MOCK_ROOT_ENV} unset; the live lab tree is checked instead")
        self.assertEqual(
            unchecked,
            [],
            "citations under a facility root have no skeleton entry, so CI would "
            "materialize nothing and the gate would still silently skip them; add "
            "them to tests/fixtures/lab-root-skeleton.txt (or fix the cite):\n"
            + "\n".join(unchecked[:40]),
        )

    def test_skeleton_entries_exist_on_lab_tree(self) -> None:
        """Skeleton entries must be real lab paths, never padding to force CI green."""
        if mock_root() is not None:
            self.skipTest(f"{MOCK_ROOT_ENV} set; nothing to verify against")
        real = _raw_aliases()
        lab_root = Path(_slash(str(real.get("lab_root", ""))))
        if not (lab_root / "_DataBase").is_dir():
            self.skipTest(f"lab facility roots absent ({lab_root}); skip off non-lab host")
        missing: list[str] = []
        for name, entries in skeleton_sections().items():
            for entry in entries:
                target = lab_root / name / entry.rstrip("/").replace("/", os.sep)
                if not target.exists():
                    missing.append(f"{name}/{entry}")
        self.assertEqual(
            missing,
            [],
            "tests/fixtures/lab-root-skeleton.txt lists paths that do not exist "
            "on the lab tree, so the CI mock would fake them into existence:\n"
            + "\n".join(missing[:40]),
        )


def _facility_cites_not_covered() -> list[str]:
    """Facility cites whose target the skeleton does not provide.

    A cite can only be checked in CI when the mock has the file it points at, so
    every facility cite that is not a placeholder must have a skeleton entry.
    """
    covered = {
        posixpath.normpath(posixpath.join(name, entry.rstrip("/")))
        for name, entries in skeleton_sections().items()
        for entry in entries
    }
    real = _raw_aliases()
    problems: list[str] = []
    for path in ROOT.rglob("*.md"):
        if SKIP_DIRS & set(path.parts) or path.parts[0] == "tests":
            continue
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(SKIP_FILE_PREFIXES):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for match in BT.finditer(FENCE.sub("", text)):
            token = match.group(1).strip()
            for alias in ALIAS_TOKEN.finditer(token):
                key, rest = alias.group(1), alias.group(2)
                if key not in real:
                    continue
                # Trash is a park, not a live target: no skeleton entry needed.
                if key == "DEL":
                    continue
                # ALLOW_MISSING cites are skipped by the gate itself, with cause
                # recorded above; they are not pointers and cannot be materialized.
                if "{" + key + "}" + rest in ALLOW_MISSING:
                    continue
                split = facility_split(real[key], real)
                if split is None:
                    continue
                name, sub = split
                raw = _rest_path(rest).replace("\\", "/").lstrip("/")
                if (
                    not raw
                    or re.search(r"[<>*?\[\]{}]", raw)
                    or "…" in raw
                    or re.search(r"X{2,}", raw)
                ):
                    continue
                full = posixpath.normpath(posixpath.join(name, sub, raw))
                if full not in covered:
                    problems.append(f"{rel}: `{{{key}}}{rest}` -> {full}")
    return problems
