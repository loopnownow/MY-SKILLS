
"""Language lint contract (vocabulary, sections, constructions).

Merged from: `test_style_lint.py`.
"""
from __future__ import annotations

from pathlib import Path
import ast
import contextlib
import importlib.util
import io
import json
import os
import re
import tempfile
import unittest
import yaml

from tests.support import (
    GATES,
    ONE,
    ROOT,
    codes_root,
    require_resolved,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("SKILLS_ROOT", str(REPO_ROOT))  # the linter reads the ban list from here


def _resolve_script() -> Path | None:
    """The linter lives in MY-CODES (t1521u P3); resolve {CODES} from lab-paths."""
    root = codes_root()
    if root is None:
        return None
    hit = root / "tools" / "orchestrator" / "style_lint.py"
    return hit if hit.is_file() else None


SCRIPT_PATH = require_resolved(
    _resolve_script(), "MY-CODES tools/orchestrator/style_lint.py ({CODES})"
)
BAN_TERMS_PATH = REPO_ROOT / "05_manuscript" / "base" / "vocab" / "L1" / "ban-terms.yaml"
ALLOWED_IMPORTS = {"argparse", "copy", "json", "os", "re", "sys", "pathlib"}
FILLER = "We studied a cohort of patients with cirrhosis and recorded outcomes over two years."
DECIDED_AI_WORDS = ("robust", "landscape", "leverage")
def _load_module():
    spec = importlib.util.spec_from_file_location("style_lint_under_test", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
sl = _load_module()
def doc(section, body):
    """Build a one-section markdown document; FILLER is appended so the text is long enough."""
    return "## %s\n\n%s %s\n" % (section, body, FILLER)
def failed(result, group):
    return result["groups"][group]["failed"]
def terms(result, group):
    return [h["term"] for h in result["groups"][group]["hits"]]
def _ban_terms():
    data = yaml.safe_load(BAN_TERMS_PATH.read_text(encoding="utf-8-sig"))
    return data

class VocabularyTests(unittest.TestCase):
    def _case_decided_words_are_flagged(self):
        # robust / landscape / leverage: must-hit in every inflection we list
        for sentence in ("This is a robust model.", "The model was robustly validated.",
                         "The immune landscape differed.", "Landscapes vary by cohort.",
                         "We leveraged prior data.", "This leverages prior data.",
                         "Leveraging prior data helps."):
            with self.subTest(sentence=sentence):
                self.assertTrue(failed(sl.lint(doc("Discussion", sentence)), "vocabulary"))

    def _case_robustness_is_not_flagged(self):
        # must-stay-clean: "feature robustness" is standard radiomics terminology
        r = sl.lint(doc("Discussion", "Feature robustness was assessed with the ICC."))
        self.assertFalse(failed(r, "vocabulary"))

    def _case_attenuated_is_flagged_attenuation_is_not(self):
        # must-hit: the AI verb; must-stay-clean: the imaging noun
        for sentence in ("The association was attenuated.",
                         "Adjustment did attenuate the estimate.",
                         "Attenuating the effect did not change the AUC."):
            with self.subTest(sentence=sentence):
                self.assertTrue(failed(sl.lint(doc("Discussion", sentence)), "vocabulary"))
        clean = sl.lint(doc("Discussion", "Attenuation correction was applied before reconstruction."))
        self.assertFalse(failed(clean, "vocabulary"))

    def _case_near_misses_stay_clean(self):
        for sentence in ("Delivery of care improved.", "The lever arm was measured.",
                         "The landscaper arrived.", "Realistic estimates were used."):
            with self.subTest(sentence=sentence):
                self.assertFalse(failed(sl.lint(doc("Discussion", sentence)), "vocabulary"))

    def _case_classic_tells(self):
        for sentence in ("We delved into the data.", "It is worth noting that P was small.",
                         "It\u2019s important to note the limits.", "A rich tapestry emerged.",
                         "This underscores the need.", "That being said, we agree."):
            with self.subTest(sentence=sentence):
                self.assertTrue(failed(sl.lint(doc("Discussion", sentence)), "vocabulary"))

    def _case_decided_words_are_in_config_and_config_is_sane(self):
        for word in DECIDED_AI_WORDS:
            self.assertTrue(any(re.search(r"\b(?:%s)\b" % p, word, re.I)
                                for p in sl.CONFIG["VOCAB_ALWAYS"]),
                            "%s must stay in VOCAB_ALWAYS" % word)
        for p in sl.CONFIG["VOCAB_ALWAYS"] + sl.CONFIG["VOCAB_LIMITED"]:
            re.compile(p)                                    # every fragment compiles
        self.assertFalse(set(sl.CONFIG["VOCAB_ALWAYS"]) & set(sl.CONFIG["VOCAB_LIMITED"]))
        self.assertLessEqual(sl.CONFIG["PASS_SCORE"], len(sl.GROUPS))

    def _case_limited_words_fine_once_not_twice(self):
        self.assertFalse(failed(sl.lint(doc("Discussion", "This is compelling.")), "vocabulary"))
        self.assertTrue(failed(sl.lint(doc("Discussion", "This is compelling. That is compelling.")),
                               "vocabulary"))

    def _case_limited_words_total_cap(self):
        three = doc("Discussion", "It is compelling. It is innovative. It is meticulous.")
        four = doc("Discussion", "It is compelling. It is innovative. It is meticulous. It is a journey.")
        self.assertFalse(failed(sl.lint(three), "vocabulary"))
        self.assertTrue(failed(sl.lint(four), "vocabulary"))

    def _case_allow_phrases_exempt_a_term_of_art(self):
        text = doc("Discussion", "A high-leverage point was excluded.")
        self.assertTrue(failed(sl.lint(text), "vocabulary"))                       # default: flagged
        r = sl.lint(text, {"ALLOW_PHRASES": ["high-leverage point"]})
        self.assertFalse(failed(r, "vocabulary"))
    def test_vocabulary_tests_contract(self) -> None:
        for label, case in (
            ("test_decided_words_are_flagged", self._case_decided_words_are_flagged),
            ("test_robustness_is_not_flagged", self._case_robustness_is_not_flagged),
            ("test_attenuated_is_flagged_attenuation_is_not", self._case_attenuated_is_flagged_attenuation_is_not),
            ("test_near_misses_stay_clean", self._case_near_misses_stay_clean),
            ("test_classic_tells", self._case_classic_tells),
            ("test_decided_words_are_in_config_and_config_is_sane", self._case_decided_words_are_in_config_and_config_is_sane),
            ("test_limited_words_fine_once_not_twice", self._case_limited_words_fine_once_not_twice),
            ("test_limited_words_total_cap", self._case_limited_words_total_cap),
            ("test_allow_phrases_exempt_a_term_of_art", self._case_allow_phrases_exempt_a_term_of_art),
        ):
            with self.subTest(label):
                case()

class SectionScopeTests(unittest.TestCase):
    def _case_methods_and_results_are_skipped(self):
        text = ("## Methods\n\nWe used a robust regression and leveraged prior data.\n\n"
                "## Results\n\nThe landscape of features was robust.\n\n"
                "## Discussion\n\n%s\n" % FILLER)
        r = sl.lint(text)
        self.assertFalse(failed(r, "vocabulary"))
        self.assertIn("methods", r["skipped_sections"])

    def _case_same_words_in_discussion_are_flagged(self):
        self.assertTrue(failed(sl.lint(doc("Discussion", "We used a robust regression.")), "vocabulary"))

    def _case_subheading_inherits_parent_mode(self):
        skip = ("## Methods\n\n### Statistical analysis\n\nWe used robust regression.\n\n"
                "## Discussion\n\n%s\n" % FILLER)
        self.assertFalse(failed(sl.lint(skip), "vocabulary"))            # stays skipped
        scan = "## Discussion\n\n### Limitations\n\nThis was robust. %s\n" % FILLER
        self.assertTrue(failed(sl.lint(scan), "vocabulary"))             # stays scanned

    def _case_bare_and_numbered_headings(self):
        text = "2. Methods\n\nA robust regression was used.\n\nDiscussion\n\n%s\n" % FILLER
        self.assertFalse(failed(sl.lint(text), "vocabulary"))

    def _case_no_headings_scans_everything_with_warning(self):
        r = sl.lint("This is a robust model. " + FILLER)
        self.assertTrue(failed(r, "vocabulary"))
        self.assertTrue(r["warnings"])

    def _case_code_fences_tables_and_inline_code_are_ignored(self):
        text = ("## Discussion\n\n```\nrobust leverage landscape\n```\n\n"
                "| robust | leverage |\n\nUse `robust` here. %s\n" % FILLER)
        self.assertFalse(failed(sl.lint(text), "vocabulary"))
    def test_section_scope_tests_contract(self) -> None:
        for label, case in (
            ("test_methods_and_results_are_skipped", self._case_methods_and_results_are_skipped),
            ("test_same_words_in_discussion_are_flagged", self._case_same_words_in_discussion_are_flagged),
            ("test_subheading_inherits_parent_mode", self._case_subheading_inherits_parent_mode),
            ("test_bare_and_numbered_headings", self._case_bare_and_numbered_headings),
            ("test_no_headings_scans_everything_with_warning", self._case_no_headings_scans_everything_with_warning),
            ("test_code_fences_tables_and_inline_code_are_ignored", self._case_code_fences_tables_and_inline_code_are_ignored),
        ):
            with self.subTest(label):
                case()

class ConstructionTests(unittest.TestCase):
    def _case_not_just_x_but_y(self):
        self.assertTrue(failed(sl.lint(doc("Discussion", "It's not just a tool, it's a method.")),
                               "constructions"))
        self.assertTrue(failed(sl.lint(doc("Discussion", "This is not merely a score but a map.")),
                               "constructions"))

    def _case_not_only_but_also_stays_clean(self):
        # ordinary academic parallelism
        r = sl.lint(doc("Discussion", "It reduced mortality not only in adults but also in children."))
        self.assertFalse(failed(r, "constructions"))

    def _case_more_than_just(self):
        self.assertTrue(failed(sl.lint(doc("Discussion", "It is more than just a score.")),
                               "constructions"))

    def _case_thats_where_x_comes_in(self):
        self.assertTrue(failed(sl.lint(doc("Discussion", "That's where radiomics comes in.")),
                               "constructions"))

    def _case_stacked_hedge_vs_calibrated_hedge(self):
        self.assertTrue(failed(sl.lint(doc("Discussion", "This may potentially explain it.")),
                               "constructions"))
        self.assertTrue(failed(sl.lint(doc("Discussion", "This could possibly explain it.")),
                               "constructions"))
        # a single calibrated hedge is house style and must stay clean
        self.assertFalse(failed(sl.lint(doc("Discussion", "This may be associated with the outcome.")),
                                "constructions"))
        self.assertFalse(failed(sl.lint(doc("Discussion", "These data suggest a possible link.")),
                                "constructions"))

    def _case_self_answering_question(self):
        self.assertTrue(failed(sl.lint(doc("Discussion", "The result? Faster reads.")), "constructions"))
        self.assertFalse(failed(sl.lint(doc("Discussion", "The result was significant.")), "constructions"))
    def test_construction_tests_contract(self) -> None:
        for label, case in (
            ("test_not_just_x_but_y", self._case_not_just_x_but_y),
            ("test_not_only_but_also_stays_clean", self._case_not_only_but_also_stays_clean),
            ("test_more_than_just", self._case_more_than_just),
            ("test_thats_where_x_comes_in", self._case_thats_where_x_comes_in),
            ("test_stacked_hedge_vs_calibrated_hedge", self._case_stacked_hedge_vs_calibrated_hedge),
            ("test_self_answering_question", self._case_self_answering_question),
        ):
            with self.subTest(label):
                case()

class DashTests(unittest.TestCase):
    def _case_two_em_dashes_in_one_sentence(self):
        self.assertTrue(failed(sl.lint(doc("Discussion", "The model \u2014 trained early \u2014 failed.")),
                               "dash_cadence"))

    def _case_single_em_dash_fails(self):
        self.assertTrue(failed(sl.lint(doc("Discussion", "The model \u2014 trained early failed.")),
                               "dash_cadence"))

    def _case_dashes_in_separate_sentences_still_fail(self):
        # zero tolerance: any sentence with an em-dash fails the group
        self.assertTrue(failed(sl.lint(doc("Discussion", "One \u2014 aside. Two \u2014 aside.")),
                               "dash_cadence"))

    def _case_en_dash_ranges_are_allowed(self):
        # owner t1683u 2026-11-06: U+2013 allowed for ranges (reverses 2026-10-30).
        # MY-CODES style_lint allows U+2013 as well (t1684u); a regression there must
        # fail this contract, so there is no skip branch.
        r = sl.lint(doc("Discussion", "Lesions of 5\u201310 mm and 20\u201330 mm were seen."))
        self.assertFalse(failed(r, "dash_cadence"))

    def _case_ascii_hyphen_ranges_are_fine(self):
        r = sl.lint(doc("Discussion", "Lesions of 5-10 mm and 20-30 mm were seen."))
        self.assertFalse(failed(r, "dash_cadence"))
    def test_dash_tests_contract(self) -> None:
        for label, case in (
            ("test_two_em_dashes_in_one_sentence", self._case_two_em_dashes_in_one_sentence),
            ("test_single_em_dash_fails", self._case_single_em_dash_fails),
            ("test_dashes_in_separate_sentences_still_fail", self._case_dashes_in_separate_sentences_still_fail),
            ("test_en_dash_ranges_are_allowed", self._case_en_dash_ranges_are_allowed),
            ("test_ascii_hyphen_ranges_are_fine", self._case_ascii_hyphen_ranges_are_fine),
        ):
            with self.subTest(label):
                case()

class TricolonTests(unittest.TestCase):
    FOUR = ("The model was faster, smarter, and better. The design was simple, clear, and useful. "
            "The tool is quick, cheap, and reliable. The method is stable, precise, and accurate.")

    def _case_four_triples_fail_three_pass(self):
        self.assertTrue(failed(sl.lint(doc("Discussion", self.FOUR)), "tricolon"))
        three = " ".join(self.FOUR.split(". ")[:3]) + "."
        self.assertFalse(failed(sl.lint(doc("Discussion", three)), "tricolon"))

    def _case_parenthetical_covariate_lists_are_not_counted(self):
        body = " ".join("Adjusted for covariates (age, sex, and bmi)." for _ in range(6))
        self.assertFalse(failed(sl.lint(doc("Discussion", body)), "tricolon"))

    def _case_acronym_lists_stay_clean(self):
        body = " ".join("We adjusted for age, sex, and BMI." for _ in range(6))
        self.assertFalse(failed(sl.lint(doc("Discussion", body)), "tricolon"))
    def test_tricolon_tests_contract(self) -> None:
        for label, case in (
            ("test_four_triples_fail_three_pass", self._case_four_triples_fail_three_pass),
            ("test_parenthetical_covariate_lists_are_not_counted", self._case_parenthetical_covariate_lists_are_not_counted),
            ("test_acronym_lists_stay_clean", self._case_acronym_lists_stay_clean),
        ):
            with self.subTest(label):
                case()

class GuardAndCliTests(unittest.TestCase):
    def run_main(self, argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = sl.main(argv)
        return code, out.getvalue(), err.getvalue()

    def _case_empty_and_blank_input_fail_closed(self):
        for bad in ("", "   \n\t ", None):
            with self.subTest(bad=bad):
                with self.assertRaises(sl.InputError):
                    sl.lint(bad)
        self.assertEqual(self.run_main(["--text", ""])[0], 2)

    def _case_only_skipped_sections_fail_closed(self):
        with self.assertRaises(sl.InputError):
            sl.lint("## Methods\n\n%s\n" % FILLER)

    def _case_non_english_text_fails_closed(self):
        chinese = "\u8fd9\u662f\u4e00\u4e2a\u7528\u4e8e\u6d4b\u8bd5\u7684\u4e2d\u6587\u6bb5\u843d\u3002" * 20
        with self.assertRaises(sl.InputError) as ctx:
            sl.lint("## Discussion\n\n%s %s\n" % (FILLER, chinese))
        self.assertIn("non-English", str(ctx.exception))

    def _case_bad_inputs_exit_2(self):
        self.assertEqual(self.run_main(["/no/such/file.md"])[0], 2)
        self.assertEqual(self.run_main([])[0], 2)
        self.assertEqual(self.run_main(["--text", doc("Discussion", "ok"), "--config", "/no/such.json"])[0], 2)

    def _case_unknown_config_key_is_an_error(self):
        with self.assertRaises(sl.InputError):
            sl.lint(doc("Discussion", "ok"), {"NOT_A_KEY": 1})

    def _case_config_file_override(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp) / "o.json"
            cfg.write_text(json.dumps({"ALLOW_PHRASES": ["robust regression"]}), encoding="utf-8")
            code, _, _ = self.run_main(["--text", doc("Discussion", "We used robust regression."),
                                        "--config", str(cfg)])
            self.assertEqual(code, 0)

    def _case_exit_codes_and_score(self):
        clean, dirty = doc("Discussion", "The cohort was small."), doc("Discussion", "A robust model.")
        self.assertEqual(self.run_main(["--text", clean])[0], 0)
        self.assertEqual(self.run_main(["--text", dirty])[0], 1)
        both = doc("Discussion", "A robust model. It is more than just a score.")
        r = sl.lint(both)
        self.assertEqual((r["score"], r["max_score"], r["passed"]), (2, 4, False))

    def _case_pass_score_is_configurable(self):
        r = sl.lint(doc("Discussion", "A robust model."), {"PASS_SCORE": 3})
        self.assertTrue(r["passed"])

    def _case_json_output_is_parseable(self):
        code, out, _ = self.run_main(["--text", doc("Discussion", "A robust model."), "--json"])
        self.assertEqual(code, 1)
        parsed = json.loads(out)
        self.assertEqual(parsed["groups"]["vocabulary"]["hits"][0]["term"], "robust")

    def _case_hits_carry_location(self):
        r = sl.lint("## Discussion\n\nLine one is fine here and long enough.\n\nA robust model.\n")
        hit = r["groups"]["vocabulary"]["hits"][0]
        self.assertEqual((hit["section"], hit["line"]), ("discussion", 5))
    def test_guard_and_cli_tests_contract(self) -> None:
        for label, case in (
            ("test_empty_and_blank_input_fail_closed", self._case_empty_and_blank_input_fail_closed),
            ("test_only_skipped_sections_fail_closed", self._case_only_skipped_sections_fail_closed),
            ("test_non_english_text_fails_closed", self._case_non_english_text_fails_closed),
            ("test_bad_inputs_exit_2", self._case_bad_inputs_exit_2),
            ("test_unknown_config_key_is_an_error", self._case_unknown_config_key_is_an_error),
            ("test_config_file_override", self._case_config_file_override),
            ("test_exit_codes_and_score", self._case_exit_codes_and_score),
            ("test_pass_score_is_configurable", self._case_pass_score_is_configurable),
            ("test_json_output_is_parseable", self._case_json_output_is_parseable),
            ("test_hits_carry_location", self._case_hits_carry_location),
        ):
            with self.subTest(label):
                case()

class PolicyTests(unittest.TestCase):
    def _case_script_is_offline_stdlib_only(self):
        tree = ast.parse(SCRIPT_PATH.read_text(encoding="utf-8"))
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(a.name.split(".")[0] for a in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        self.assertLessEqual(imported, ALLOWED_IMPORTS,
                             "unexpected imports: %s" % sorted(imported - ALLOWED_IMPORTS))

    def _case_script_never_writes_files(self):
        src = SCRIPT_PATH.read_text(encoding="utf-8")
        for needle in ("write_text", "write_bytes", "open(", "os.remove", "unlink"):
            self.assertNotIn(needle, src, "the linter reports; it must never modify files")

    def _case_vocab_is_not_hand_coded(self):
        src = SCRIPT_PATH.read_text(encoding="utf-8")
        self.assertIn("ban-terms.yaml", src)
        self.assertIn('"VOCAB_ALWAYS":[]', src.replace(" ", ""))
        self.assertNotIn('r"labell?ed"', src)
    def test_policy_tests_contract(self) -> None:
        for label, case in (
            ("test_script_is_offline_stdlib_only", self._case_script_is_offline_stdlib_only),
            ("test_script_never_writes_files", self._case_script_never_writes_files),
            ("test_vocab_is_not_hand_coded", self._case_vocab_is_not_hand_coded),
        ):
            with self.subTest(label):
                case()

class BanTermsAlwaysTests(unittest.TestCase):
    def _case_yaml_always_matches_linter_config(self):
        data = _ban_terms()
        always = [row["pattern"] for row in data["always"]]
        limited = [row["pattern"] for row in data["limited"]]
        self.assertEqual(always, sl.CONFIG["VOCAB_ALWAYS"])
        self.assertEqual(limited, sl.CONFIG["VOCAB_LIMITED"])
        self.assertEqual(data["limited_policy"]["per_term"], sl.CONFIG["TIER2_MAX_PER_TERM"])
        self.assertEqual(data["limited_policy"]["total"], sl.CONFIG["TIER2_MAX_TOTAL"])

    def _case_every_always_probe_fails_in_introduction(self):
        data = _ban_terms()
        self.assertGreaterEqual(len(data["always"]), 15)
        for row in data["always"]:
            probe = row["probe"]
            text = doc("Introduction", "This paragraph uses the term %s in academic prose." % probe)
            with self.subTest(probe=probe):
                code, out, err = GuardAndCliTests().run_main(["--text", text])
                self.assertEqual(code, 1, "always probe %r must fail style_lint (out=%r err=%r)"
                                 % (probe, out, err))
                r = sl.lint(text)
                self.assertTrue(failed(r, "vocabulary"), probe)

    def _case_intro_with_fifteen_hard_ban_terms_does_not_pass(self):
        data = _ban_terms()
        probes = [row["probe"] for row in data["always"][:15]]
        body = " ".join("The %s finding was reported." % p for p in probes)
        text = doc("Introduction", body)
        code, _, _ = GuardAndCliTests().run_main(["--text", text])
        self.assertEqual(code, 1)
        self.assertFalse(sl.lint(text)["passed"])
    def test_ban_terms_always_tests_contract(self) -> None:
        for label, case in (
            ("test_yaml_always_matches_linter_config", self._case_yaml_always_matches_linter_config),
            ("test_every_always_probe_fails_in_introduction", self._case_every_always_probe_fails_in_introduction),
            ("test_intro_with_fifteen_hard_ban_terms_does_not_pass", self._case_intro_with_fifteen_hard_ban_terms_does_not_pass),
        ):
            with self.subTest(label):
                case()

class AdvancedMarkdownControlCharTests(unittest.TestCase):
    """C0 controls are forbidden in 05/06 advanced markdown (tab/LF/CR allowed)."""

    ALLOWED = {0x09, 0x0A, 0x0D}

    def test_no_c0_controls_in_advanced_markdown(self):
        roots = (
            REPO_ROOT / "05_manuscript" / "advanced",
            REPO_ROOT / "06_review" / "advanced",
        )
        hits = []
        for root in roots:
            for path in sorted(root.rglob("*.md")):
                data = path.read_bytes()
                for i, byte in enumerate(data):
                    if byte < 0x20 and byte not in self.ALLOWED:
                        rel = path.relative_to(REPO_ROOT)
                        hits.append("%s offset %d U+%04X" % (rel.as_posix(), i, byte))
        self.assertEqual(hits, [], msg="\n".join(hits))


SEAT_ID = re.compile(r"\bA0[1-9]\b")
WORKSPACE_MARKERS = re.compile(
    r"Work-[AB]\b|A `base/`|B `base/`|\[A:[a-z-]+\]|\[B:[a-z-]+\]|"
    r"\bA-side\b|\bB-side\b|\bA file\b"
)
# Layering language left over from the retired A/B workspaces. "A/B" on its own is
# legitimate for reviewer sets, panel letters and grant score bands; these are not.
RETIRED_LAYER_FORMS = re.compile(
    r"\bA advanced\b|\bB advanced\b|\bA machines?\b|\bB machines?\b|"
    r"\bVoice A/B\b|\bA advanced/vocab\b"
)
BARE_AB = re.compile(r"\bA/B\b")
KEEP_FORMS = re.compile(r"Voice A/B|A/B/C|Reviewer A/B/C")
EXEMPT_LINES = re.compile(
    r"retired|Workspace-A|author \*\*A\*\*|executing seat name|funding only|可资助|不予|优先|scoring", re.I
)
AB_SUFFIXES = {".md", ".mmd", ".yaml", ".yml"}
AB_SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", "fixtures"}
AB_SKIP_FILES = {"VERSION.txt", "CHANGELOG.md"}


class RetiredWorkspaceVocabulary(unittest.TestCase):
    """Classes 1-3 of the A/B purge stay dead; Voice A/B and owner author A are keepers."""

    def test_no_retired_ab_workspace_vocabulary(self) -> None:
        hits: list[str] = []
        for path in sorted(ROOT.rglob("*")):
            if not path.is_file() or path.suffix.lower() not in AB_SUFFIXES:
                continue
            rel = path.relative_to(ROOT).as_posix()
            if rel.startswith("tests/") or rel in AB_SKIP_FILES:
                continue
            if set(path.relative_to(ROOT).parts) & AB_SKIP_DIRS:
                continue
            for line_no, line in enumerate(
                path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1
            ):
                if EXEMPT_LINES.search(line):
                    continue
                probe = KEEP_FORMS.sub("", line)
                found = (
                    SEAT_ID.findall(probe)
                    + WORKSPACE_MARKERS.findall(probe)
                    + BARE_AB.findall(probe)
                    + RETIRED_LAYER_FORMS.findall(probe)
                )
                if found:
                    hits.append(f"{rel}:{line_no}: {sorted(set(found))} :: {line.strip()[:70]}")
        self.assertEqual(
            hits, [],
            "retired A/B workspace vocabulary (seat ids A0N, Work-A/B, A `base/`, "
            "[A:...] tags, `A advanced`, A/B headings):\n" + "\n".join(hits[:30]),
        )
