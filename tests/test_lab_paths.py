from __future__ import annotations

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
