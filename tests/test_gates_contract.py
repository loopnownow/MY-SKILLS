"""Gate table, mmd map, verdict vocabulary, and state-template contract.

Merged from: `test_gate_table_parity.py`, `test_gate_mmd_map.py`, `test_verdict_vocabulary.py`, `test_state_template.py`.
Also hosts Deep-QC P1 Mermaid / viz seat guards.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

import yaml

from tests.support import (
    codes_root,
    GATES,
    ONE,
    ROOT,
    require_resolved,
)

ZERO = ROOT / "00_orchestrator" / "SKILL.md"
SEVEN = ROOT / "07_response" / "SKILL.md"
ROW = re.compile(r"^\|\s*\**\s*(G0|G-[A-Z0-9]+(?:-[A-Z0-9]+)*)\s*\**\s*\|")
def gate_rows(text: str) -> set[str]:
    ids = set()
    for line in text.splitlines():
        m = ROW.match(line)
        if m:
            ids.add(m.group(1))
    return ids
MMD = ROOT / "00_orchestrator" / "runtime-flow.mmd"
STATE = ROOT / "00_orchestrator" / "templates" / "project-state.yaml"
HANDOFF = ROOT / "00_orchestrator" / "templates" / "handoff.yaml"
GATE_IDS = ("G0", "G-PHI", "G-FACT", "G-LIT", "G-CODE", "G-STATS", "G-05", "G-06", "G-07")
def gate_ids_from_gates_md(text: str) -> set[str]:
    found = set()
    for line in text.splitlines():
        m = re.match(r"\|\s*(G0|G-[A-Z0-9]+)\s*\|", line)
        if m:
            found.add(m.group(1))
    return found
def tokens_from_mmd(text: str) -> set[str]:
    """Normalize mmd gate labels to G-* / G0 ids."""
    text = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("%%"))
    tokens: set[str] = set()
    for m in re.finditer(r"Gate\s*·\s*(\d+|[A-Z]+)", text):
        tokens.add(f"G-{m.group(1)}")
    for m in re.finditer(r"\{\{(G0|G-[A-Z0-9]+)", text):
        tokens.add(m.group(1))
    # Plain mentions in node text / comments for HARD/QUALITY gates that are not {{ }}.
    for gid in GATE_IDS:
        if gid == "G0":
            if re.search(r"\bG0\b", text):
                tokens.add("G0")
        elif gid in text:
            tokens.add(gid)
    return tokens
BAD = re.compile(r"N/A|(?<![A-Za-z])n/a|(?i:not applicable)|(?<![A-Za-z])SKIP(?![A-Za-z])")
EXEMPT_LINE = (
    re.compile(r"#N/A"),        # Excel error code in a vendored pack
    re.compile(r"SKIP_[A-Z]"),  # configuration token, not a verdict
)
EXEMPT_PAIRS = (
    # Quoted manuscript sentence showing correct English usage.
    ("05_manuscript/advanced/Aitor-format.md", "were not applicable"),
)

class GateTableParity(unittest.TestCase):
    def _case_every_registry_gate_is_in_the_route_table(self) -> None:
        registry = gate_rows(GATES.read_text(encoding="utf-8"))
        table = gate_rows(ZERO.read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(registry), 8, registry)
        self.assertEqual(
            sorted(registry - table),
            [],
            "gates.md gates missing from 00/SKILL.md route table",
        )

    def _case_route_table_has_no_unregistered_gate(self) -> None:
        registry = gate_rows(GATES.read_text(encoding="utf-8"))
        table = gate_rows(ZERO.read_text(encoding="utf-8"))
        self.assertEqual(
            sorted(table - registry),
            [],
            "00/SKILL.md table names a gate that gates.md does not define",
        )

    def _case_g07_is_named_by_the_response_skill(self) -> None:
        text = SEVEN.read_text(encoding="utf-8")
        self.assertIn("G-07", text)
        self.assertIn("gates.md", text)
    def test_gate_table_parity_contract(self) -> None:
        for label, case in (
            ("test_every_registry_gate_is_in_the_route_table", self._case_every_registry_gate_is_in_the_route_table),
            ("test_route_table_has_no_unregistered_gate", self._case_route_table_has_no_unregistered_gate),
            ("test_g07_is_named_by_the_response_skill", self._case_g07_is_named_by_the_response_skill),
        ):
            with self.subTest(label):
                case()

class GateMmdMap(unittest.TestCase):
    def _case_gates_md_lists_expected_ids(self) -> None:
        text = GATES.read_text(encoding="utf-8")
        found = gate_ids_from_gates_md(text)
        for gid in GATE_IDS:
            self.assertIn(gid, found, f"gates.md missing table row for {gid}")

    def _case_mmd_covers_every_gate_id(self) -> None:
        mmd = MMD.read_text(encoding="utf-8")
        tokens = tokens_from_mmd(mmd)
        missing = [gid for gid in GATE_IDS if gid not in tokens]
        self.assertEqual(missing, [], f"runtime-flow.mmd missing gate tokens: {missing}")

    def _case_mmd_uses_gate_ids_directly(self) -> None:
        mmd = MMD.read_text(encoding="utf-8")
        for token in ("{{G-05}}", "{{G-06}}", "{{G-07}}", "{{G-STATS}}", "G-LIT"):
            self.assertIn(token, mmd, token)
        self.assertNotIn("Gate · NN", mmd)
        self.assertNotIn("G-CIT", mmd)
        md = (ROOT / "00_orchestrator" / "runtime-flow.md").read_text(encoding="utf-8")
        self.assertNotIn("Gate · NN", md)
        self.assertIn("use gate ids directly", md)

    def _case_mmd_has_plan_n_nodes_style_lint_and_defect_budget(self) -> None:
        mmd = MMD.read_text(encoding="utf-8")
        for token in (
            "grilling",
            "Plan card",
            "flowchart approval",
            "N2 · G-PHI",
            "N3 WRITE",
            "N4 PREVIEW",
            "style-lint",
            "G-CODE",
            "defects[].rounds",
        ):
            self.assertIn(token, mmd, token)
    def test_gate_mmd_map_contract(self) -> None:
        for label, case in (
            ("test_gates_md_lists_expected_ids", self._case_gates_md_lists_expected_ids),
            ("test_mmd_covers_every_gate_id", self._case_mmd_covers_every_gate_id),
            ("test_mmd_uses_gate_ids_directly", self._case_mmd_uses_gate_ids_directly),
            ("test_mmd_has_plan_n_nodes_style_lint_and_defect_budget", self._case_mmd_has_plan_n_nodes_style_lint_and_defect_budget),
        ):
            with self.subTest(label):
                case()

class VerdictVocabulary(unittest.TestCase):
    def test_no_variant_verdict_tokens(self) -> None:
        violations: list[str] = []
        for path in ROOT.rglob("*.md"):
            if any(part in {".git", "__pycache__", ".pytest_cache"} for part in path.parts):
                continue
            rel = path.relative_to(ROOT).as_posix()
            if rel.startswith("tests/"):
                continue
            for i, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
                if not BAD.search(line):
                    continue
                if any(rx.search(line) for rx in EXEMPT_LINE):
                    continue
                if any(rel == f and snippet in line for f, snippet in EXEMPT_PAIRS):
                    continue
                violations.append(f"{rel}:{i}: {line.strip()[:110]}")
        self.assertEqual(
            violations,
            [],
            "use NOT_APPLICABLE (assurance-verdicts.md):\n" + "\n".join(violations[:40]),
        )


class MermaidGraphIntegrity(unittest.TestCase):
    """Deep-QC P1: every referenced mmd node is defined; FineId pick reaches G0."""

    EDGE = re.compile(
        r"(?P<src>[A-Za-z][\w]*)\s*(?:-->|-.->|===|==>)"
        r"\s*(?:\|[^|]*\|\s*)?(?P<dst>[A-Za-z][\w]*)"
    )
    FAN_SRC = re.compile(
        r"(?P<srcs>[A-Za-z][\w]*(?:\s*&\s*[A-Za-z][\w]*)+)"
        r"\s*(?:-->|-.->)\s*(?:\|[^|]*\|\s*)?(?P<dst>[A-Za-z][\w]*)"
    )
    NODE_DEF = re.compile(r"\b([A-Za-z][\w]*)\s*(?:\[|\(\(|\(|\{\{|\{)")

    def _body_lines(self, text: str) -> list[str]:
        return [l for l in text.splitlines() if l.strip() and not l.lstrip().startswith("%%")]

    def _defined_ids(self, text: str) -> set[str]:
        ids: set[str] = set()
        for line in self._body_lines(text):
            for m in self.NODE_DEF.finditer(line):
                ids.add(m.group(1))
        return ids

    def _referenced_ids(self, text: str) -> set[str]:
        refs: set[str] = set()
        for line in self._body_lines(text):
            for m in self.EDGE.finditer(line):
                refs.add(m.group("src"))
                refs.add(m.group("dst"))
            for m in self.FAN_SRC.finditer(line):
                for src in re.findall(r"[A-Za-z][\w]*", m.group("srcs")):
                    refs.add(src)
                refs.add(m.group("dst"))
        return refs

    def _case_referenced_nodes_are_defined(self) -> None:
        text = MMD.read_text(encoding="utf-8")
        defined = self._defined_ids(text)
        referenced = self._referenced_ids(text)
        missing = sorted(referenced - defined)
        self.assertEqual(
            missing,
            [],
            "runtime-flow.mmd references undefined nodes (Deep-QC P1):\n" + "\n".join(missing),
        )

    def _case_no_retired_seat_01_node_id(self) -> None:
        body = "\n".join(self._body_lines(MMD.read_text(encoding="utf-8")))
        self.assertNotRegex(
            body,
            r"\bS01\b",
            "S01 looks like retired seat 01; use SFineId (or another non-01 id)",
        )

    def _case_fineid_pick_reaches_g0(self) -> None:
        body = "\n".join(self._body_lines(MMD.read_text(encoding="utf-8")))
        self.assertIn("SFineId", body)
        self.assertRegex(
            body,
            r"SFineId\s*-->\s*GA0",
            "FineId pick path must reach G0 (SFineId --> GA0); no SFineId dead-end",
        )
        self.assertIn("GA0{{G0}}", body)
    def test_mermaid_graph_integrity_contract(self) -> None:
        for label, case in (
            ("test_referenced_nodes_are_defined", self._case_referenced_nodes_are_defined),
            ("test_no_retired_seat_01_node_id", self._case_no_retired_seat_01_node_id),
            ("test_fineid_pick_reaches_g0", self._case_fineid_pick_reaches_g0),
        ):
            with self.subTest(label):
                case()



class RetiredSeatsBanInActiveViz(unittest.TestCase):
    """P1-02: active viz docs must not present 01/04 as current architecture nodes."""

    VIZ = (
        ROOT
        / "02_data-processing"
        / "advanced"
        / "visualization"
        / "visualization-architecture.md"
    )
    RETIRED_CURRENT = (
        re.compile(r"01[ _]skill-integration", re.I),
        re.compile(r"(?<![A-Za-z0-9-])01 registry\b"),
        re.compile(r"\b04_analysis\b"),
        re.compile(r"(?<![A-Za-z0-9-])01 fine-id registry"),
    )

    def test_visualization_architecture_uses_current_seats(self) -> None:
        text = self.VIZ.read_text(encoding="utf-8")
        bad = []
        for rx in self.RETIRED_CURRENT:
            for m in rx.finditer(text):
                line_start = text.rfind("\n", 0, m.start()) + 1
                line_end = text.find("\n", m.start())
                if line_end < 0:
                    line_end = len(text)
                line = text[line_start:line_end]
                if re.search(r"former|retired|historical|absorbed|was ", line, re.I):
                    continue
                bad.append(line.strip()[:140])
        self.assertEqual(
            bad,
            [],
            "retired seats spoken as current in viz architecture:\n" + "\n".join(bad),
        )
        self.assertIn("00 Control / QC / Registry", text)
        self.assertIn("02 Data", text)
        self.assertIn("07 Response", text)
        self.assertNotIn("01 skill-integration", text)


class StateTemplate(unittest.TestCase):
    """Merged from test_state_template.py."""

    STATE = ROOT / "00_orchestrator" / "templates" / "project-state.yaml"
    HANDOFF = ROOT / "00_orchestrator" / "templates" / "handoff.yaml"
    HARD_GATES = ("G-FACT", "G-LIT", "G-CODE", "G0", "G-PHI", "G-STATS", "G-05", "G-06")
    STATE_KEYS = (
        'stage: ""',
        "# classify | 02 | 03 | 05 | 06 | qc | done",
        "citation_verify:",
        "g_lit:",
        "table_path:",
        "rounds:",
        "defects[].rounds",
    )

    def test_templates_cover_hard_gates_and_citation(self) -> None:
        for path, label in ((self.STATE, "project-state"), (self.HANDOFF, "handoff")):
            text = path.read_text(encoding="utf-8")
            for gid in self.HARD_GATES:
                self.assertIn(gid, text, f"{label} missing {gid}")
        state = self.STATE.read_text(encoding="utf-8")
        for key in self.STATE_KEYS:
            self.assertIn(key, state, f"project-state missing {key!r}")

class StaleSeat01ProseBan(unittest.TestCase):
    """Current-flow prose must not say enter/Re-enter 01; use 00 session-pick / FineId."""

    PAT = re.compile(r"(?i)\b(?:re-)?enter 01\b")
    SKIP = {"VERSION.txt", "CHANGELOG.md"}

    def test_no_enter_01_as_current_flow(self) -> None:
        bad = []
        for path in ROOT.rglob("*"):
            if not path.is_file() or path.suffix not in {".md", ".py", ".yaml", ".yml"}:
                continue
            rel = path.relative_to(ROOT)
            if path.name in self.SKIP or ".git" in path.parts or (rel.parts and rel.parts[0] == "tests"):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for i, line in enumerate(text.splitlines(), 1):
                if not self.PAT.search(line):
                    continue
                if re.search(r"former|retired|historical|absorbed|was |legacy", line, re.I):
                    continue
                bad.append(f"{path.relative_to(ROOT)}:{i}: {line.strip()[:120]}")
        self.assertEqual(bad, [], "stale enter/Re-enter 01 as current:\n" + "\n".join(bad[:40]))


class AdvancedNamingAndFigureEngine(unittest.TestCase):
    def _case_base_vs_advanced_uses_advanced_not_personal(self) -> None:
        text = (
            ROOT / "00_orchestrator" / "references" / "base-vs-advanced-top-loops.md"
        ).read_text(encoding="utf-8")
        self.assertNotIn("Personal revision authority", text)
        self.assertIn("Advanced revision authority", text)

    def _case_architecture_figures_via_live_fine_ids(self) -> None:
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("no live figure engine", text)
        self.assertIn("plot-figures", text)
        self.assertIn("figure-engine", text)  # named as absent skill
    def test_advanced_naming_and_figure_engine_contract(self) -> None:
        for label, case in (
            ("test_base_vs_advanced_uses_advanced_not_personal", self._case_base_vs_advanced_uses_advanced_not_personal),
            ("test_architecture_figures_via_live_fine_ids", self._case_architecture_figures_via_live_fine_ids),
        ):
            with self.subTest(label):
                case()



def _resolve_generator() -> Path | None:
    """The generator lives in MY-CODES (t1521u P3-A); resolve {CODES} from lab-paths."""
    root = codes_root()
    if root is None:
        return None
    hit = root / "tools" / "visualization" / "gen_visualization.py"
    return hit if hit.is_file() else None


def _generator_text(case: unittest.TestCase) -> str:
    generator = require_resolved(
        _resolve_generator(), "MY-CODES tools/visualization/gen_visualization.py ({CODES})"
    )
    return generator.read_text(encoding="utf-8")


class VizGeneratorSeatHygiene(unittest.TestCase):

    def _case_skill_tops_unique_current_seats(self) -> None:
        text = _generator_text(self)
        m = re.search(r"SKILL_TOPS\s*=\s*\((.*?)\)", text, re.S)
        self.assertIsNotNone(m)
        tops = re.findall(r'"([^"]+)"', m.group(1))
        self.assertEqual(tops, sorted(set(tops), key=tops.index))
        self.assertEqual(
            tops,
            [
                "00_orchestrator",
                "02_data-processing",
                "03_research",
                "05_manuscript",
                "06_review",
                "07_response",
            ],
        )
        self.assertNotIn("01_skill-integration", tops)
        self.assertNotIn("04_analysis", tops)

    def _case_no_duplicate_seat02_component_and_no_external_fineid_model(self) -> None:
        text = _generator_text(self)
        self.assertNotIn('"id": "c04"', text)
        self.assertNotIn("External fine-id index", text)
        self.assertIn("Fine-id registry (in-repo)", text)
        self.assertNotIn("re-enter 01", text)
        self.assertIn("s_pick", text)
        self.assertNotIn('"s01"', text)
    def test_viz_generator_seat_hygiene_contract(self) -> None:
        for label, case in (
            ("test_skill_tops_unique_current_seats", self._case_skill_tops_unique_current_seats),
            ("test_no_duplicate_seat02_component_and_no_external_fineid_model", self._case_no_duplicate_seat02_component_and_no_external_fineid_model),
        ):
            with self.subTest(label):
                case()



class VizCiWordingUnified(unittest.TestCase):
    VIZ = (
        ROOT
        / "02_data-processing"
        / "advanced"
        / "visualization"
        / "visualization-architecture.md"
    )

    def test_no_active_ci_claim_alongside_deleted(self) -> None:
        text = self.VIZ.read_text(encoding="utf-8")
        self.assertNotIn("CI runs `--check` only", text)
        self.assertIn("No in-repo", text)
        self.assertNotIn("External fine ids", text)
        self.assertIn("Fine ids", text)


# --- merged from test_retirements.py ---

"""Retired ids, seats, packs and absorption residue stay dead.

Merged from: `test_no_retired_ids.py`, `test_no_retired_seat_04.py`, `test_no_b_pack_residue.py`, `test_consistency_repair.py`.
"""

from pathlib import Path
import re
import subprocess
import unittest
import yaml

from tests.support import (
    GATES,
    ONE,
    ROOT,
    codes_root,
    require_resolved,
)
from tests.retired_ids import BANNED_UNALIASED_IDS, RETIRED_FINE_IDS

HIST_LINE = re.compile(
    r"archived|historical|legacy|absorb|absorbed|formerly|old_path|"
    r"status_note|covers former|round\s*[123]|勿建|do not recreate|归档|archive|archived|was\s+B|retired|"
    r"not on disk|do not recreate|do not adopt|not a live",
    re.I,
)
ALLOW_FILES = {
    "00_orchestrator/registry.yaml",
    "00_orchestrator/references/id-rules.md",
    "VERSION.txt",
    "CHANGELOG.md",
    "02_data-processing/base/README.md",  # archived — do not recreate list
    "03_research/base/README.md",  # archived — do not recreate list
}
PATH_UNIT_ALIAS_KEYS: set[str] = set()
def _retired_ids() -> set[str]:
    # Retired set lives in tests/retired_ids.py (no runtime alias table).
    return set(RETIRED_FINE_IDS) - PATH_UNIT_ALIAS_KEYS
def _scan_paths() -> list[Path]:
    out: list[Path] = []
    for pat in (
        "*_*/SKILL.md",
        "*_*/route.md",
        "*_*/advanced/route.md",
        "*_*/base/**/MODULE.md",
        "00_orchestrator/gates.md",
        "00_orchestrator/runtime-flow.mmd",
        "README.md",
    ):
        out.extend(ROOT.glob(pat))
    return sorted({p.resolve() for p in out if p.is_file()})
HANDOFF_HEAD = re.compile(
    r"^#{1,6}\s*(handoffs?\b|routes?\b|next steps?\b|open when\b)", re.I
)
def _routing_lines(path: Path, text: str) -> list[tuple[int, str]]:
    rows: list[tuple[int, str]] = []
    in_section = False
    for i, line in enumerate(text.splitlines(), 1):
        if re.match(r"^#{1,6}\s", line):
            in_section = bool(HANDOFF_HEAD.match(line))
            continue
        if in_section:
            rows.append((i, line))
    return rows
no_retired_seat_04_ALLOW_FILES = {
    "CHANGELOG.md",
    "VERSION.txt",
}
SKIP_PREFIXES = ("tests/",)
SUFFIXES = {".md", ".yaml", ".yml", ".txt", ".py", ".mmd", ".json", ".ini", ".mermaid"}
PATTERNS = (
    ("folder", re.compile(r"04_analysis")),
    ("gate", re.compile(r"G-04(?![0-9])")),
    ("node", re.compile(r"Need04|\bP04\b|\bp04\b|GF04|GA04")),
)
DUP_FORM = re.compile(r"02\s*[/+→]\s*02|02\s+02")
def tracked_files() -> list[str]:
    """git ls-files; falls back to a filesystem walk when .git is absent (zip export)."""
    try:
        out = subprocess.run(["git", "-C", str(ROOT), "ls-files"], check=True,
                             capture_output=True, text=True, encoding="utf-8").stdout
        files = [line for line in out.splitlines() if line.strip()]
        if files:
            return files
    except (OSError, subprocess.CalledProcessError):
        pass
    return sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
                  if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts)
B_PAT = re.compile(r"(?:\bB\s+0[0-7]-[a-z0-9-]+/?\b|\bforce_b\b|\bMY-SKILLS-base\b)")
no_b_pack_residue_ALLOW_FILES = {
    "00_orchestrator/registry.yaml",
    "00_orchestrator/references/id-rules.md",
    "VERSION.txt",
    "CHANGELOG.md",
}
ALLOW_LINE = re.compile(
    r"archived|historical|legacy|old_path|was\s+B|formerly|0del|"
    r"not restored|do not sync|\.grok/skills|assertNotIn|retired",
    re.I,
)

class NoRetiredIds(unittest.TestCase):
    def test_control_plane_has_no_live_retired_ids(self) -> None:
        retired = _retired_ids()
        self.assertGreaterEqual(len(retired), 30)
        violations: list[str] = []
        for path in _scan_paths():
            rel = path.relative_to(ROOT).as_posix()
            if rel in ALLOW_FILES:
                continue
            text = path.read_text(encoding="utf-8")
            if rel.endswith("MODULE.md"):
                rows = _routing_lines(path, text)
            else:
                rows = list(enumerate(text.splitlines(), 1))
            for i, line in rows:
                if HIST_LINE.search(line):
                    continue
                for rid in retired:
                    if re.search(
                        r"(?<![A-Za-z0-9_./-])" + re.escape(rid) + r"(?![A-Za-z0-9_-])",
                        line,
                    ):
                        violations.append(f"{rel}:{i}: {rid} :: {line.strip()[:100]}")
        self.assertEqual(violations, [], "live retired-id mentions:\n" + "\n".join(violations[:40]))
class NoRetiredSeat04(unittest.TestCase):
    def _case_folder_is_gone(self) -> None:
        self.assertFalse((ROOT / "04_analysis").exists(), "04_analysis retired into 02_data-processing")
        self.assertTrue((ROOT / "02_data-processing" / "SKILL.md").is_file())
        for pack in ("stats-analysis", "plot-figures", "calc-sample-size"):
            self.assertTrue((ROOT / "02_data-processing" / "base" / pack).is_dir(), pack)
            self.assertTrue(
                (ROOT / "02_data-processing" / "advanced" / "analysis" / "route.md").is_file()
            )

    def _case_no_stale_references(self) -> None:
        violations: list[str] = []
        for rel in tracked_files():
            if rel in no_retired_seat_04_ALLOW_FILES or rel.startswith(SKIP_PREFIXES):
                continue
            if Path(rel).suffix.lower() not in SUFFIXES:
                continue
            path = ROOT / rel
            if not path.is_file():
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for label, pattern in PATTERNS:
                for m in pattern.finditer(text):
                    line_no = text.count("\n", 0, m.start()) + 1
                    violations.append(f"{rel}:{line_no}: {label} {m.group(0)}")
        self.assertEqual(violations, [], "stale 04 seat references:\n" + "\n".join(violations[:40]))

    def _case_no_duplicate_seat_forms(self) -> None:
        violations: list[str] = []
        for rel in tracked_files():
            if rel.startswith(SKIP_PREFIXES) or Path(rel).suffix.lower() not in SUFFIXES:
                continue
            path = ROOT / rel
            if not path.is_file():
                continue
            for i, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
                if DUP_FORM.search(line):
                    violations.append(f"{rel}:{i}: {line.strip()[:100]}")
        self.assertEqual(violations, [], "duplicate 02 seat forms:\n" + "\n".join(violations[:40]))
    def test_no_retired_seat04_contract(self) -> None:
        for label, case in (
            ("test_folder_is_gone", self._case_folder_is_gone),
            ("test_no_stale_references", self._case_no_stale_references),
            ("test_no_duplicate_seat_forms", self._case_no_duplicate_seat_forms),
        ):
            with self.subTest(label):
                case()

class NoBPackResidue(unittest.TestCase):
    def test_no_live_b_pack_residue(self) -> None:
        violations: list[str] = []
        for path in ROOT.rglob("*"):
            if not path.is_file():
                continue
            if path.suffix.lower() not in {".md", ".yaml", ".yml", ".py", ".txt"}:
                continue
            if any(part in {".git", "__pycache__", ".pytest_cache"} for part in path.parts):
                continue
            rel = path.relative_to(ROOT).as_posix()
            if rel in no_b_pack_residue_ALLOW_FILES or rel.startswith(("_", "tests/")):
                continue
            if rel.endswith("test_no_b_pack_residue.py"):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for i, line in enumerate(text.splitlines(), 1):
                if not B_PAT.search(line):
                    continue
                if ALLOW_LINE.search(line):
                    continue
                violations.append(f"{rel}:{i}: {line.strip()[:120]}")
        self.assertEqual(
            violations,
            [],
            "B-pack residue outside allowlist:\n" + "\n".join(violations[:40]),
        )
class RouteContract(unittest.TestCase):
    def test_fast_routing_matches_contract(self) -> None:
        contract = yaml.safe_load((ROOT / "00_orchestrator" / "route-contract.yaml").read_text(encoding="utf-8"))
        skill = (ROOT / "00_orchestrator" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("references/fast-routing.md", skill)
        section = (ROOT / "00_orchestrator" / "references" / "fast-routing.md").read_text(encoding="utf-8")
        routes = contract["routes"]
        self.assertGreaterEqual(len(routes), int(contract.get("min_routes", 20)))
        for row in routes:
            for token in row["contains"]:
                self.assertIn(token, section, row["intent"])
        for row in contract.get("counterexamples") or []:
            for token in row["must_not_contain"]:
                self.assertNotIn(token, section, row["intent"])
class ProvenanceSchema(unittest.TestCase):
    def test_g0_provenance_fields_are_retired(self) -> None:
        banned = ("fine_id_provenance", "resolved_commit", "content_hash", "cache_status")
        for rel in (
            "00_orchestrator/templates/project-state.yaml",
            "00_orchestrator/templates/handoff.yaml",
            "00_orchestrator/gates.md",
        ):
            text = (ROOT / rel).read_text(encoding="utf-8")
            for field in banned:
                self.assertNotIn(field, text, f"{rel} still names retired G0 field {field}")
class GateAlignment(unittest.TestCase):
    def test_runtime_flow_has_no_g02_g03_and_uses_g_lit_only(self) -> None:
        mmd = (ROOT / "00_orchestrator" / "runtime-flow.mmd").read_text(encoding="utf-8")
        md = (ROOT / "00_orchestrator" / "runtime-flow.md").read_text(encoding="utf-8")
        for text in (mmd, md):
            self.assertNotIn("G-02", text)
            self.assertNotIn("G-03", text)
            self.assertNotIn("G-CIT", text)
            self.assertIn("G-LIT", text)
        gates = (ROOT / "00_orchestrator" / "gates.md").read_text(encoding="utf-8")
        for token in (
            "event count",
            "missing count",
            "exclusion count",
            "analysis population",
            "primary/secondary endpoint",
            "time origin",
            "reference category",
            "OR/HR direction",
            "units",
            "threshold",
            "95% CI method",
            "model formula",
        ):
            self.assertIn(token, gates)
        self.assertIn("Do not auto-pick numbers", gates)
class CanonicalIdRule(unittest.TestCase):
    def test_rule_text_and_radiomics_chain(self) -> None:
        block = (ROOT / "00_orchestrator" / "references" / "id-rules.md").read_text(encoding="utf-8")
        for phrase in (
            "only runtime and session-pick identifier",
            "must not be used as a fine id",
            "must not be used for routing",
            "session-pick bucket",
            "execution owner",
            "path_shared",
            "does not rename the fine id",
            "explicit registry migration",
            "must never be used to infer an id",
            "only canonical identifier",
            "02-tables` → `clean-data",
        ):
            self.assertIn(phrase, block, phrase)
        header = (ROOT / "00_orchestrator" / "registry.yaml").read_text(encoding="utf-8").split("meta:", 1)[0]
        self.assertIn("Canonical ID Rule", header)
        self.assertIn("must never be used to infer", header)
        rad = (ROOT / "00_orchestrator" / "workflows" / "statistics.md").read_text(encoding="utf-8")
        self.assertLess(rad.index("`clean-data`"), rad.index("`preprocess-imaging`"))
        self.assertLess(rad.index("`preprocess-imaging`"), rad.index("`stats-analysis`"))
        self.assertNotIn("`radiomics-ml`", rad)
        for banned in ("02-tables", "02-imaging-qc", "02-radiomics-habitat"):
            self.assertNotIn(banned, rad)
        self.assertEqual(RETIRED_FINE_IDS["02-tables"], "clean-data")


ABSORBED_03_DIRS = (
    "03_research/base/retraction-watcher",
    "03_research/base/write-protocol",
    "03_research/base/grant-builder",
)
DEAD_03_IDS = ("retraction-watcher", "write-protocol", "grant-builder")
DEAD_03_ALLOW_FILES = {
    "00_orchestrator/registry.yaml",
    "VERSION.txt",
    "CHANGELOG.md",
    "NOTICE",
    "03_research/base/README.md",
    "03_research/base/verify-refs/references/retraction-audit.md",
    "03_research/base/fill-protocol/MODULE.md",
    "03_research/base/lit-fulltext/MODULE.md",
}
DEAD_03_SKIP_SUFFIXES = {".pyc", ".png", ".jpg", ".jpeg", ".pdf", ".docx"}


class Absorbed03Packs(unittest.TestCase):
    """Three 03 fine ids were truly absorbed (2026-10-30); `lit-fulltext` took the slot."""

    def _case_absorbed_dirs_are_gone(self) -> None:
        present = [rel for rel in ABSORBED_03_DIRS if (ROOT / rel).exists()]
        self.assertEqual(
            present, [], "absorbed 03 packs still on disk:\n" + "\n".join(present)
        )

    def _case_no_live_reference_to_absorbed_ids(self) -> None:
        violations: list[str] = []
        for path in sorted(ROOT.rglob("*")):
            if not path.is_file():
                continue
            rel = path.relative_to(ROOT).as_posix()
            if rel in DEAD_03_ALLOW_FILES or rel.startswith("tests/"):
                continue
            if ".git" in path.parts or "__pycache__" in path.parts:
                continue
            if path.suffix.lower() in DEAD_03_SKIP_SUFFIXES:
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            for dead in DEAD_03_IDS:
                if re.search(rf"\b{re.escape(dead)}\b", text):
                    violations.append(f"{rel}: {dead}")
        self.assertEqual(violations, [], "\n".join(violations[:40]))

    def _case_lit_fulltext_is_live(self) -> None:
        reg = yaml.safe_load((ONE / "registry.yaml").read_text(encoding="utf-8"))
        row = next(m for m in reg["fine_ids"] if m["id"] == "lit-fulltext")
        self.assertEqual(row["path"].rstrip("/"), "03_research/base/lit-fulltext")
        self.assertEqual(row["status"], "LIVE")
        module = ROOT / "03_research/base/lit-fulltext/MODULE.md"
        self.assertTrue(module.is_file())
        self.assertNotIn("fetch_oa.py", module.read_text(encoding="utf-8"))
        self.assertNotIn("03-lit-fulltext", RETIRED_FINE_IDS)
        self.assertIn("03-lit-fulltext", BANNED_UNALIASED_IDS)

    def _case_lit_fulltext_script_resolves_in_my_codes(self) -> None:
        """t1521u P3-B: fetch.py leaves this repo; resolve it through {CODES}."""
        root = codes_root()
        script = root / "tools" / "lit-fulltext" / "fetch.py" if root else None
        script = require_resolved(
            script if script is not None and script.is_file() else None,
            "MY-CODES tools/lit-fulltext/fetch.py ({CODES})",
        )
        self.assertGreater(script.stat().st_size, 0)
    def test_absorbed03_packs_contract(self) -> None:
        for label, case in (
            ("test_absorbed_dirs_are_gone", self._case_absorbed_dirs_are_gone),
            ("test_no_live_reference_to_absorbed_ids", self._case_no_live_reference_to_absorbed_ids),
            ("test_lit_fulltext_is_live", self._case_lit_fulltext_is_live),
            ("test_lit_fulltext_script_resolves_in_my_codes", self._case_lit_fulltext_script_resolves_in_my_codes),
        ):
            with self.subTest(label):
                case()



class HumanizeRetired(unittest.TestCase):
    """2026-10-30: humanize absorbed into advanced De-AI; base tree gone."""

    def _case_humanize_tree_gone(self) -> None:
        self.assertFalse((ROOT / "05_manuscript" / "base" / "humanize").exists())

    def _case_advanced_owns_assets(self) -> None:
        self.assertTrue((ROOT / "05_manuscript/advanced/references/ai_patterns.md").is_file())
        for pointer in (
            "05_manuscript/advanced/process/polisher-sections.md",
        ):
            self.assertTrue((ROOT / pointer).is_file(), pointer)

    def _case_manuscript_qc_scripts_resolve_in_my_codes(self) -> None:
        """t1521u P3-C: the two detectors leave this repo; resolve them via {CODES}."""
        root = codes_root()
        for name in ("check_rewrite_fidelity.py", "check_sentence_variety.py"):
            script = root / "tools" / "manuscript-qc" / name if root else None
            script = require_resolved(
                script if script is not None and script.is_file() else None,
                "MY-CODES tools/manuscript-qc/%s ({CODES})" % name,
            )
            self.assertGreater(script.stat().st_size, 0)
    def test_humanize_retired_contract(self) -> None:
        for label, case in (
            ("test_humanize_tree_gone", self._case_humanize_tree_gone),
            ("test_advanced_owns_assets", self._case_advanced_owns_assets),
            ("test_manuscript_qc_scripts_resolve_in_my_codes", self._case_manuscript_qc_scripts_resolve_in_my_codes),
        ):
            with self.subTest(label):
                case()



class NoBotNameTable(unittest.TestCase):
    """registry.yaml is the specialist SSOT; do not reintroduce a bot-name table."""

    BANNED_HEADERS = (
        re.compile(r"^\|\s*Coarse id\s*\|\s*Fine id\s*\|\s*Bot\s*\|", re.I | re.M),
        re.compile(r"^\|\s*Coarse id\s*\|\s*Bot\s*\|", re.I | re.M),
        re.compile(r"^\|\s*Fine id\s*\|\s*Bot\s*\|", re.I | re.M),
        re.compile(r"^\|\s*LIVE fine id\s*\|\s*Bot\s*\|", re.I | re.M),
    )
    SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", "node_modules"}
    SKIP_FILES = {"VERSION.txt", "CHANGELOG.md", "INTEGRATION_MAP.archive.md"}

    def _case_bot_route_file_is_gone(self) -> None:
        self.assertFalse(
            (ROOT / "00_orchestrator" / "references" / "bot-route.md").exists(),
            "do not reintroduce 00_orchestrator/references/bot-route.md; registry.yaml is SSOT",
        )

    def _case_live_docs_have_no_bot_name_table(self) -> None:
        bad = []
        for path in ROOT.rglob("*.md"):
            rel = path.relative_to(ROOT)
            if self.SKIP_DIRS & set(rel.parts):
                continue
            if rel.as_posix() in self.SKIP_FILES or rel.name in self.SKIP_FILES:
                continue
            body = path.read_text(encoding="utf-8")
            for pattern in self.BANNED_HEADERS:
                if pattern.search(body):
                    bad.append(rel.as_posix())
                    break
        self.assertEqual(bad, [], "bot-name table reintroduced in: " + ", ".join(bad))
    def test_no_bot_name_table_contract(self) -> None:
        for label, case in (
            ("test_bot_route_file_is_gone", self._case_bot_route_file_is_gone),
            ("test_live_docs_have_no_bot_name_table", self._case_live_docs_have_no_bot_name_table),
        ):
            with self.subTest(label):
                case()

