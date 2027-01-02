"""Registry mirrors, fine-id paths, alias targets, and ledger freshness.

Merged from earlier registry contract modules + `test_ledger_assurance.py`.
"""
from __future__ import annotations

import re
import subprocess
import unittest
import yaml
from pathlib import Path

from tests.support import (
    GATES,
    ONE,
    ROOT,
    lab_aliases,
)

def registry() -> dict:
    return yaml.safe_load((ONE / "registry.yaml").read_text(encoding="utf-8"))
REG = yaml.safe_load((ONE / "registry.yaml").read_text(encoding="utf-8"))
def _base_name(path: str) -> str:
    return path.replace("\\", "/").rstrip("/").split("/")[-1]


CODE_FINE_IDS = {
    "clean-data",
    "db-library",
    "preprocess-imaging",
    "stats-analysis",
    "model-evaluation",
    "calc-sample-size",
    "radiomics",
    "plot-figures",
    "verify-refs",
    "track-changes",
    "fill-protocol",
    "lit-fulltext",
    "revise",
    "write-paper",
}
ALIAS_REF = re.compile(r"\{([A-Za-z0-9_]+)\}")


def _expand_alias(value: str) -> str:
    aliases = lab_aliases()
    return ALIAS_REF.sub(
        lambda m: aliases.get(m.group(1), m.group(0)), str(value)
    )

class RegistryMirrors(unittest.TestCase):
    def test_live_rows_are_in_repo_my_skills(self) -> None:
        """Live rows use in-repo my-skills; no second source id and no source-menu key."""
        reg = registry()
        bad = [m["id"] for m in reg["fine_ids"] if m.get("source") == "my-skills-base"]
        self.assertEqual(bad, [])
        self.assertNotIn("archived", reg)
        self.assertNotIn("default_source", reg)
        self.assertFalse((ONE / "sources" / "b-my-skills-base.yaml").exists())
        live_a = [m for m in reg["fine_ids"] if m.get("source") == "my-skills"]
        self.assertGreaterEqual(len(live_a), 20)
        self.assertEqual(len(live_a), len(reg["fine_ids"]))
class RegistryPaths(unittest.TestCase):
    def test_code_pointers_present_and_resolve(self) -> None:
        """The routed fine ids publish their real MY-CODES entry points."""
        with_code = {m["id"] for m in REG["fine_ids"] if m.get("code")}
        self.assertEqual(with_code, CODE_FINE_IDS)
        for fine_id in REG["fine_ids"]:
            for entry in fine_id.get("code") or []:
                target = Path(_expand_alias(entry))
                self.assertTrue(
                    target.exists(),
                    f"{fine_id['id']} code pointer missing: {target}",
                )


class SubDomainSplit(unittest.TestCase):
    """2026-12-11: 02 carries a preprocessing half and an analysis half.

    The split is a tag, not a second directory tree: ``advanced/`` is the
    personal/house-revision layer, so relocating analysis packs there would make
    one folder carry two meanings. The tag keeps the halves visible while the
    three-layer contract stays intact.
    """

    EXPECTED = {
        "preprocessing": {"clean-data", "db-library", "preprocess-imaging"},
        "analysis": {
            "stats-analysis",
            "calc-sample-size",
            "model-evaluation",
            "radiomics",
            "plot-figures",
                },
    }

    def _packs(self) -> list[dict]:
        return [m for m in REG["fine_ids"] if m.get("a_domain") == "02_data-processing"]

    def _case_each_02_fine_id_declares_one_sub_domain(self) -> None:
        got: dict[str, set[str]] = {}
        for m in self._packs():
            self.assertIn("sub_domain", m, f"{m['id']} missing sub_domain")
            got.setdefault(m["sub_domain"], set()).add(m["id"])
        self.assertEqual(got, self.EXPECTED, "02 sub_domain split drifted")

    def _case_sub_domain_vocabulary_is_closed(self) -> None:
        bad = [
            f"{m['id']} -> {m['sub_domain']}"
            for m in REG["fine_ids"]
            if m.get("sub_domain") and m["sub_domain"] not in {"preprocessing", "analysis"}
        ]
        self.assertEqual(bad, [], "unknown sub_domain value")

    def _case_every_02_fine_id_publishes_a_script(self) -> None:
        """A 02 pack whose capability has no MY-CODES entry point is prose-only drift."""
        missing = [m["id"] for m in self._packs() if not m.get("code")]
        self.assertEqual(missing, [], "02 fine id without a MY-CODES entry point")

    def _case_preprocessing_packs_do_not_point_at_validation_cli(self) -> None:
        """Missing-value / cleaning work is data processing, not model validation."""
        bad = [
            f"{m['id']} -> {entry}"
            for m in self._packs()
            if m.get("sub_domain") == "preprocessing"
            for entry in (m.get("code") or [])
            if "modules\\validation" in str(entry)
        ]
        self.assertEqual(bad, [], "preprocessing pack points at a validation CLI")

    def _case_fine_id_count_matches_meta(self) -> None:
        self.assertEqual(len(REG["fine_ids"]), REG["meta"]["fine_id_count_canonical"])

    def _case_fine_id_paths_exist(self) -> None:
        for fine_id in REG["fine_ids"]:
            self.assertTrue((ROOT / fine_id["path"]).is_dir(), fine_id["id"])

    def _case_dir_equals_fine_id(self) -> None:
        for fine_id in REG["fine_ids"]:
            self.assertEqual(
                _base_name(fine_id["path"]),
                fine_id["id"],
                f"{fine_id['id']} path must end with the fine id (no alias table)",
            )

    def _case_live_paths_are_unique(self) -> None:
        seen: dict[str, str] = {}
        for fine_id in REG["fine_ids"]:
            key = fine_id["path"].replace("\\", "/").rstrip("/")
            self.assertNotIn(
                key,
                seen,
                f"{fine_id['id']} shares {key} with {seen.get(key)}",
            )
            seen[key] = fine_id["id"]

    def _case_every_base_dir_is_registered(self) -> None:
        live = {_base_name(m["path"]) for m in REG["fine_ids"]}
        local = {p["id"] for p in REG.get("local_packs") or []}
        registered = {
            m["path"].replace("\\", "/").rstrip("/")
            for m in REG["fine_ids"]
        }
        registered |= {
            p["path"].replace("\\", "/").rstrip("/")
            for p in REG.get("local_packs") or []
        }
        frontmatter = re.compile(r"^---\s*\n(.*?)\n---\s*$", re.S | re.M)
        missing = []
        for domain in sorted(p for p in ROOT.glob("0[0-7]_*") if p.is_dir()):
            base = domain / "base"
            if not base.is_dir():
                continue
            for skill in sorted(base.rglob("SKILL.md")):
                pack = skill.parent
                rel = pack.relative_to(ROOT).as_posix()
                if rel in registered or pack.name in live | local:
                    continue
                text = skill.read_text(encoding="utf-8-sig", errors="ignore")
                match = frontmatter.search(text)
                data = (yaml.safe_load(match.group(1)) if match else None) or {}
                if isinstance(data, dict) and data.get("routable") is False:
                    continue
                missing.append(rel)
        self.assertEqual(missing, [], "unregistered base packs: " + ", ".join(missing))

    def _case_pack_frontmatter_name_matches_dir(self) -> None:
        pattern = re.compile(r"^---\s*\n(.*?)\n---\s*$", re.S | re.M)
        problems = []
        homes = []
        for domain in sorted(p for p in ROOT.glob("0[0-7]_*") if p.is_dir()):
            for folder_name in ("base", "qc"):
                folder = domain / folder_name
                if folder.is_dir():
                    homes.append(folder)
        for home in homes:
            for pack in sorted(p for p in home.iterdir() if p.is_dir()):
                for name in ("MODULE.md", "SKILL.md"):
                    doc = pack / name
                    if not doc.is_file():
                        continue
                    text = doc.read_text(encoding="utf-8-sig", errors="ignore")
                    match = pattern.search(text)
                    if not match:
                        problems.append(f"{doc.relative_to(ROOT).as_posix()}: no frontmatter")
                        continue
                    data = yaml.safe_load(match.group(1)) or {}
                    if data.get("routable") is False and not str(data.get("name", "")).strip():
                        continue
                    if str(data.get("name", "")).strip() != pack.name:
                        problems.append(
                            f"{doc.relative_to(ROOT).as_posix()}: name={data.get('name')!r} dir={pack.name!r}"
                        )
        self.assertEqual(problems, [], "frontmatter name drift:\n" + "\n".join(problems[:20]))

    def _case_local_pack_dir_matches_id(self) -> None:
        for pack in REG.get("local_packs") or []:
            self.assertEqual(_base_name(pack["path"]), pack["id"], pack["id"])
            self.assertTrue((ROOT / pack["path"]).is_dir(), pack["id"])
    def test_sub_domain_split_contract(self) -> None:
        for label, case in (
            ("test_each_02_fine_id_declares_one_sub_domain", self._case_each_02_fine_id_declares_one_sub_domain),
            ("test_sub_domain_vocabulary_is_closed", self._case_sub_domain_vocabulary_is_closed),
            ("test_every_02_fine_id_publishes_a_script", self._case_every_02_fine_id_publishes_a_script),
            ("test_preprocessing_packs_do_not_point_at_validation_cli", self._case_preprocessing_packs_do_not_point_at_validation_cli),
            ("test_fine_id_count_matches_meta", self._case_fine_id_count_matches_meta),
            ("test_fine_id_paths_exist", self._case_fine_id_paths_exist),
            ("test_dir_equals_fine_id", self._case_dir_equals_fine_id),
            ("test_live_paths_are_unique", self._case_live_paths_are_unique),
            ("test_every_base_dir_is_registered", self._case_every_base_dir_is_registered),
            ("test_pack_frontmatter_name_matches_dir", self._case_pack_frontmatter_name_matches_dir),
            ("test_local_pack_dir_matches_id", self._case_local_pack_dir_matches_id),
        ):
            with self.subTest(label):
                case()

class NoAliasTable(unittest.TestCase):
    def test_legacy_aliases_file_is_gone(self) -> None:
        self.assertFalse((ONE / "legacy_aliases.yaml").exists())
        self.assertFalse((ROOT / "INTEGRATION_MAP.md").exists())


class SeatBuckets(unittest.TestCase):
    """2026-10-25: coarse id = execution seat; a fine_id's bucket is its a_domain."""

    def _case_fine_ids_declare_no_coarse_field(self) -> None:
        offenders = [m["id"] for m in REG["fine_ids"] if "coarse" in m]
        self.assertEqual(
            offenders,
            [],
            "fine_ids must not carry a coarse field (bucket comes from a_domain):\n"
            + "\n".join(offenders),
        )

    def _case_seat_rows_are_the_five_seats(self) -> None:
        seats = [c["id"] for c in REG["coarse_ids"]]
        self.assertEqual(
            seats,
            [
                "02_data-processing",
                "03_research",
                "05_manuscript",
                "06_review",
                "07_response",
            ],
        )
        self.assertEqual(REG["meta"]["coarse_id_count"], len(seats))

    def _case_every_a_domain_is_a_seat(self) -> None:
        seats = {c["id"] for c in REG["coarse_ids"]}
        bad = [
            f"{m['id']} -> {m.get('a_domain')}"
            for m in REG["fine_ids"]
            if m.get("a_domain") not in seats
        ]
        self.assertEqual(bad, [], "a_domain outside the seats:\n" + "\n".join(bad))

    def _case_fine_id_owner_dir_matches_a_domain(self) -> None:
        for fine_id in REG["fine_ids"]:
            self.assertEqual(fine_id["path"].split("/")[0], fine_id["a_domain"], fine_id["id"])
    def test_seat_buckets_contract(self) -> None:
        for label, case in (
            ("test_fine_ids_declare_no_coarse_field", self._case_fine_ids_declare_no_coarse_field),
            ("test_seat_rows_are_the_five_seats", self._case_seat_rows_are_the_five_seats),
            ("test_every_a_domain_is_a_seat", self._case_every_a_domain_is_a_seat),
            ("test_fine_id_owner_dir_matches_a_domain", self._case_fine_id_owner_dir_matches_a_domain),
        ):
            with self.subTest(label):
                case()


# --- Changelog / version (replaces ledger freshness) ---
TICKET_RE = re.compile(r"\bt((?:\d{4}u|\d{8}[a-z]))\b")


def _registry() -> dict:
    return yaml.safe_load((ONE / "registry.yaml").read_text(encoding="utf-8")) or {}


class ChangelogAndVersion(unittest.TestCase):
    def _case_version_txt_is_one_line(self) -> None:
        text = (ROOT / "VERSION.txt").read_text(encoding="utf-8")
        lines = [ln for ln in text.splitlines() if ln.strip()]
        self.assertEqual(len(lines), 1, "VERSION.txt must be a single version line")
        self.assertRegex(lines[0].strip(), r"^\d+\.\d+(\.\d+)?$")
        self.assertNotIn("CHG-", text)

    def _case_registry_version_matches_version_txt(self) -> None:
        meta = _registry().get("meta") or {}
        ver = (ROOT / "VERSION.txt").read_text(encoding="utf-8").strip()
        self.assertEqual(str(meta.get("version") or "").strip(), ver)
        self.assertNotIn("change_id", meta)

    def _case_changelog_exists_newest_first(self) -> None:
        path = ROOT / "CHANGELOG.md"
        self.assertTrue(path.is_file())
        text = path.read_text(encoding="utf-8")
        self.assertIn("t2307u", text)
        dates = re.findall(r"^-\s+(20\d{2}-\d{2}-\d{2})", text, re.M)
        self.assertTrue(dates, "CHANGELOG.md has no dated entries")
        self.assertEqual(dates, sorted(dates, reverse=True), "CHANGELOG.md is not newest-first")

    def _git(self, args: list[str]) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["git", *args],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )

    def _case_head_commit_ticket_ids_reach_changelog(self) -> None:
        try:
            parents = self._git(["rev-list", "--parents", "-n", "1", "HEAD"])
        except (OSError, subprocess.SubprocessError):
            self.skipTest("git unavailable")
        if parents.returncode != 0:
            self.skipTest("git log unavailable")
        ids = parents.stdout.split()
        # ids[0] is HEAD; a merge commit has two or more parents.
        if len(ids) >= 3:
            try:
                merged = self._git(["log", "--format=%B", ids[2], "--not", ids[1]])
            except (OSError, subprocess.SubprocessError):
                self.skipTest("git unavailable")
            if merged.returncode != 0:
                self.skipTest("git log unavailable")
            message = merged.stdout
            missing_msg = (
                "no ticket id (tNNNNu or round tYYYYMMDDx) in the merged branch commits"
            )
        else:
            try:
                head = self._git(["log", "-1", "--format=%B"])
            except (OSError, subprocess.SubprocessError):
                self.skipTest("git unavailable")
            if head.returncode != 0:
                self.skipTest("git log unavailable")
            message = head.stdout
            missing_msg = "no ticket id (tNNNNu or round tYYYYMMDDx) in HEAD commit message"
        ticket_ids = sorted({m.group(1) for m in TICKET_RE.finditer(message)})
        self.assertTrue(ticket_ids, missing_msg)
        ledger = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        missing = [f"t{ticket}" for ticket in ticket_ids if f"t{ticket}" not in ledger]
        self.assertEqual(missing, [], "HEAD ticket ids missing from CHANGELOG.md: " + ", ".join(missing))
    def test_changelog_and_version_contract(self) -> None:
        for label, case in (
            ("test_version_txt_is_one_line", self._case_version_txt_is_one_line),
            ("test_registry_version_matches_version_txt", self._case_registry_version_matches_version_txt),
            ("test_changelog_exists_newest_first", self._case_changelog_exists_newest_first),
            ("test_head_commit_ticket_ids_reach_changelog", self._case_head_commit_ticket_ids_reach_changelog),
        ):
            with self.subTest(label):
                case()



class RetiredBodies(unittest.TestCase):
    """Non-routable bodies stay out of the fine-id routing table."""

    def test_retired_bodies_are_not_routable(self) -> None:
        from tests.retired_ids import RETIRED_BODIES, RETIRED_FINE_IDS
        live = {m["id"] for m in REG["fine_ids"]}
        for name, rel in RETIRED_BODIES.items():
            self.assertNotIn(name, live, f"{name} is both live and a retired body")
            self.assertNotIn(name, RETIRED_FINE_IDS, f"{name} must not be a retired fine-id alias")
            self.assertTrue((ROOT / str(rel)).is_dir(), f"{name} body path missing: {rel}")


# --- merged from test_doc_structure.py ---

"""Document layout: pack dirs, headers, registry state, one H1.

Merged from: `test_module_headers.py`, `test_docs_match_registry_state.py`, `test_qc_five_fixes.py`.
"""

from pathlib import Path
import re
import unittest
import yaml

from tests.support import (
    GATES,
    ONE,
    ROOT,
)

SKILL_DIRS = (
    "00_orchestrator",
    "02_data-processing",
    "03_research",
    "05_manuscript",
    "06_review",
    "07_response",
)
DOCS = ("README.md",)

class ModuleHeaderTests(unittest.TestCase):
    def _case_layout_core_and_archive(self):
        self.assertFalse((ROOT / "core").exists(), "core/ must be lifted to repo root")
        self.assertFalse((ROOT / "archive").exists(), "empty archive/ stub removed")
        root_dirs = {p.name for p in ROOT.iterdir() if p.is_dir()}
        for expected in SKILL_DIRS:
            self.assertIn(expected, root_dirs)
        self.assertNotIn("skill-harvest", root_dirs)
        self.assertNotIn("01_automation", root_dirs)
        self.assertNotIn("02_imaging", root_dirs)
        self.assertTrue((ROOT / "02_data-processing" / "advanced" / "extract.md").is_file())
        self.assertTrue((ROOT / "02_data-processing" / "advanced" / "coding.md").is_file())
        self.assertFalse((ROOT / "02_data-processing" / "advanced" / "coding-qc.md").is_file())
        self.assertFalse((ROOT / "02_data-processing" / "advanced" / "workspace.md").is_file())
        self.assertTrue((ROOT / "02_data-processing" / "qc" / "coding-qc.md").is_file())
        self.assertFalse((ROOT / "02_data-processing" / "fill-protocol" / "SKILL.md").is_file())
        # A stub removed 2026-10-17; body lives in B
        self.assertFalse((ROOT / "03_research" / "fill-protocol" / "SKILL.md").is_file())
        self.assertTrue((ROOT / "03_research" / "advanced" / "fill-protocol" / "README.md").is_file())
        self.assertFalse((ROOT / "03_research" / "base" / "clinical-translation").exists())
        self.assertTrue(
            (ROOT / "03_research" / "base" / "design-study" / "references" / "clinical-translation").is_dir()
        )
        self.assertTrue((ROOT / "00_orchestrator" / "SKILL.md").is_file())
        self.assertTrue((ROOT / "00_orchestrator" / "registry.yaml").is_file())
        for banned in ("markitdown", "tool-environment-setup", "imaging-omics-ml"):
            self.assertFalse(any(ROOT.rglob(banned)), banned)

    def _case_no_forbidden_a_directories(self):
        self.assertFalse((ROOT / "01_automation").exists())
        self.assertFalse((ROOT / "02_imaging").exists())
        self.assertFalse(any(p for p in ROOT.rglob("bundles") if ".git" not in p.parts), "A must not contain bundles/")
        self.assertFalse((ROOT / "05_manuscript" / "figure-engine").exists())
        fig = [p for p in (ROOT / "05_manuscript").rglob("*figure-engine*") if ".git" not in p.parts]
        self.assertEqual(fig, [])
        self.assertFalse((ROOT / "skill-harvest" / "evolution" / "proposals").exists())
        self.assertFalse((ROOT / "05_manuscript" / "writing-generic").exists())
        self.assertFalse((ROOT / "05_manuscript" / "de-ai").exists())
        self.assertFalse((ROOT / "06_review" / "review-generic").exists())
        # 04_analysis folder-gone: guarded in test_retirements.NoRetiredSeat04

    def _case_core_max_five_path_parts(self):
        """skill / category-or-pack / (scripts|references|advanced) / optional-leaf / file — max five parts."""
        violations = []
        for skill in SKILL_DIRS:
            base = ROOT / skill
            for p in base.rglob("*"):
                if not p.is_file():
                    continue
                if "__pycache__" in p.parts or ".git" in p.parts:
                    continue
                rel = p.relative_to(ROOT)
                # Annual journal datasets lived under A find-journal/data; stub removed — pools in `{doc_root}` / B
                parts = rel.parts
                data_year_ok = (
                    len(parts) == 5
                    and parts[0] == "03_research"
                    and parts[1] == "find-journal"
                    and parts[2] == "data"
                    and parts[3].isdigit()
                    and len(parts[3]) == 4
                )
                # 2026-10-17: domain bodies under NN_slug/base/ may nest deeper than five parts.
                base_pilot_ok = len(parts) >= 2 and parts[1] == "base"
                if len(rel.parts) > 5 and not data_year_ok and not base_pilot_ok:
                    violations.append((len(rel.parts), str(rel)))
        self.assertEqual(violations, [], msg=str(violations))

    def _case_registry_is_in_repo_index(self):
        text = (ROOT / "00_orchestrator" / "registry.yaml").read_text(encoding="utf-8")
        self.assertNotIn("default_source:", text)
        self.assertIn("source: my-skills", text)
        self.assertIn("notify-then-research-confirm", text)
        self.assertIn("session_fine_id_pick: ask-each-run", text)
        self.assertIn("session_pick_unit: fine_id", text)
        self.assertIn("write-paper", text)
        self.assertNotIn("id: humanize", text)  # absorbed retired -> advanced De-AI
        self.assertNotIn("05_manuscript/advanced/ (De-AI; absorbed retired humanize)/", text)
        self.assertNotIn("id: draw-flowchart", text)
        self.assertNotIn("04-explainability", text)
        self.assertNotIn("05-de-ai", text)
        self.assertNotIn("Imbad0202/academic-research-skills", text)
        self.assertNotIn("role: default-candidate", text)
        self.assertNotIn("fine_ids: []", text)
        self.assertNotIn("\narchived:\n", text)
        self.assertFalse((ROOT / "00_orchestrator" / "_history").exists())
        self.assertFalse((ROOT / "00_orchestrator" / "fine_ids").exists())
        self.assertFalse((ROOT / "00_orchestrator" / "references" / "MIGRATION_v3_to_v4.md").exists())

    def _case_fine_ids_board(self):
        """00 keeps registry/index/workflows — no fine_id-package board under fine_ids/."""
        d = ROOT / "00_orchestrator"
        refs = d / "references"
        skill = (d / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("name: medical-research-orchestrator", skill)
        self.assertIn("my-skills", skill)
        self.assertIn("NN_slug/base", skill)
        self.assertIn("routing index", skill.lower())
        self.assertNotIn("`fine_ids/`", skill)
        # 2026-10-25: the 01 index seat merged here; registry / workflows live under 00.
        self.assertTrue((d / "registry.yaml").is_file())
        self.assertFalse((d / "legacy_aliases.yaml").exists())
        self.assertTrue((d / "workflows" / "README.md").is_file())
        self.assertTrue((ROOT / "CHANGELOG.md").is_file())
        # 01_skill-integration folder-gone: guarded in retirements / repo_hygiene
        self.assertFalse((d / "fine_ids").exists())
        self.assertFalse((d / "sources").exists())
        self.assertFalse((d / "fine_ids" / "MIGRATION_v3_to_v4.md").exists())
        # No separate capability-pack source yaml; bodies in-repo under NN_slug/base/.
        self.assertFalse((d / "sources" / "b-my-skills-base.yaml").exists())
        self.assertFalse((refs / "presets").exists())
        self.assertFalse((d / "MOUNTED_SKILLS.md").exists())


    def _case_b_fine_id_paths_unique(self):
        import yaml
        reg = yaml.safe_load(
            (ROOT / "00_orchestrator" / "registry.yaml").read_text(encoding="utf-8")
        )
        a_paths = []
        b_paths = []
        for m in reg.get("fine_ids") or []:
            if m.get("path_shared"):
                continue
            path = m.get("path")
            if not path:
                continue
            if m.get("source") == "my-skills-base":
                b_paths.append(path)
            elif m.get("source") == "my-skills":
                a_paths.append(path)
        # Domains 02-07 in-repo: no my-skills-base primary paths.
        self.assertEqual(b_paths, [], msg=str(b_paths))
        self.assertEqual(len(a_paths), len(set(a_paths)), msg=str(a_paths))
        self.assertGreaterEqual(len(a_paths), 20)
        self.assertIn("02_data-processing/base/plot-figures/", a_paths)
        self.assertIn("03_research/base/design-study/", a_paths)
        self.assertIn("02_data-processing/base/clean-data/", a_paths)
        self.assertIn("02_data-processing/base/stats-analysis/", a_paths)
        self.assertIn("05_manuscript/base/write-paper/", a_paths)
        self.assertIn("06_review/base/self-review/", a_paths)
        self.assertIn("07_response/base/revise/", a_paths)
        self.assertNotIn("04-analysis/figure-engine/", a_paths)
        self.assertNotIn("02-data-processing/tables/", a_paths)
        self.assertNotIn("03-research/literature/", a_paths)

    def _case_advanced_radiology_stats_stays_in_a(self):
        rs = ROOT / "02_data-processing" / "advanced" / "analysis"
        self.assertTrue((rs / "module-notes.md").is_file())  # MODULE.md → module-notes.md
        self.assertTrue((rs / "methods.md").is_file())  # lab stats deltas; generic knowledge in base/*/references/
        self.assertTrue((rs / "pipeline.md").is_file())
        self.assertGreaterEqual(len(list(rs.glob("*.md"))), 8)

    def _case_no_legacy_manuscript_paths(self):
        skip_names = {
            "INTEGRATION_MAP.md",
            "INTEGRATION_MAP.archive.md",
            "MOUNTED_SKILLS.md",
            "VERSION.txt",
            "CHANGELOG.md",
        }
        for p in ROOT.rglob("*.md"):
            if "__pycache__" in p.parts or ".git" in p.parts:
                continue
            if "history" in p.parts:
                # Third-party pack bytes / monthly INTEGRATION_MAP archives.
                # Historical CHG text may mention retired path fragments.
                continue
            if p.name in skip_names:
                continue
            text = p.read_text(encoding="utf-8")
            self.assertNotIn("04_writing", text)
            self.assertNotIn("bundles/matplotlib", text)
            self.assertNotIn("01_research", text, p.as_posix())
            self.assertNotIn("02_analysis", text, p.as_posix())
            self.assertNotIn("03_imaging", text, p.as_posix())
            self.assertNotIn("04_manuscript", text, p.as_posix())
            self.assertNotIn("05_automation", text, p.as_posix())
            self.assertNotIn("01_automation", text, p.as_posix())
            self.assertNotIn("02_imaging", text, p.as_posix())
    def test_module_header_tests_contract(self) -> None:
        for label, case in (
            ("test_layout_core_and_archive", self._case_layout_core_and_archive),
            ("test_no_forbidden_a_directories", self._case_no_forbidden_a_directories),
            ("test_core_max_five_path_parts", self._case_core_max_five_path_parts),
            ("test_registry_is_in_repo_index", self._case_registry_is_in_repo_index),
            ("test_fine_ids_board", self._case_fine_ids_board),
            ("test_b_fine_id_paths_unique", self._case_b_fine_id_paths_unique),
            ("test_advanced_radiology_stats_stays_in_a", self._case_advanced_radiology_stats_stays_in_a),
            ("test_no_legacy_manuscript_paths", self._case_no_legacy_manuscript_paths),
        ):
            with self.subTest(label):
                case()

class DocsMatchRegistry(unittest.TestCase):
    def setUp(self) -> None:
        reg = yaml.safe_load((ONE / "registry.yaml").read_text(encoding="utf-8")) or {}
        self.fine_ids = [m for m in (reg.get("fine_ids") or []) if isinstance(m, dict)]
        self.proposed = [m for m in self.fine_ids if m.get("status") == "PROPOSED"]

    def test_no_stale_proposed_claim(self) -> None:
        if self.proposed:
            self.skipTest("registry currently has PROPOSED rows")
        for name in DOCS:
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertNotRegex(
                text,
                r"PROPOSED\s*/\s*LIVE",
                f"{name} still claims non-default ids are mixed PROPOSED/LIVE "
                "while the registry has no PROPOSED row",
            )

class FiveFixes(unittest.TestCase):
    def test_reseived_study_folder_alias_parses_as_reviewing(self) -> None:
        state = yaml.safe_load(
            (ROOT / "00_orchestrator" / "templates" / "project-state.yaml").read_text(encoding="utf-8")
        )
        aliases = state["study_folder_stage_aliases"]
        self.assertEqual(aliases["preparing"], "drafting")
        self.assertEqual(aliases["polishing"], "pre-submit")
        self.assertEqual(aliases["submitting"], "reviewing")
        self.assertEqual(aliases["reseived"], "reviewing")  # accepted retired; read as reviewing
        self.assertEqual(aliases.get("received"), "reviewing")
        self.assertNotIn("reseived", (state.get("pipeline") or {}).get("stage", ""))
        self.assertNotIn("preparing", (state.get("pipeline") or {}).get("stage", ""))


QC_DIRS = (
    "00_orchestrator/qc",
    "02_data-processing/qc",
    "03_research/qc",
    "05_manuscript/qc",
    "06_review/qc",
    "07_response/qc",
)
ROUTE = ROOT / "03_research" / "route.md"
ADVANCED = ROOT / "03_research" / "advanced"
FENCE_LINE = re.compile(r"^\s*(```|~~~)")
H1_LINE = re.compile(r"^# [^#]")


def h1_lines(path: Path) -> list[tuple[int, str]]:
    """Level-1 headings, ignoring frontmatter, fenced code and indented lines."""
    lines = path.read_text(encoding="utf-8-sig", errors="ignore").splitlines()
    start, in_fence = 0, False
    if lines and lines[0].strip() == "---":
        for idx in range(1, len(lines)):
            if lines[idx].strip() == "---":
                start = idx + 1
                break
    found: list[tuple[int, str]] = []
    for idx in range(start, len(lines)):
        line = lines[idx]
        if FENCE_LINE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence and H1_LINE.match(line):
            found.append((idx + 1, line.strip()))
    return found


class SingleHeading(unittest.TestCase):
    def test_every_markdown_file_has_exactly_one_h1(self) -> None:
        problems: list[str] = []
        for path in sorted(ROOT.rglob("*.md")):
            if set(path.parts) & {".git", "__pycache__", ".pytest_cache", "fixtures"}:
                continue
            found = h1_lines(path)
            if len(found) != 1:
                rel = path.relative_to(ROOT).as_posix()
                detail = "; ".join(f"L{no}:{text[:50]}" for no, text in found) or "no H1"
                problems.append(f"{rel}: H1={len(found)} :: {detail}")
        self.assertEqual(
            problems, [],
            "one H1 per file (demote sections, drop frontmatter residue):\n"
            + "\n".join(problems[:30]),
        )


class IndexCompleteness(unittest.TestCase):
    def _case_qc_readme_lists_every_standard(self) -> None:
        problems: list[str] = []
        for rel in QC_DIRS:
            folder = ROOT / rel
            if not folder.is_dir():
                continue
            readme = folder / "README.md"
            if not readme.is_file():
                problems.append(f"{rel}: no README.md")
                continue
            text = readme.read_text(encoding="utf-8")
            for path in sorted(folder.glob("*.md")):
                if path.name != "README.md" and path.name not in text:
                    problems.append(f"{rel}: {path.name} missing from README.md")
            for name in re.findall(r"`([a-z0-9._-]+\.md)`", text):
                if name != "README.md" and not (folder / name).is_file():
                    problems.append(f"{rel}: README.md points at absent {name}")
        self.assertEqual(problems, [], "qc README ↔ folder drift:\n" + "\n".join(problems[:30]))

    def _case_route_lists_every_advanced_page(self) -> None:
        text = ROUTE.read_text(encoding="utf-8")
        missing = [
            path.name for path in sorted(ADVANCED.glob("*.md"))
            if path.name not in {"route.md"} and path.name not in text
        ]
        self.assertEqual(
            missing, [],
            "03_research/advanced pages absent from route.md: " + ", ".join(missing),
        )
    def test_index_completeness_contract(self) -> None:
        for label, case in (
            ("test_qc_readme_lists_every_standard", self._case_qc_readme_lists_every_standard),
            ("test_route_lists_every_advanced_page", self._case_route_lists_every_advanced_page),
        ):
            with self.subTest(label):
                case()
