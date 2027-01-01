from __future__ import annotations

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
