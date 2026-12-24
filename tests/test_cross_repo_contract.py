"""E3: lightweight cross-repo contract (Rules / Skills / MY-CODES).

Runs inside MY-SKILLS pytest. Sibling checkouts (MY-RULES, MY-CODES beside
MY-SKILLS or via lab-paths aliases) are required by default. Set
MY_SKILLS_ALLOW_MISSING_SIBLINGS=1 for partial checkouts (CI without clones).
No new QC framework.
"""
from __future__ import annotations

import importlib.util
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

from tests.support import ONE, ROOT, lab_aliases, rules_paths_file

LAB_PATHS = rules_paths_file()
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
    def test_rules_skills_cited_paths_exist(self) -> None:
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

    def test_codes_layout_matches_my_codes(self) -> None:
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

    def test_lab_mode_stats_provenance_public_path_contract(self) -> None:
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

    def test_rules_check_paths_fail_loud(self) -> None:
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

    def test_rules_md_path_scan_coverage(self) -> None:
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

    def test_retired_ids_not_live_in_registry(self) -> None:
        """Retired ids must not appear as LIVE registry fine ids."""
        from tests.retired_ids import BANNED_UNALIASED_IDS, RETIRED_FINE_IDS
        retired = set(RETIRED_FINE_IDS) | set(BANNED_UNALIASED_IDS)
        reg = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
        live = {row["id"] for row in reg.get("fine_ids") or []}
        overlap = sorted(retired & live)
        self.assertEqual(overlap, [], f"retired ids still LIVE: {overlap}")

    def test_skills_version_marker_present(self) -> None:
        ver = ROOT / "VERSION.txt"
        self.assertTrue(ver.is_file())
        text = ver.read_text(encoding="utf-8").strip()
        self.assertTrue(text, "VERSION.txt empty")
        lines = [ln for ln in text.splitlines() if ln.strip()]
        self.assertEqual(len(lines), 1, "VERSION.txt must be a single version line")
        self.assertRegex(lines[0].strip(), r"^\d+\.\d+")

    def test_sibling_absence_fails_unless_env_opt_in(self) -> None:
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


    def test_require_resolved_fails_unless_env_opt_in(self) -> None:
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


if __name__ == "__main__":
    unittest.main()
