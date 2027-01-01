"""Writing-reference contracts: claim map, study type, figure/table plan, style QC, method alignment, intake brief.

Merged from test_claim_map.py, test_study_type.py, test_figure_table_plan.py,
test_style_qc_metrics.py, test_method_experiment_align.py, and test_intake_brief.py.
The repeated file-exists checks and repeated not-a-new-fine-id checks are one check each.
"""
from __future__ import annotations

import unittest

import yaml

from tests.support import ONE, ROOT

WRITE = ROOT / "05_manuscript" / "base" / "write-paper"
REFS = WRITE / "references"
CLAIM_MAP = REFS / "claim-map.md"
STUDY_TYPE = REFS / "study-type.md"
PLAN = REFS / "figure-table-plan.md"
ALIGN = REFS / "method-experiment-align.md"
BRIEF = REFS / "intake-brief.md"
STYLE_QC = ROOT / "05_manuscript" / "qc" / "style-qc" / "style-qc.md"
SCORECARDS = ROOT / "05_manuscript" / "qc" / "style-qc" / "scorecards.md"
QC_README = ROOT / "05_manuscript" / "qc" / "README.md"
WRITE_PAPER_MODULE = WRITE / "MODULE.md"
WRITE_PAPER_SKILL = WRITE / "SKILL.md"
EVIDENCE = REFS / "evidence.md"
ROUTE = ROOT / "05_manuscript" / "route.md"
HANDOFF = ROOT / "05_manuscript" / "handoff.md"
METHODS = WRITE / "radiology-writing" / "methods.md"
RESULTS = WRITE / "radiology-writing" / "results.md"
RESULT_TO_CLAIM = ROOT / "05_manuscript" / "qc" / "result-to-claim.md"


def _missing_tokens(path, required, lower=True):
    text = path.read_text(encoding="utf-8")
    hay = text.lower() if lower else text
    return [item for item in required if item not in hay]


def _missing_pointers(needle, sources):
    return [
        label
        for label, path in sources.items()
        if needle not in path.read_text(encoding="utf-8")
    ]


class WritingReferenceContract(unittest.TestCase):
    def _case_reference_files_exist(self) -> None:
        missing = [
            path.relative_to(ROOT).as_posix()
            for path in (CLAIM_MAP, STUDY_TYPE, PLAN, ALIGN, BRIEF, STYLE_QC)
            if not path.is_file()
        ]
        self.assertEqual(missing, [], "missing writing-reference files: " + ", ".join(missing))

    def _case_claim_map_hard_constraints_and_boundary_are_stated(self) -> None:
        required = (
            "weaken", "qualify", "delete", "invent", "locked", "mechanism", "clinical",
            "not a qc gate", "result-to-claim", "paper-claim-audit-gate",
            "claim-number-align", "evidence.md",
        )
        missing = _missing_tokens(CLAIM_MAP, required)
        self.assertEqual(missing, [], "claim-map.md missing required tokens")
        text = CLAIM_MAP.read_text(encoding="utf-8")
        self.assertIn("must **not** emit", text)
        self.assertIn("RESULT_TO_CLAIM.json", text)

    def _case_study_type_coarse_classes_and_hard_constraints_are_stated(self) -> None:
        required = (
            "observational", "diagnostic or prognostic model", "radiomics", "mechanism",
            "associated with", "internal validation", "external validation",
            "clinical utility", "auc", "clinical benefit", "locked", "do not guess",
            "do not invent", "strobe", "tripod", "stard", "claim",
            "not a second router", "claim-map.md",
        )
        missing = _missing_tokens(STUDY_TYPE, required)
        self.assertEqual(missing, [], "study-type.md missing required tokens")

    def _case_figure_table_plan_hard_constraints_and_seat_split_are_stated(self) -> None:
        required = (
            "serves claim", "awaiting data", "do not simulate", "locked", "do not invent",
            "plot-figures", "claim-map.md", "not a qc gate", "why a display is needed",
        )
        missing = _missing_tokens(PLAN, required)
        self.assertEqual(missing, [], "figure-table-plan.md missing required tokens")

    def _case_method_experiment_align_hard_constraints_and_two_way_check_are_stated(self) -> None:
        required = (
            "not a qc gate", "two-way check", "pre-stated reason", "corresponding method",
            "traced to an analysis described in methods",
            "traced to results or to verified literature",
            "was not described in methods", "exploratory analysis", "confirmatory",
            "feature selection", "data leakage", "internal validation", "external validation",
            "do not invent", "user-locked", "unperformed step", "result-to-claim.md",
            "reporting-guideline-route.md", "ml-experiment-checklist.md",
        )
        missing = _missing_tokens(ALIGN, required)
        self.assertEqual(missing, [], "method-experiment-align.md missing required tokens")

    def _case_intake_brief_thin_summary_and_hard_constraints_are_stated(self) -> None:
        required = (
            "not a qc gate", "not a new form", "research question", "study type",
            "main claims", "data / analyses in hand", "figure / table constraints",
            "locked decisions", "missing / unverified", "do not fill a gap by guessing",
            "do not invent", "user-locked", "unperformed step", "study-type.md",
            "claim-map.md", "figure-table-plan.md",
        )
        missing = _missing_tokens(BRIEF, required)
        self.assertEqual(missing, [], "intake-brief.md missing required tokens")

    def _case_entry_and_route_pointers(self) -> None:
        checks = {
            "claim-map.md": {
                "write-paper MODULE.md": WRITE_PAPER_MODULE,
                "write-paper SKILL.md": WRITE_PAPER_SKILL,
                "evidence.md": EVIDENCE,
                "route.md": ROUTE,
            },
            "study-type.md": {
                "write-paper MODULE.md": WRITE_PAPER_MODULE,
                "write-paper SKILL.md": WRITE_PAPER_SKILL,
                "route.md": ROUTE,
            },
            "figure-table-plan.md": {
                "write-paper MODULE.md": WRITE_PAPER_MODULE,
                "write-paper SKILL.md": WRITE_PAPER_SKILL,
                "route.md": ROUTE,
                "claim-map.md": CLAIM_MAP,
            },
            "method-experiment-align.md": {
                "write-paper MODULE.md": WRITE_PAPER_MODULE,
                "write-paper SKILL.md": WRITE_PAPER_SKILL,
                "methods.md": METHODS,
                "results.md": RESULTS,
                "route.md": ROUTE,
                "claim-map.md": CLAIM_MAP,
                "study-type.md": STUDY_TYPE,
                "result-to-claim.md": RESULT_TO_CLAIM,
            },
            "intake-brief.md": {
                "write-paper MODULE.md": WRITE_PAPER_MODULE,
                "write-paper SKILL.md": WRITE_PAPER_SKILL,
                "route.md": ROUTE,
                "handoff.md": HANDOFF,
                "claim-map.md": CLAIM_MAP,
                "study-type.md": STUDY_TYPE,
            },
        }
        missing = []
        for needle, sources in checks.items():
            for label in _missing_pointers(needle, sources):
                missing.append(needle + " pointer missing in " + label)
        self.assertEqual(missing, [], "\n".join(missing))

    def _case_route_says_not_a_second_router(self) -> None:
        text = ROUTE.read_text(encoding="utf-8").lower()
        self.assertIn("study-type.md", text)
        self.assertIn("not a second router", text)

    def _case_style_qc_not_a_second_scoring_system(self) -> None:
        text = STYLE_QC.read_text(encoding="utf-8")
        lowered = text.lower()
        self.assertIn("not a second scoring system", lowered)
        self.assertIn("pass", lowered)
        self.assertIn("warn", lowered)
        self.assertIn("fail-soft", lowered)
        self.assertIn("QCV-SCORE-1", text)
        self.assertIn("QCV-SCORE-2", text)
        cards = SCORECARDS.read_text(encoding="utf-8").lower()
        self.assertIn("same pass / warn / fail-soft", cards)
        self.assertIn("do not add a third scorecard", cards)

    def _case_style_qc_locatable_metrics_and_issue_rows_are_stated(self) -> None:
        required = (
            "qcv-len-2", "qcv-conn-1", "qcv-abbr-1", "qcv-num-1", "qcv-num-5",
            "p < 0.001", "qcv-rep-1", "sentence-pattern repetition", "template phrases",
            "abbreviation", "auc format", "vocabulary over-repetition",
            "id | location | type | excerpt | reason | direction | verdict",
            "do not import an external", "labeled", "locked",
        )
        missing = _missing_tokens(STYLE_QC, required)
        self.assertEqual(missing, [], "style-qc.md missing locatable-metric tokens")

    def _case_style_qc_section_differences_and_no_blanket_limitation_ban(self) -> None:
        required = (
            "qcv-sec-1", "qcv-sec-2", "qcv-sec-3", "front-load a mechanism",
            "prior evidence", "proven clinical benefit",
            "do not impose a blanket ban on limitations",
        )
        missing = _missing_tokens(STYLE_QC, required)
        self.assertEqual(missing, [], "style-qc.md missing section-difference tokens")

    def _case_style_qc_human_judgement_is_not_auto_verdict(self) -> None:
        required = (
            "do not auto-assign", "whether the argument actually holds",
            "scientifically reasonable", "tone is too strong", "factually accurate",
            "target journal",
        )
        missing = _missing_tokens(STYLE_QC, required)
        self.assertEqual(missing, [], "style-qc.md missing human-judgement tokens")

    def _case_style_qc_readme_still_points_at_existing_style_qc(self) -> None:
        readme = QC_README.read_text(encoding="utf-8")
        self.assertIn("style-qc/style-qc.md", readme)
        self.assertIn("not a second score", readme.lower())

    def _case_writing_references_are_not_new_fine_ids(self) -> None:
        registry = yaml.safe_load((ONE / "registry.yaml").read_text(encoding="utf-8")) or {}
        ids = {row["id"] for row in registry.get("fine_ids") or [] if isinstance(row, dict)}
        banned = (
            "claim-map", "claim_map",
            "study-type", "study_type", "study-type-route",
            "figure-table-plan", "figure_table_plan",
            "style-metrics", "style_metrics", "style-qc-metrics",
            "method-experiment-align", "method_experiment_align", "method-experiment-alignment",
            "intake-brief", "intake_brief", "manuscript-intake-brief",
        )
        present = [item for item in banned if item in ids]
        self.assertEqual(present, [], "writing references registered as fine ids: " + ", ".join(present))
    def test_writing_reference_contract_contract(self) -> None:
        for label, case in (
            ("test_reference_files_exist", self._case_reference_files_exist),
            ("test_claim_map_hard_constraints_and_boundary_are_stated", self._case_claim_map_hard_constraints_and_boundary_are_stated),
            ("test_study_type_coarse_classes_and_hard_constraints_are_stated", self._case_study_type_coarse_classes_and_hard_constraints_are_stated),
            ("test_figure_table_plan_hard_constraints_and_seat_split_are_stated", self._case_figure_table_plan_hard_constraints_and_seat_split_are_stated),
            ("test_method_experiment_align_hard_constraints_and_two_way_check_are_stated", self._case_method_experiment_align_hard_constraints_and_two_way_check_are_stated),
            ("test_intake_brief_thin_summary_and_hard_constraints_are_stated", self._case_intake_brief_thin_summary_and_hard_constraints_are_stated),
            ("test_entry_and_route_pointers", self._case_entry_and_route_pointers),
            ("test_route_says_not_a_second_router", self._case_route_says_not_a_second_router),
            ("test_style_qc_not_a_second_scoring_system", self._case_style_qc_not_a_second_scoring_system),
            ("test_style_qc_locatable_metrics_and_issue_rows_are_stated", self._case_style_qc_locatable_metrics_and_issue_rows_are_stated),
            ("test_style_qc_section_differences_and_no_blanket_limitation_ban", self._case_style_qc_section_differences_and_no_blanket_limitation_ban),
            ("test_style_qc_human_judgement_is_not_auto_verdict", self._case_style_qc_human_judgement_is_not_auto_verdict),
            ("test_style_qc_readme_still_points_at_existing_style_qc", self._case_style_qc_readme_still_points_at_existing_style_qc),
            ("test_writing_references_are_not_new_fine_ids", self._case_writing_references_are_not_new_fine_ids),
        ):
            with self.subTest(label):
                case()



if __name__ == "__main__":
    unittest.main()