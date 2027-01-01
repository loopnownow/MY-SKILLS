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
