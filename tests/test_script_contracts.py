"""draw-flowchart scripts: expanded STROBE spec, fail-closed n-audit, file written.

Synthetic specs only — no lab paths, no patient data (public repo).
"""
from __future__ import annotations

import copy
import importlib.util
import json
import math
import re
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

from tests.support import ONE, ROOT, codes_root, require_resolved

EXPANDED_NAME = "draw_strobe_flow_expanded"
PACK = ROOT / "02_data-processing" / "base" / "plot-figures"


def _resolve_scripts() -> Path | None:
    """The generators live in MY-CODES (t1521u P3-A); resolve {CODES} from lab-paths."""
    root = codes_root()
    if root is None:
        return None
    hit = root / "tools" / "draw-flowchart"
    return hit if hit.is_dir() else None


SCRIPTS = require_resolved(
    _resolve_scripts(), "MY-CODES tools/draw-flowchart ({CODES})"
)

# 200 screened = 150 + 50 pre-split; training 150 - 40 downsampled = 110;
# cohorts 110 + 50 = 160 analyzed; positives 50 + 20 = 70; negatives 60 + 30 = 90.
SPEC = {
    "layout": "expanded-split-downsample",
    "screened": "Screened patients (n = 200)",
    "inclusion": ["Criterion one", "Criterion two"],
    "presplit": {
        "training": {"n": 150, "pp": 50, "non_pp": 100},
        "test": {"n": 50, "pp": 20, "non_pp": 30},
    },
    "downsample": {
        "n": 40,
        "reason": "Non-case downsampling for class imbalance",
        "class": "non_pp",
    },
    "analyzed": "160 patients analyzed (70 positive vs 90 negative)",
    "splits": [
        {"label": "Training Cohort", "n": 110, "pp": 50, "non_pp": 60},
        {"label": "Test Cohort", "n": 50, "pp": 20, "non_pp": 30},
    ],
}


def _load(name: str):
    if str(SCRIPTS) not in sys.path:
        sys.path.insert(0, str(SCRIPTS))
    path = SCRIPTS / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


class ExpandedStrobeSpec(unittest.TestCase):
    def setUp(self) -> None:
        self.mod = _load(EXPANDED_NAME)
        self.tmp = tempfile.TemporaryDirectory()
        self.out = Path(self.tmp.name) / "flow.png"

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _spec(self, **overrides):
        spec = copy.deepcopy(SPEC)
        spec.update(overrides)
        return spec

    def _case_audit_passes_and_writes_file(self) -> None:
        self.mod.draw_expanded_strobe(SPEC, self.out)
        self.assertTrue(self.out.is_file())
        self.assertGreater(self.out.stat().st_size, 0)

    def _case_screened_must_cover_arms(self) -> None:
        spec = self._spec(screened="Screened patients (n = 999)")
        with self.assertRaises(self.mod.AuditError):
            self.mod.draw_expanded_strobe(spec, self.out)

    def _case_downsample_must_reconcile_arm_and_cohort(self) -> None:
        spec = copy.deepcopy(SPEC)
        spec["downsample"]["n"] = 30
        with self.assertRaises(self.mod.AuditError):
            self.mod.draw_expanded_strobe(spec, self.out)

    def _case_downsample_class_must_match_cohort_counts(self) -> None:
        spec = copy.deepcopy(SPEC)
        spec["downsample"]["class"] = "pp"
        with self.assertRaises(self.mod.AuditError):
            self.mod.draw_expanded_strobe(spec, self.out)

    def _case_analyzed_must_equal_cohort_sum(self) -> None:
        spec = self._spec(analyzed="171 patients analyzed")
        with self.assertRaises(self.mod.AuditError):
            self.mod.draw_expanded_strobe(spec, self.out)

    def _case_arm_count_must_balance(self) -> None:
        spec = copy.deepcopy(SPEC)
        spec["presplit"]["training"]["non_pp"] = 90
        with self.assertRaises(self.mod.AuditError):
            self.mod.draw_expanded_strobe(spec, self.out)

    def _case_no_audit_flag_skips_arithmetic(self) -> None:
        spec = self._spec(analyzed="171 patients analyzed")
        self.mod.draw_expanded_strobe(spec, self.out, audit_n=False)
        self.assertTrue(self.out.is_file())

    def _case_refuses_type_a_layout(self) -> None:
        spec = self._spec(layout="strobe")
        with self.assertRaises(ValueError):
            self.mod.draw_expanded_strobe(spec, self.out, audit_n=False)

    def _case_refuses_pipeline_row(self) -> None:
        spec = self._spec(pipeline=["imaging", "model"])
        with self.assertRaises(ValueError):
            self.mod.draw_expanded_strobe(spec, self.out, audit_n=False)

    def _case_cohort_count_must_match_arms(self) -> None:
        spec = copy.deepcopy(SPEC)
        spec["splits"].append({"label": "External Cohort", "n": 10})
        with self.assertRaises(ValueError):
            self.mod.draw_expanded_strobe(spec, self.out, audit_n=False)

    def _case_cli_writes_and_fails_loud(self) -> None:
        good = Path(self.tmp.name) / "spec.json"
        good.write_text(json.dumps(SPEC), encoding="utf-8")
        self.assertEqual(self.mod.main(["--json", str(good), "--out", str(self.out)]), 0)
        self.assertTrue(self.out.is_file())
        kept = self.out.stat().st_mtime_ns

        bad = Path(self.tmp.name) / "bad.json"
        bad.write_text(json.dumps(self._spec(screened="n = 999")), encoding="utf-8")
        # MY-CODES cli.main 返回退出码（test_flowfigure_render 锁住该契约）；__main__ 负责 sys.exit。
        self.assertEqual(self.mod.main(["--json", str(bad), "--out", str(self.out)]), 1)
        self.assertEqual(self.out.stat().st_mtime_ns, kept, "审计失败不得覆盖已落盘图")
    def test_expanded_strobe_spec_contract(self) -> None:
        first = True
        for label, case in (
            ("test_audit_passes_and_writes_file", self._case_audit_passes_and_writes_file),
            ("test_screened_must_cover_arms", self._case_screened_must_cover_arms),
            ("test_downsample_must_reconcile_arm_and_cohort", self._case_downsample_must_reconcile_arm_and_cohort),
            ("test_downsample_class_must_match_cohort_counts", self._case_downsample_class_must_match_cohort_counts),
            ("test_analyzed_must_equal_cohort_sum", self._case_analyzed_must_equal_cohort_sum),
            ("test_arm_count_must_balance", self._case_arm_count_must_balance),
            ("test_no_audit_flag_skips_arithmetic", self._case_no_audit_flag_skips_arithmetic),
            ("test_refuses_type_a_layout", self._case_refuses_type_a_layout),
            ("test_refuses_pipeline_row", self._case_refuses_pipeline_row),
            ("test_cohort_count_must_match_arms", self._case_cohort_count_must_match_arms),
            ("test_cli_writes_and_fails_loud", self._case_cli_writes_and_fails_loud),
        ):
            with self.subTest(label):
                if first:
                    first = False
                else:
                    if hasattr(self, "tearDown"):
                        self.tearDown()
                    self.setUp()
                case()



# --- straight-connector gate (t2785u) -----------------------------------------
# Flowchart edges must be straight lines between boxes; arcs are banned.
# `connectionstyle="arc3,rad=0.16"` bends an edge, but matplotlib emits a
# quadratic `Q` segment even when rad == 0 — the control point then lies *on*
# the chord. So "no Q commands" reports a false positive on a straight figure;
# measure instead how far each control point strays from its chord.

_STROKED_PATH = re.compile(
    r'<path\s+d="([^"]+)"[^>]*style="[^"]*stroke:\s*#000000[^"]*"', re.S
)
_PATH_CMD = re.compile(r"([MLCQA])([^MLCQA]*)")
_NUMBER = re.compile(r"(-?\d*\.?\d+(?:e-?\d+)?)")

# Measured float noise on a straight edge is ~4.4e-7 px; an arc of rad=0.01 over
# a 100 px edge already deviates ~1 px. 1e-3 px keeps 1000x headroom over the
# noise while still failing any visible bend.
STRAIGHT_TOL_PX = 1e-3


def _stroked_connectors(svg: str) -> list[str]:
    """SVG stroked, id-less paths are the connectors (glyph outlines carry an id)."""
    return _STROKED_PATH.findall(svg)


def _max_chord_deviation(path_d: str) -> float:
    """Furthest a curve control point strays from the chord joining its endpoints.

    Bezier control points are projected perpendicular to the chord; an `A`
    (elliptical arc) command is a curve by construction and returns inf.
    """
    worst = 0.0
    current = (0.0, 0.0)
    for cmd, args in _PATH_CMD.findall(path_d):
        nums = [float(x) for x in _NUMBER.findall(args)]
        if cmd == "M":
            current = (nums[0], nums[1])
        elif cmd == "L":
            current = (nums[-2], nums[-1])
        elif cmd == "Q":
            (x0, y0) = current
            cx, cy, x1, y1 = nums[:4]
            dx, dy = x1 - x0, y1 - y0
            length = math.hypot(dx, dy)
            if length:
                worst = max(worst, abs(dy * (cx - x0) - dx * (cy - y0)) / length)
            current = (x1, y1)
        elif cmd == "C":
            (x0, y0) = current
            for k in (0, 2):
                cx, cy, x1, y1 = nums[k], nums[k + 1], nums[-2], nums[-1]
                dx, dy = x1 - x0, y1 - y0
                length = math.hypot(dx, dy)
                if length:
                    worst = max(worst, abs(dy * (cx - x0) - dx * (cy - y0)) / length)
            current = (nums[-2], nums[-1])
        elif cmd == "A":
            return float("inf")
    return worst


class StraightConnectors(unittest.TestCase):
    """t2785u: Figure 1 edges are straight; `arc3,rad` bends are banned."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.out = Path(self.tmp.name) / "flow.svg"

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _connectors(self, drawer, spec) -> list[str]:
        drawer(spec, self.out)
        self.assertTrue(self.out.is_file(), "renderer wrote no SVG")
        paths = _stroked_connectors(self.out.read_text(encoding="utf-8"))
        # A regex drift must redden the suite, not silently pass over zero edges.
        self.assertGreaterEqual(len(paths), 1, "no stroked connector paths found")
        return paths

    def _case_legacy_strobe_edges_are_straight(self) -> None:
        codes = codes_root()
        if codes is None or not (codes / "modules" / "flowfigure" / "cli.py").is_file():
            self.skipTest("MY-CODES modules/flowfigure/cli.py missing")
        if str(codes) not in sys.path:
            sys.path.insert(0, str(codes))
        from modules.flowfigure import cli as flow_cli
        spec = {
            "screened": "Screened patients (n = 200)",
            "inclusion": ["Criterion one", "Criterion two"],
            "exclusion": [
                {"reason": "No imaging", "n": 30},
                {"reason": "Missing lab", "n": 10},
            ],
            "analyzed": "160 patients analyzed (70 vs 90)",
            "splits": [
                {"label": "Training Cohort", "n": 110},
                {"label": "Test Cohort", "n": 50},
            ],
        }
        paths = self._connectors(flow_cli.render_spec, spec)
        for d in paths:
            self.assertLess(
                _max_chord_deviation(d), STRAIGHT_TOL_PX,
                "default type A connector is curved; draw edges with a plain line",
            )

    def _case_type_b_expanded_edges_are_straight(self) -> None:
        mod = _load(EXPANDED_NAME)
        paths = self._connectors(mod.draw_expanded_strobe, SPEC)
        for d in paths:
            self.assertLess(
                _max_chord_deviation(d), STRAIGHT_TOL_PX,
                "type B expanded connector is curved; draw edges with a plain line",
            )

    def _case_gate_flags_a_real_arc(self) -> None:
        """The gate must fail on a bent edge, or it proves nothing."""
        bent = "M 0 0 Q 50 20 100 0"
        self.assertGreater(_max_chord_deviation(bent), STRAIGHT_TOL_PX)
        straight = "M 0 0 Q 50 0 100 0"
        self.assertLess(_max_chord_deviation(straight), STRAIGHT_TOL_PX)
    def test_straight_connectors_contract(self) -> None:
        first = True
        for label, case in (
            ("test_legacy_strobe_edges_are_straight", self._case_legacy_strobe_edges_are_straight),
            ("test_type_b_expanded_edges_are_straight", self._case_type_b_expanded_edges_are_straight),
            ("test_gate_flags_a_real_arc", self._case_gate_flags_a_real_arc),
        ):
            with self.subTest(label):
                if first:
                    first = False
                else:
                    if hasattr(self, "tearDown"):
                        self.tearDown()
                    self.setUp()
                case()



# --- pack split-label contract ------------------------------------------------
# The internal split is Training / Test; "validation" names an external cohort only
# (05_manuscript/advanced/voice-portrait.md, 02_data-processing/qc/report-checks.md).


class PackLabels(unittest.TestCase):
    def _case_pack_never_labels_an_internal_split_validation(self) -> None:
        offenders = []
        for path in sorted(PACK.rglob("*.md")):
            text = path.read_text(encoding="utf-8", errors="ignore")
            for lineno, line in enumerate(text.splitlines(), 1):
                if "Validation Cohort" in line:
                    offenders.append(f"{path.relative_to(ROOT).as_posix()}:{lineno}")
        self.assertEqual(
            offenders, [],
            "internal split labelled 'Validation Cohort'; the pack splits are Training / Test",
        )

    def _case_pack_style_names_the_test_cohort(self) -> None:
        text = (PACK / "references" / "style.md").read_text(encoding="utf-8", errors="ignore")
        self.assertIn("Test Cohort", text)
    def test_pack_labels_contract(self) -> None:
        for label, case in (
            ("test_pack_never_labels_an_internal_split_validation", self._case_pack_never_labels_an_internal_split_validation),
            ("test_pack_style_names_the_test_cohort", self._case_pack_style_names_the_test_cohort),
        ):
            with self.subTest(label):
                case()



# --- merged from test_office_track_changes.py ---

"""Office tooling: the tracked-changes validator must not pass a silent overwrite.

The lab rule (MY-RULES `My rule.md` 5.1, `06_review/base/word-edit.md`) is that
every `.docx` edit lands under Track Changes. The upstream Anthropic validator used to
return True as soon as it found no revisions under the requested author, which is
exactly the case a silent overwrite produces — so the guard never fired for the
executing seat's author name (not owner mark "A").
"""

import contextlib
import io
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

import yaml

from tests.support import ROOT, codes_root, require_resolved


def _resolve_office() -> Path | None:
    """The office package lives in MY-CODES (t1521u P3-D); resolve {CODES} or the sibling clone."""
    root = codes_root()
    if root is None:
        return None
    hit = root / "tools" / "office"
    return hit if hit.is_dir() else None


OFFICE = require_resolved(
    _resolve_office(), "MY-CODES tools/office ({CODES})"
)

try:
    sys.path.insert(0, str(OFFICE))
    from validators import RedliningValidator  # noqa: E402

    HAVE_VALIDATOR = True
except ImportError:  # lxml / defusedxml not installed on this host
    HAVE_VALIDATOR = False

BASE_PARAGRAPH = "Baseline sentence."


def _document_xml(body: str) -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        f"<w:body><w:p>{body}</w:p></w:body></w:document>"
    )


def _write_docx(path: Path, body: str) -> None:
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", '<?xml version="1.0"?><Types/>')
        zf.writestr("word/document.xml", _document_xml(body))


def _unpack(docx: Path) -> Path:
    out = Path(tempfile.mkdtemp())
    with zipfile.ZipFile(docx) as zf:
        zf.extractall(out)
    return out


@unittest.skipUnless(HAVE_VALIDATOR, "lxml/defusedxml not installed")
class RedliningValidatorGuardsTrackChanges(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.original = self.tmp / "original.docx"
        _write_docx(self.original, f"<w:r><w:t>{BASE_PARAGRAPH}</w:t></w:r>")

    def _validate(self, unpacked_dir: Path, author: str = "Aitee") -> bool:
        # The validator prints a human-readable diff on failure; keep the suite quiet.
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return RedliningValidator(str(unpacked_dir), str(self.original), author=author).validate()

    def _case_clean_document_passes(self) -> None:
        unpacked = _unpack(self.original)
        self.assertTrue(self._validate(unpacked))

    def _case_silent_overwrite_fails(self) -> None:
        """The regression: no revisions by the author must not short-circuit to True."""
        unpacked = _unpack(self.original)
        (unpacked / "word" / "document.xml").write_text(
            _document_xml("<w:r><w:t>Silently overwritten.</w:t></w:r>"),
            encoding="utf-8",
        )
        self.assertFalse(self._validate(unpacked))

    def _case_tracked_insertion_passes(self) -> None:
        """A properly tracked edit by the same author must still pass."""
        unpacked = _unpack(self.original)
        (unpacked / "word" / "document.xml").write_text(
            _document_xml(
                f"<w:r><w:t>{BASE_PARAGRAPH}</w:t></w:r>"
                '<w:ins w:id="1" w:author="Aitee" w:date="2026-10-27T00:00:00Z">'
                "<w:r><w:t>Added under track changes.</w:t></w:r></w:ins>"
            ),
            encoding="utf-8",
        )
        self.assertTrue(self._validate(unpacked))


    def _case_preexisting_owner_and_other_seat_marks_allowed(self) -> None:
        """Pre-existing A / Adm / other-seat revisions stay; new Aitee edits still pass."""
        preexisting = (
            f"<w:r><w:t>{BASE_PARAGRAPH}</w:t></w:r>"
            '<w:ins w:id="1" w:author="A" w:date="2026-10-27T00:00:00Z">'
            "<w:r><w:t> Owner mark.</w:t></w:r></w:ins>"
            '<w:ins w:id="2" w:author="Adm" w:date="2026-10-27T00:00:00Z">'
            "<w:r><w:t> Historical owner mark.</w:t></w:r></w:ins>"
            '<w:ins w:id="3" w:author="Lee" w:date="2026-10-27T00:00:00Z">'
            "<w:r><w:t> Other seat mark.</w:t></w:r></w:ins>"
        )
        _write_docx(self.original, preexisting)
        unpacked = _unpack(self.original)
        (unpacked / "word" / "document.xml").write_text(
            _document_xml(
                preexisting
                + '<w:ins w:id="4" w:author="Aitee" w:date="2026-10-27T00:00:00Z">'
                + "<w:r><w:t> New seat edit.</w:t></w:r></w:ins>"
            ),
            encoding="utf-8",
        )
        self.assertTrue(self._validate(unpacked, author="Aitee"))

    def _case_new_owner_mark_is_not_attributed_to_the_seat_pass(self) -> None:
        """A new author-A revision is not accepted when the pass author is a seat."""
        unpacked = _unpack(self.original)
        (unpacked / "word" / "document.xml").write_text(
            _document_xml(
                f"<w:r><w:t>{BASE_PARAGRAPH}</w:t></w:r>"
                '<w:ins w:id="1" w:author="A" w:date="2026-10-27T00:00:00Z">'
                "<w:r><w:t>Added as owner.</w:t></w:r></w:ins>"
            ),
            encoding="utf-8",
        )
        self.assertFalse(self._validate(unpacked, author="Aitee"))
    def test_redlining_validator_guards_track_changes_contract(self) -> None:
        first = True
        for label, case in (
            ("test_clean_document_passes", self._case_clean_document_passes),
            ("test_silent_overwrite_fails", self._case_silent_overwrite_fails),
            ("test_tracked_insertion_passes", self._case_tracked_insertion_passes),
            ("test_preexisting_owner_and_other_seat_marks_allowed", self._case_preexisting_owner_and_other_seat_marks_allowed),
            ("test_new_owner_mark_is_not_attributed_to_the_seat_pass", self._case_new_owner_mark_is_not_attributed_to_the_seat_pass),
        ):
            with self.subTest(label):
                if first:
                    first = False
                else:
                    if hasattr(self, "tearDown"):
                        self.tearDown()
                    self.setUp()
                case()



# --- merged from test_vocab_harvest_sections.py ---

"""Contract for the paragraph-layer section rebuild and phrasing counter.

Config
------
SCRIPT : `{CODES}/tools/vocab-harvest/harvest_sections.py` (moved out of this repo
         2026-11-01, t1521u P3-C; resolved through lab-paths `{CODES}`)
BANK   : synthetic JSONL fixtures written into a temporary directory

Run
---
    python -B -m unittest tests.test_vocab_harvest_sections -v
"""

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

import yaml

from tests.support import ONE, codes_root, require_resolved


def _resolve_script() -> Path | None:
    """The counter lives in MY-CODES (t1521u P3-C); resolve {CODES} from lab-paths."""
    root = codes_root()
    if root is None:
        return None
    hit = root / "tools" / "vocab-harvest" / "harvest_sections.py"
    return hit if hit.is_file() else None


SCRIPT = require_resolved(
    _resolve_script(), "MY-CODES tools/vocab-harvest/harvest_sections.py ({CODES})"
)


def _load_module():
    spec = importlib.util.spec_from_file_location("harvest_sections_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


hs = _load_module()


def _write_bank(rows) -> Path:
    handle = tempfile.NamedTemporaryFile(
        "w", suffix=".jsonl", delete=False, encoding="utf-8", newline="\n")
    with handle as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False) + "\n")
    return Path(handle.name)


def _row(doc_id, pidx, text, in_table=False, in_textbox=False):
    return {
        "doc_id": doc_id,
        "pidx": pidx,
        "in_table": in_table,
        "in_textbox": in_textbox,
        "text_acc": text,
        "text_orig": text,
    }


EN = "Patients were randomly divided into a training cohort and a validation cohort."
ZH = "本研究比较了三组患者的影像组学特征与临床指标之间的差异。"


class HeadingContract(unittest.TestCase):
    def _case_imrad_headings_with_numbering(self):
        self.assertEqual(hs.heading_of("2. Methods"), "Methods")
        self.assertEqual(hs.heading_of("RESULTS"), "Results")
        self.assertEqual(hs.heading_of("Results and Discussion"), "Results")

    def _case_chinese_headings(self):
        self.assertEqual(hs.heading_of("材料与方法"), "Methods")
        self.assertEqual(hs.heading_of("结果"), "Results")
        self.assertEqual(hs.heading_of("参考文献"), "References")
        self.assertEqual(hs.heading_of("中文摘要"), "Abstract")

    def _case_sentence_is_not_a_heading(self):
        self.assertIsNone(hs.heading_of("图 1-5 相关性分析结果"))
        self.assertIsNone(hs.heading_of(EN))
    def test_heading_contract_contract(self) -> None:
        for label, case in (
            ("test_imrad_headings_with_numbering", self._case_imrad_headings_with_numbering),
            ("test_chinese_headings", self._case_chinese_headings),
            ("test_sentence_is_not_a_heading", self._case_sentence_is_not_a_heading),
        ):
            with self.subTest(label):
                case()



class SectionContract(unittest.TestCase):
    def test_paragraphs_inherit_and_reset_per_document(self):
        rows = [
            {"doc_id": "05-001", "heading": "Methods"},
            {"doc_id": "05-001", "heading": None},
            {"doc_id": "05-001", "heading": "Results"},
            {"doc_id": "05-001", "heading": None},
            {"doc_id": "05-002", "heading": None},
        ]
        counts = hs.assign_sections(rows)
        self.assertEqual(rows[1]["section"], "Methods")
        self.assertEqual(rows[3]["section"], "Results")
        self.assertEqual(rows[4]["section"], "front")
        self.assertEqual(counts["Methods"], 1)
        self.assertEqual(counts["front"], 1)


class ParagraphFilterContract(unittest.TestCase):
    def _case_table_textbox_reference_and_short_rows_are_dropped(self):
        bank = _write_bank([
            _row("05-001", 1, EN),
            _row("05-001", 2, EN, in_table=True),
            _row("05-001", 3, EN, in_textbox=True),
            _row("05-001", 4, "[12] Smith J, et al. Journal of Testing, 2019;3(2):1-9."),
            _row("05-001", 5, "Department of Radiology, Fudan University, Shanghai, China; "
                              "and Department of Radiology, Zhongshan Hospital."),
            _row("05-001", 6, "Short stub."),
            _row("03-001", 7, EN),
        ])
        rows, dropped = hs.load_paragraphs(bank, ("05",))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["doc_id"], "05-001")
        self.assertEqual(dropped["table_or_textbox"], 2)
        self.assertEqual(dropped["reference_or_affiliation"], 1)
        self.assertEqual(dropped["too_short"], 2)
        self.assertEqual(dropped["doc_prefix"], 1)

    def _case_heading_row_survives_the_length_floor(self):
        bank = _write_bank([_row("05-001", 1, "材料与方法"), _row("05-001", 2, ZH)])
        rows, dropped = hs.load_paragraphs(bank, ("05",))
        self.assertEqual(rows[0]["heading"], "Methods")
        self.assertEqual(dropped["too_short"], 0)
    def test_paragraph_filter_contract_contract(self) -> None:
        for label, case in (
            ("test_table_textbox_reference_and_short_rows_are_dropped", self._case_table_textbox_reference_and_short_rows_are_dropped),
            ("test_heading_row_survives_the_length_floor", self._case_heading_row_survives_the_length_floor),
        ):
            with self.subTest(label):
                case()



class WindowContract(unittest.TestCase):
    def _case_chinese_windows_start_at_three_characters(self):
        windows = list(hs.zh_phrases(ZH))
        self.assertTrue(windows)
        self.assertTrue(all(len(item) >= 3 for item in windows))
        self.assertTrue(all(hs.CJK.search(item) for item in windows))

    def _case_short_chinese_sentence_yields_nothing(self):
        self.assertEqual(list(hs.zh_phrases("结果")), [])
    def test_window_contract_contract(self) -> None:
        for label, case in (
            ("test_chinese_windows_start_at_three_characters", self._case_chinese_windows_start_at_three_characters),
            ("test_short_chinese_sentence_yields_nothing", self._case_short_chinese_sentence_yields_nothing),
        ):
            with self.subTest(label):
                case()



class CollapseContract(unittest.TestCase):
    def _case_longer_span_absorbs_fragment_within_tolerance(self):
        kept = hs.collapse({"研究方案": (100, 50), "研究方案的": (96, 49)})
        self.assertEqual(list(kept), ["研究方案的"])

    def _case_unrelated_spans_survive(self):
        kept = hs.collapse({"研究方案": (100, 50), "临床特征": (40, 20)})
        self.assertIn("研究方案", kept)
        self.assertIn("临床特征", kept)

    def _case_english_requires_identical_counts(self):
        kept = hs.collapse({"the training cohort": (20, 10), "training cohort": (18, 9)})
        self.assertIn("training cohort", kept)
    def test_collapse_contract_contract(self) -> None:
        for label, case in (
            ("test_longer_span_absorbs_fragment_within_tolerance", self._case_longer_span_absorbs_fragment_within_tolerance),
            ("test_unrelated_spans_survive", self._case_unrelated_spans_survive),
            ("test_english_requires_identical_counts", self._case_english_requires_identical_counts),
        ):
            with self.subTest(label):
                case()



class EndToEndContract(unittest.TestCase):
    def _case_counts_and_top_section(self):
        bank = _write_bank([
            _row("05-001", 1, "Methods"),
            _row("05-001", 2, EN),
            _row("05-001", 3, EN),
            _row("05-002", 1, "Methods"),
            _row("05-002", 2, EN),
        ])
        rows, _dropped = hs.load_paragraphs(bank, ("05",))
        hs.assign_sections(rows)
        occurrences, presence, sections, docs_per_section = hs.collect(rows)
        table = hs.ranked(occurrences, presence, sections, min_docs=2, min_count=2,
                          limit=10, bans=[])
        self.assertTrue(table)
        docs, count, _phrase, section, banned = table[0]
        self.assertEqual(docs, 2)
        self.assertEqual(count, 3)
        self.assertEqual(section, "Methods")
        self.assertFalse(banned)
        self.assertEqual(set(docs_per_section), {"Methods"})

    def _case_ban_flag_is_annotated_not_removed(self):
        rows = [{"doc_id": "05-001", "pidx": 1, "heading": None, "zh": False,
                 "text": "This is a novel approach to the problem of staging."}]
        hs.assign_sections(rows)
        occurrences, presence, sections, _docs = hs.collect(rows)
        table = hs.ranked(occurrences, presence, sections, min_docs=1, min_count=1,
                          limit=50, bans=["novel"])
        flagged = [item for item in table if item[4]]
        self.assertTrue(flagged)
        self.assertTrue(all("novel" in item[2] for item in flagged))
    def test_end_to_end_contract_contract(self) -> None:
        for label, case in (
            ("test_counts_and_top_section", self._case_counts_and_top_section),
            ("test_ban_flag_is_annotated_not_removed", self._case_ban_flag_is_annotated_not_removed),
        ):
            with self.subTest(label):
                case()
