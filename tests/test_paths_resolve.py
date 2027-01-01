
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
    # Skill text still names the pre-merge test files. Those checks now live in
    # test_script_contracts.py and test_paths_resolve.py; do not edit skill text.
    "tests/test_draw_flowchart_scripts.py",
    "tests/test_lab_paths.py",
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

    def _case_facility_alias_roots_exist(self) -> None:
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

    def _case_skeleton_covers_every_facility_cite(self) -> None:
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

    def _case_skeleton_entries_exist_on_lab_tree(self) -> None:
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
    def test_alias_gate_is_live_contract(self) -> None:
        for label, case in (
            ("test_facility_alias_roots_exist", self._case_facility_alias_roots_exist),
            ("test_skeleton_covers_every_facility_cite", self._case_skeleton_covers_every_facility_cite),
            ("test_skeleton_entries_exist_on_lab_tree", self._case_skeleton_entries_exist_on_lab_tree),
        ):
            with self.subTest(label):
                case()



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


# --- merged from test_lab_paths.py ---

"""Lab path aliases, fine-id board and raw-path hygiene.

Merged from: `test_lab_paths_and_mounts.py`, `test_no_raw_lab_paths.py`.
"""

from pathlib import Path
import ast
import re
import unittest
import yaml

from tests.support import (
    GATES,
    ONE,
    ROOT,
    expand_aliases,
    lab_aliases,
    raw_lab_aliases,
    rules_paths_file,
)

RULES_PATHS = rules_paths_file()
LAB_SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", "tests"}
RAW_RE = re.compile(r"[A-Za-z]:\\{1,2}(0Grok|0del|00db|00used|MyProjects\\+_Docs)\b")
LAB_HIST_LINE = re.compile(
    r"archived|historical|legacy|former|formerly|pruned|relocated|absorbed|retired|"
    r"勿建|do not recreate|归档|archive|archived|历史|historical|moved to",
    re.I,
)
LAB_ALLOW_FILES = {
    "VERSION.txt",
    "CHANGELOG.md",
    "NOTICE",
    "00_orchestrator/references/lab-paths.yaml",
}

class LabPaths(unittest.TestCase):
    def _case_aliases_file_and_required_keys(self) -> None:
        aliases = raw_lab_aliases()
        for key in (
            "lab_root",
            "github_root",
            "mem_root",
            "lib_root",
            "CODES",
            "doc_root",
            "SKILLS",
            "RULES",
            "RAW",
            "find_journal_submission",
        ):
            self.assertIn(key, aliases)
            self.assertTrue(str(aliases[key]).strip())

    def _case_local_disk_aliases_exist_when_on_lab_machine(self) -> None:
        aliases = lab_aliases()
        # Local disk aliases (drive-letter paths). Skip whole check if any D: root is missing.
        # RAW is required on the alias map.
        keys = (
            "lab_root",
            "DEL",
            "CODES",
            "doc_root",
            "find_journal_submission",
        )
        missing = []
        for key in keys:
            if key not in aliases:
                continue
            val = str(aliases[key])
            if len(val) >= 2 and val[1] == ":" and not Path(val).exists():
                missing.append(key)
        if missing:
            self.skipTest(f"lab paths absent ({', '.join(missing)}); skip off non-lab host")
        for key in keys:
            self.assertIn(key, aliases, f"paths.yaml missing alias {key}")
            val = str(aliases[key])
            p = Path(val)
            self.assertTrue(p.is_absolute(), f"{key} must be an absolute path, got {val!r}")
            self.assertTrue(p.exists(), f"{key} missing: {p}")
    def test_lab_paths_contract(self) -> None:
        for label, case in (
            ("test_aliases_file_and_required_keys", self._case_aliases_file_and_required_keys),
            ("test_local_disk_aliases_exist_when_on_lab_machine", self._case_local_disk_aliases_exist_when_on_lab_machine),
        ):
            with self.subTest(label):
                case()

class LicenseNotice(unittest.TestCase):
    def test_license_and_notice_exist(self) -> None:
        self.assertTrue((ROOT / "LICENSE").is_file())
        notice = (ROOT / "NOTICE").read_text(encoding="utf-8")
        self.assertIn("SlopMonster", notice)
        self.assertIn("Permission is hereby granted, free of charge, to any person obtaining a copy", notice)
        style = (ROOT / "00_orchestrator" / "references" / "style-tells.md").read_text(encoding="utf-8")
        self.assertIn("NOTICE", style)
        self.assertNotIn("Permission is hereby granted, free of charge, to any person obtaining a copy", style)
class SubmissionPrivacy(unittest.TestCase):
    def test_priors_not_in_git_data_folder(self) -> None:
        # A find-journal stub removed 2026-10-17; capability body is in-repo base/; priors stay out of git
        self.assertFalse((ROOT / "03_research" / "find-journal").exists())
        a_fj = ROOT / "03_research" / "base" / "find-journal"
        self.assertTrue((a_fj / "SKILL.md").is_file())
        # No submission priors inside A git tree (incl. in-repo base)
        for root in (ROOT, a_fj):
            for name in ("submission-prior.jsonl", "whitelist-submitted.csv"):
                hits = list(root.rglob(name)) if root.exists() else []
                self.assertEqual(hits, [], f"prior file must not be in git: {hits}")
class NoRawLabPaths(unittest.TestCase):
    def test_bodies_use_aliases(self) -> None:
        bad: list[str] = []
        for p in ROOT.rglob("*"):
            if not p.is_file() or p.suffix not in {".md", ".yaml", ".yml"}:
                continue
            if LAB_SKIP_DIRS & set(p.parts):
                continue
            rel = p.relative_to(ROOT).as_posix()
            if rel in LAB_ALLOW_FILES:
                continue
            for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                if LAB_HIST_LINE.search(line):
                    continue
                if RAW_RE.search(line):
                    bad.append(f"{rel}:{i}: {line.strip()[:100]}")
        self.assertEqual(
            bad,
            [],
            "raw lab drive paths in live bodies (use {doc_root} / {DEL} / {RAW} / "
            "{code_modules} / {SKILLS} / {lab_root}):\n" + "\n".join(bad[:40]),
        )


LAB_ALIAS_TOKEN = re.compile(r"\{([A-Za-z][A-Za-z0-9_]+)\}")


def _alias_tokens() -> dict[str, set[str]]:
    """alias -> files that cite it as `{alias}` (Rules + Skills trees)."""
    uses: dict[str, set[str]] = {}
    for base in (ROOT, RULES_PATHS.parent):
        for path in base.rglob("*"):
            if not path.is_file() or path.suffix.lower() not in {".md", ".yaml", ".yml", ".mmd", ".py"}:
                continue
            if LAB_SKIP_DIRS & set(path.parts):
                continue
            if path.name in {"lab-paths.yaml", "paths.yaml", "aliases.yaml"}:
                continue
            rel = f"{base.name}/{path.relative_to(base).as_posix()}"
            text = path.read_text(encoding="utf-8", errors="ignore")
            for token in LAB_ALIAS_TOKEN.findall(text):
                uses.setdefault(token, set()).add(rel)
    return uses


class AliasMapIsTight(unittest.TestCase):
    """Every alias is cited somewhere, and every path-shaped {token} is defined.

    A dead alias is a path nobody uses; a dangling one is a path that resolves to
    nothing at read time. Both were found in the 2026-10-27 deep QC.
    """

    PATH_PREFIXES = ("code_", "doc_", "find_journal_", "jcr", "lab_", "raw_", "del_", "rules_", "skills_", "github_", "mem_", "lib_")
    # Retired names may still appear in dated history lines (CHANGELOG.md).
    HISTORY_ONLY = {"code_06_review", "doc_xml", "code_md_bank"}

    def _case_no_dead_alias(self) -> None:
        aliases = expand_aliases()
        uses = _alias_tokens()
        dead = sorted(name for name in aliases if name not in uses)
        self.assertEqual(
            dead,
            [],
            "aliases declared but never cited (delete them or cite them):\n"
            + "\n".join(f"  {name}: {aliases[name]}" for name in dead),
        )

    def _case_no_dangling_alias(self) -> None:
        aliases = expand_aliases()
        uses = _alias_tokens()
        dangling = sorted(
            token
            for token in uses
            if token.lower().startswith(self.PATH_PREFIXES)
            and token not in aliases
            and token not in self.HISTORY_ONLY
        )
        self.assertEqual(
            dangling,
            [],
            "path-shaped {tokens} with no entry in RULES paths.yaml "
            "(cite an existing alias, or add the alias):\n"
            + "\n".join(f"  {{{t}}}: {sorted(uses[t])[:3]}" for t in dangling),
        )
    def test_alias_map_is_tight_contract(self) -> None:
        for label, case in (
            ("test_no_dead_alias", self._case_no_dead_alias),
            ("test_no_dangling_alias", self._case_no_dangling_alias),
        ):
            with self.subTest(label):
                case()



LAB_MODULES_VERSION = re.compile(r"v?(\d+\.\d+\.\d+)")
# Skill prose that states the live lab-module version. The SSOT is
# stats-analysis modules/__init__.py; these files may only repeat that number.
VERSION_PROSE = (
    "02_data-processing/SKILL.md",
    "02_data-processing/advanced/analysis/pipeline.md",
    "02_data-processing/advanced/analysis/methods.md",
)


class LabModulesVersionProse(unittest.TestCase):
    """Skill prose must state the version the library actually declares.

    2026-10-27: the prose said 4.3.0 while `modules/__init__.py` said 4.3.1 and
    `pyproject.toml` said 0.1.0. Rather than hard-code the offending numbers (which
    would need editing at every release), this reads the version out of the
    stats-analysis tree when it is present and compares.
    """

    STATS_INIT = ROOT.parent / "MY-CODES" / "modules" / "__init__.py"

    def _library_version(self) -> str | None:
        if not self.STATS_INIT.is_file():
            return None
        match = re.search(
            r'__version__\s*=\s*"([0-9]+\.[0-9]+\.[0-9]+)"',
            self.STATS_INIT.read_text(encoding="utf-8"),
        )
        return match.group(1) if match else None

    def _case_prose_states_one_version(self) -> None:
        seen: dict[str, list[str]] = {}
        for rel in VERSION_PROSE:
            text = (ROOT / rel).read_text(encoding="utf-8")
            for line_no, line in enumerate(text.splitlines(), 1):
                for match in LAB_MODULES_VERSION.finditer(line):
                    if "Lab pipeline" in line or "lab modules" in line.lower() or "modules v" in line:
                        seen.setdefault(match.group(1), []).append(f"{rel}:{line_no}")
        self.assertLessEqual(
            len(seen),
            1,
            "skill prose states more than one lab-module version:\n"
            + "\n".join(f"  {v}: {sites}" for v, sites in seen.items()),
        )

    def _case_prose_matches_library_when_repo_is_present(self) -> None:
        expected = self._library_version()
        if expected is None:
            self.skipTest("MY-CODES checkout not beside MY-SKILLS")
        for rel in VERSION_PROSE:
            for line_no, line in enumerate(
                (ROOT / rel).read_text(encoding="utf-8").splitlines(), 1
            ):
                for match in LAB_MODULES_VERSION.finditer(line):
                    if not (
                        "Lab pipeline" in line
                        or "lab modules" in line.lower()
                        or "modules v" in line
                    ):
                        continue
                    self.assertEqual(
                        match.group(1),
                        expected,
                        f"{rel}:{line_no} says {match.group(1)} but the library is {expected}",
                    )
    def test_lab_modules_version_prose_contract(self) -> None:
        for label, case in (
            ("test_prose_states_one_version", self._case_prose_states_one_version),
            ("test_prose_matches_library_when_repo_is_present", self._case_prose_matches_library_when_repo_is_present),
        ):
            with self.subTest(label):
                case()



PALETTE_MD = ROOT / "02_data-processing" / "base" / "plot-figures" / "references" / "lab-palettes.md"


class LabPalettesDrift(unittest.TestCase):
    """`references/lab-palettes.md` must mirror `style.py` `FIG_PALETTES`.

    2026-11-01 (t1560u) / 2026-11-06 (t1712u): the 20-set table was absorbed from
    former ``_library/figures/lab-palettes.md``; the numeric SSOT stays in MY-CODES, so the
    absorbed copy is allowed to repeat the hexes but never to disagree with them.
    """

    STYLE_PY = ROOT.parent / "MY-CODES" / "modules" / "config" / "style.py"

    def _palettes(self) -> dict:
        text = self.STYLE_PY.read_text(encoding="utf-8")
        head = "FIG_PALETTES = "
        start = text.index(head) + len(head)
        end = text.index("\n}\n", start) + 3
        return ast.literal_eval(text[start:end])

    def _table_rows(self) -> list[str]:
        return [
            line.rstrip()
            for line in PALETTE_MD.read_text(encoding="utf-8").splitlines()
            if line.startswith("| `")
        ]

    def test_table_mirrors_style_py(self) -> None:
        if not self.STYLE_PY.is_file():
            self.skipTest("MY-CODES checkout not beside MY-SKILLS")
        want: list[str] = []
        for key, preset in self._palettes().items():
            main = " ".join(f"`{hex_value}`" for hex_value in preset["main"])
            aux = " ".join(f"`{hex_value}`" for hex_value in preset["aux"])
            want.append(f"| `{key}` | {preset['label']} | {preset['tag']} | {main} | {aux} |")
        self.assertEqual(
            self._table_rows(),
            want,
            "lab-palettes.md drifted from style.py FIG_PALETTES (regenerate the table, do not hand-edit)",
        )


# --- merged from test_cross_repo_contract.py ---

"""E3: lightweight cross-repo contract (Rules / Skills / MY-CODES).

Runs inside MY-SKILLS pytest. Sibling checkouts (MY-RULES, MY-CODES beside
MY-SKILLS or via lab-paths aliases) are required by default. Set
MY_SKILLS_ALLOW_MISSING_SIBLINGS=1 for partial checkouts (CI without clones).
No new QC framework.
"""

import importlib.util
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

from tests.support import ONE, ROOT, lab_aliases

REGISTRY = ONE / "registry.yaml"

ALLOW_MISSING_SIBLINGS_ENV = "MY_SKILLS_ALLOW_MISSING_SIBLINGS"

REQUIRED_STATS_REL = (
    "modules",
    "modules/__init__.py",
    "modules/provenance.py",
    "modules/tests/test_public_path_policy.py",
    "pyproject.toml",
    "README.md",
)

RULES_SKILL_PATH_RE = re.compile(
    r"(?:\{SKILLS\}|MY-SKILLS)"
    r"[\\/]+"
    r"([A-Za-z0-9_.\\/-]+\.(?:md|yaml|yml|txt|mmd))",
)
RULES_SKILL_DIR_RE = re.compile(
    r"(?:\{SKILLS\}|MY-SKILLS)"
    r"[\\/]+"
    r"((?:00|02|03|05|06|07)_[a-z0-9-]+(?:[\\/][A-Za-z0-9_.\\/-]+)*)(?:[\\/])?",
)

VERSION_MARK_RE = re.compile(r"__version__\s*=\s*[\"']([^\"']+)[\"']")
SEAT_RE = re.compile(r"`((?:00|02|03|05|06|07)_[a-z0-9-]+)`")
RETIRED_STATS_PATH = re.compile(
    r"_code[\\/]+04-analysis[\\/]+stats-analysis",
    re.I,
)
RETIRED_FIGURES_PATH = re.compile(
    r"_code[\\/]+02-data-processing[\\/]+draw-flowchart",
    re.I,
)


def _allow_missing_siblings() -> bool:
    return os.environ.get(ALLOW_MISSING_SIBLINGS_ENV, "").strip().lower() in (
        "1",
        "true",
        "yes",
    )


def _sibling(name: str) -> Path | None:
    """Resolve MY-RULES / MY-CODES / MY-SKILLS checkout paths.

    Prefer the git sibling layout (../NAME beside this repo) so directory-style
    lab-paths aliases still resolve when drive-letter paths are off-host.
    """
    cand = ROOT.parent / name
    if cand.is_dir():
        return cand
    aliases = lab_aliases()
    key = {
        "MY-RULES": "RULES",
        "MY-CODES": "CODES",
        "MY-SKILLS": "SKILLS",
    }.get(name)
    if key and key in aliases:
        p = Path(str(aliases[key]))
        if p.is_dir():
            return p
    return None


def _require_sibling(case: unittest.TestCase, name: str) -> Path:
    path = _sibling(name)
    if path is not None:
        return path
    if _allow_missing_siblings():
        case.skipTest(
            f"{name} sibling absent (allowed by {ALLOW_MISSING_SIBLINGS_ENV})"
        )
    raise case.failureException(
        f"{name} sibling required for cross-repo contract "
        f"(clone beside MY-SKILLS or set {ALLOW_MISSING_SIBLINGS_ENV}=1 on partial checkout)"
    )


def _load_check_paths(rules: Path):
    path = rules / "check_paths.py"
    spec = importlib.util.spec_from_file_location("rules_check_paths", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class CrossRepoContract(unittest.TestCase):
    def _case_rules_skills_cited_paths_exist(self) -> None:
        """Rules docs that cite concrete Skills files / seats must resolve."""
        rules = _require_sibling(self, "MY-RULES")
        check_paths = _load_check_paths(rules)
        missing: list[str] = []
        for name in ("skills.md", "My rule.md", "README.md"):
            path = check_paths.resolve_rule(name, rules)
            if path is None or not path.is_file():
                missing.append(f"required Rules file missing: {name}")
                continue
            text = path.read_text(encoding="utf-8")
            for m in RULES_SKILL_PATH_RE.finditer(text):
                rel = m.group(1).replace("\\", "/")
                target = ROOT / rel
                if not target.exists():
                    missing.append(f"{name}: {rel}")
            for m in RULES_SKILL_DIR_RE.finditer(text):
                rel = m.group(1).replace("\\", "/").rstrip("/")
                target = ROOT / rel
                if not (target.is_dir() or target.is_file()):
                    missing.append(f"{name}: dir {rel}")
            if name in ("skills.md", "My rule.md"):
                for m in SEAT_RE.finditer(text):
                    seat = m.group(1)
                    if not (ROOT / seat).is_dir():
                        missing.append(f"{name}: seat {seat}")
        self.assertEqual(
            missing,
            [],
            "Rules->Skills broken cites:\n" + "\n".join(missing),
        )

    def _case_codes_layout_matches_my_codes(self) -> None:
        """lab-paths {CODES}/{code_modules} must match the MY-CODES layout."""
        aliases = lab_aliases()
        for key in ("CODES", "code_modules", "RULES"):
            self.assertIn(key, aliases)
        stats = _require_sibling(self, "MY-CODES")
        modules_alias = Path(str(aliases["code_modules"]))
        stats_alias = Path(str(aliases["CODES"]))
        for rel in REQUIRED_STATS_REL:
            self.assertTrue((stats / rel).exists(), f"CODES missing {rel}")
        self.assertEqual(
            modules_alias,
            stats_alias / "modules",
            "code_modules must be CODES/modules",
        )
        init = (stats / "modules" / "__init__.py").read_text(encoding="utf-8")
        m = VERSION_MARK_RE.search(init)
        self.assertIsNotNone(m, "modules/__init__.py missing __version__")
        pyproject = (stats / "pyproject.toml").read_text(encoding="utf-8")
        vm = re.search(r"(?m)^version\s*=\s*[\"']([^\"']+)[\"']", pyproject)
        self.assertIsNotNone(vm, "pyproject.toml missing version")
        self.assertEqual(m.group(1), vm.group(1))

    def _case_lab_mode_stats_provenance_public_path_contract(self) -> None:
        """N9: lab-paths + stats public-path / MODULES provenance stay aligned."""
        aliases = lab_aliases()
        # No live alias may still point at retired _code/04-analysis/stats-analysis.
        stale_alias = [
            f"{k}={v}"
            for k, v in aliases.items()
            if RETIRED_STATS_PATH.search(str(v))
        ]
        self.assertEqual(
            stale_alias,
            [],
            "lab-paths still points at retired stats path:\n" + "\n".join(stale_alias),
        )
        # No live alias may still point at retired _code/02-data-processing/draw-flowchart.
        stale_fig = [
            f"{k}={v}"
            for k, v in aliases.items()
            if RETIRED_FIGURES_PATH.search(str(v))
        ]
        self.assertEqual(
            stale_fig,
            [],
            "lab-paths still points at retired figures path:\n" + "\n".join(stale_fig),
        )
        fig = Path(str(aliases["code_figures"]))
        stats_alias = Path(str(aliases["CODES"]))
        self.assertEqual(
            fig,
            stats_alias / "tools" / "draw-flowchart",
            "code_figures must be MY-CODES tools/draw-flowchart (t1521u P3-A)",
        )
        codes = _require_sibling(self, "MY-CODES")
        self.assertTrue(
            (codes / "tools" / "draw-flowchart" / "draw_strobe_flow_expanded.py").is_file(),
            "code_figures/draw_strobe_flow_expanded.py missing",
        )
        self.assertFalse(
            (codes / "tools" / "draw-flowchart" / "draw_strobe_flow.py").is_file(),
            "retired code_figures/draw_strobe_flow.py is still present",
        )
        self.assertTrue(
            (codes / "modules" / "flowfigure" / "cli.py").is_file(),
            "modules/flowfigure/cli.py missing; default type A is drawn by python -m modules.flowfigure.cli",
        )
        stats = codes
        prov = (stats / "modules" / "provenance.py").read_text(encoding="utf-8")
        self.assertIn("RAD_MODULES_STRICT", prov)
        self.assertIn("def enforce", prov)
        self.assertIn("Public path policy", prov)
        policy = (
            stats / "modules" / "tests" / "test_public_path_policy.py"
        ).read_text(encoding="utf-8")
        self.assertIn("DEFAULT_GROK_ROOT", policy)
        self.assertIn("Lab topology SSOT remains {RULES}\\paths.yaml", policy)
        readme = (stats / "README.md").read_text(encoding="utf-8")
        self.assertIn("Public-path policy", readme)
        self.assertIn("{CODES}", readme)
        # Rules pointers must not contradict public stats path.
        rules = _require_sibling(self, "MY-RULES")
        check_paths = _load_check_paths(rules)
        for name in ("workspace-layout.md", "My rule.md", "skills.md", "README.md"):
            path = check_paths.resolve_rule(name, rules)
            self.assertIsNotNone(path, f"required Rules file missing: {name}")
            text = path.read_text(encoding="utf-8")
            for i, line in enumerate(text.splitlines(), 1):
                if not RETIRED_STATS_PATH.search(line):
                    continue
                if re.search(
                    r"retired|former|formerly|historical|legacy|archived|"
                    r"勿建|归档|历史|moved to|was\s",
                    line,
                    re.I,
                ):
                    continue
                self.fail(f"{name}:{i}: live retired stats path: {line.strip()[:120]}")

    def _case_rules_check_paths_fail_loud(self) -> None:
        """N8: check_paths must not false-green when skills or required MD missing."""
        rules = _require_sibling(self, "MY-RULES")
        cp = rules / "check_paths.py"
        self.assertTrue(cp.is_file())
        mod = _load_check_paths(rules)

        # Missing skills root -> non-zero (unless allow flag).
        env = {**os.environ, "SKILLS_ROOT": "", "MY_SKILLS": ""}
        # Point ROOT temporarily via subprocess with cwd=temp that has no sibling.
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            # Copy only check_paths into an empty fake rules root (no sibling skills).
            (tmp / "check_paths.py").write_text(cp.read_text(encoding="utf-8"), encoding="utf-8")
            # No required MD either - but missing skills should fail first.
            r = subprocess.run(
                [sys.executable, "-B", str(tmp / "check_paths.py"), "--check"],
                cwd=str(tmp),
                env={k: v for k, v in env.items() if k not in ("SKILLS_ROOT", "MY_SKILLS")},
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(
                r.returncode,
                0,
                f"missing skills must fail loud, got 0:\n{r.stdout}\n{r.stderr}",
            )
            r2 = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(tmp / "check_paths.py"),
                    "--check",
                    "--allow-missing-skills",
                ],
                cwd=str(tmp),
                env={k: v for k, v in env.items() if k not in ("SKILLS_ROOT", "MY_SKILLS")},
                capture_output=True,
                text=True,
            )
            self.assertEqual(r2.returncode, 0, r2.stdout + r2.stderr)

        # Required MD missing while skills present -> fail.
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            fake_rules = tmp / "MY-RULES"
            fake_skills = tmp / "MY-SKILLS"
            fake_rules.mkdir()
            fake_skills.mkdir()
            (fake_rules / "check_paths.py").write_text(
                cp.read_text(encoding="utf-8"), encoding="utf-8"
            )
            # Only README present; skills.md / My rule.md missing.
            (fake_rules / "README.md").write_text("# stub\n", encoding="utf-8")
            r3 = subprocess.run(
                [sys.executable, "-B", str(fake_rules / "check_paths.py"), "--check"],
                cwd=str(fake_rules),
                env={**os.environ, "SKILLS_ROOT": str(fake_skills)},
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(
                r3.returncode,
                0,
                f"missing required MD must fail loud:\n{r3.stdout}\n{r3.stderr}",
            )
            self.assertIn("required Rules file missing", r3.stdout + r3.stderr)

        # Real layout must pass (green means real pass).
        r4 = subprocess.run(
            [sys.executable, "-B", str(cp), "--check"],
            cwd=str(rules),
            env={**os.environ, "SKILLS_ROOT": str(ROOT)},
            capture_output=True,
            text=True,
        )
        self.assertEqual(
            r4.returncode,
            0,
            f"live Rules->Skills check must pass:\n{r4.stdout}\n{r4.stderr}",
        )

    def _case_rules_md_path_scan_coverage(self) -> None:
        """N14: Rules check_paths scans MD for stale path claims; green = real pass."""
        rules = _require_sibling(self, "MY-RULES")
        mod = _load_check_paths(rules)
        self.assertTrue(hasattr(mod, "check_stale_md_paths"))
        # Live tree should be clean.
        bad = mod.check_stale_md_paths()
        self.assertEqual(bad, [], "stale Rules MD paths:\n" + "\n".join(bad))
        # Inject a false-green guard: affirmative D:\\0Grok\\0del must be detected.
        sample = "落点 `D:\\0Grok\\0del\\_by-function` 即可。"
        hit = False
        for pat, _label, rule_kind in mod.STALE_RULES:
            if pat.search(sample) and not mod.stale_line_allowed(
                sample, pat, rule_kind
            ):
                hit = True
        self.assertTrue(hit, "stale scanner must catch affirmative D:\\0Grok\\0del")

    def _case_retired_ids_not_live_in_registry(self) -> None:
        """Retired ids must not appear as LIVE registry fine ids."""
        from tests.retired_ids import BANNED_UNALIASED_IDS, RETIRED_FINE_IDS
        retired = set(RETIRED_FINE_IDS) | set(BANNED_UNALIASED_IDS)
        reg = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
        live = {row["id"] for row in reg.get("fine_ids") or []}
        overlap = sorted(retired & live)
        self.assertEqual(overlap, [], f"retired ids still LIVE: {overlap}")

    def _case_sibling_absence_fails_unless_env_opt_in(self) -> None:
        """Partial checkout must not silently skip cross-repo contract tests."""
        if _sibling("MY-RULES") is not None:
            self.skipTest("MY-RULES present; default-fail guard not applicable here")
        prev = os.environ.get(ALLOW_MISSING_SIBLINGS_ENV)
        try:
            os.environ.pop(ALLOW_MISSING_SIBLINGS_ENV, None)
            with self.assertRaises(unittest.TestCase.failureException):
                _require_sibling(self, "MY-RULES")
            os.environ[ALLOW_MISSING_SIBLINGS_ENV] = "1"
            with self.assertRaises(unittest.SkipTest):
                _require_sibling(self, "MY-RULES")
        finally:
            if prev is None:
                os.environ.pop(ALLOW_MISSING_SIBLINGS_ENV, None)
            else:
                os.environ[ALLOW_MISSING_SIBLINGS_ENV] = prev


    def _case_require_resolved_fails_unless_env_opt_in(self) -> None:
        """A missing MY-CODES tool must redden the suite; skip only on explicit opt-in."""
        from tests import support

        prev = os.environ.get(support.ALLOW_MISSING_SIBLINGS_ENV)
        try:
            os.environ.pop(support.ALLOW_MISSING_SIBLINGS_ENV, None)
            with self.assertRaises(self.failureException):
                support.require_resolved(None, "probe tool")
            os.environ[support.ALLOW_MISSING_SIBLINGS_ENV] = "1"
            with self.assertRaises(unittest.SkipTest):
                support.require_resolved(None, "probe tool")
            self.assertEqual(support.require_resolved("ok", "probe tool"), "ok")
        finally:
            if prev is None:
                os.environ.pop(support.ALLOW_MISSING_SIBLINGS_ENV, None)
            else:
                os.environ[support.ALLOW_MISSING_SIBLINGS_ENV] = prev
    def test_cross_repo_contract_contract(self) -> None:
        for label, case in (
            ("test_rules_skills_cited_paths_exist", self._case_rules_skills_cited_paths_exist),
            ("test_codes_layout_matches_my_codes", self._case_codes_layout_matches_my_codes),
            ("test_lab_mode_stats_provenance_public_path_contract", self._case_lab_mode_stats_provenance_public_path_contract),
            ("test_rules_check_paths_fail_loud", self._case_rules_check_paths_fail_loud),
            ("test_rules_md_path_scan_coverage", self._case_rules_md_path_scan_coverage),
            ("test_retired_ids_not_live_in_registry", self._case_retired_ids_not_live_in_registry),
            ("test_sibling_absence_fails_unless_env_opt_in", self._case_sibling_absence_fails_unless_env_opt_in),
            ("test_require_resolved_fails_unless_env_opt_in", self._case_require_resolved_fails_unless_env_opt_in),
        ):
            with self.subTest(label):
                case()
