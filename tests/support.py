"""Shared fixtures for the contract test suite.

Config
------
ROOT / ONE / GATES : repository root, control-plane folder, gate table
read               : UTF-8-sig tolerant file reader

Run
---
    python -B -m unittest discover -s tests -v
"""
from __future__ import annotations

import os
import posixpath
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
ONE = ROOT / "00_orchestrator"
GATES = ROOT / "00_orchestrator" / "gates.md"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="ignore")


ALLOW_MISSING_SIBLINGS_ENV = "MY_SKILLS_ALLOW_MISSING_SIBLINGS"


def allow_missing_siblings() -> bool:
    """True only when MY_SKILLS_ALLOW_MISSING_SIBLINGS is set (partial checkout)."""
    return os.environ.get(ALLOW_MISSING_SIBLINGS_ENV, "").strip().lower() in (
        "1",
        "true",
        "yes",
    )


# --- Lab facility roots (the CI alias-gate blind spot) ----------------------
#
# The alias gate in `test_paths_resolve.py` skips an alias cite whenever the
# alias root does not exist. Every alias that points under one of these four
# facility trees is therefore unchecked on a GitHub runner, which has none of
# them. CI sets MY_SKILLS_MOCK_ROOT; those aliases are then repointed at a mock
# tree that `materialize_mock_root()` fills from the committed skeleton, so the
# gate really runs. On the lab machine the variable is unset and the live disks
# are used exactly as before.
MOCK_ROOT_ENV = "MY_SKILLS_MOCK_ROOT"
LAB_ROOT_SKELETON = ROOT / "tests" / "fixtures" / "lab-root-skeleton.txt"
FACILITY_ROOTS = ("_Library", "_DataBase", ".Del", ".Mem")
RULES_PATHS_ENV = "RULES_PATHS"
RULES_ROOT_ENV = "MY_RULES"


def rules_paths_file() -> Path:
    """The Rules alias SSOT (`{RULES}\\paths.yaml`).

    Resolution order: RULES_PATHS -> MY_RULES / RULES_ROOT root ->
    sibling checkout. A missing SSOT fails loud: there is no fallback copy.
    """
    direct = (os.environ.get(RULES_PATHS_ENV) or "").strip()
    if direct:
        p = Path(direct)
        if p.is_file():
            return p.resolve()
        raise AssertionError(f"{RULES_PATHS_ENV}={p} is not a file")
    for key in (RULES_ROOT_ENV, "RULES_ROOT"):
        raw = (os.environ.get(key) or "").strip()
        if not raw:
            continue
        base = Path(raw)
        for cand in (base / "paths.yaml", base):
            if cand.is_file():
                return cand.resolve()
        raise AssertionError(f"{key}={base} has no paths.yaml")
    sibling = ROOT.parent / "MY-RULES" / "paths.yaml"
    if sibling.is_file():
        return sibling.resolve()
    raise AssertionError(
        f"Rules alias SSOT not found: set {RULES_PATHS_ENV} or {RULES_ROOT_ENV} "
        f"to the MY-RULES checkout (looked at {sibling})"
    )


_ALIAS_REF = re.compile(r"\{([A-Za-z0-9_]+)\}")


def raw_lab_aliases() -> dict:
    """`paths.yaml` aliases exactly as committed (values may still hold {refs})."""
    path = rules_paths_file()
    return (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("aliases") or {}


def expand_aliases(aliases: dict | None = None) -> dict[str, str]:
    """Expand `{alias}` references inside alias values to a fixpoint."""
    aliases = raw_lab_aliases() if aliases is None else aliases
    resolved: dict[str, str] = {}

    def resolve(key: str, stack: tuple[str, ...] = ()) -> str:
        if key in resolved:
            return resolved[key]
        if key in stack:
            raise AssertionError(f"alias cycle: {' -> '.join((*stack, key))}")
        value = str(aliases.get(key, ""))

        def sub(match: re.Match) -> str:
            token = match.group(1)
            return resolve(token, (*stack, key)) if token in aliases else match.group(0)

        out = _ALIAS_REF.sub(sub, value)
        resolved[key] = out
        return out

    for name in aliases:
        resolve(name)
    return resolved


def lab_aliases() -> dict:
    """RULES `paths.yaml` aliases, expanded (no mocking)."""
    return expand_aliases()


def mock_root() -> Path | None:
    """The CI mock facility root, or None when the real lab disks are in use."""
    raw = os.environ.get(MOCK_ROOT_ENV, "").strip()
    return Path(raw) if raw else None


def facility_split(value: str, aliases: dict | None = None) -> tuple[str, str] | None:
    """Split an alias value into `(facility root name, path inside it)`.

    Returns None for aliases that live outside the four facility trees (git
    roots, MY-CODES, the lab workspace root itself), which CI checks for real.
    """
    aliases = lab_aliases() if aliases is None else aliases
    lab = str(aliases.get("lab_root", "")).replace("\\", "/").rstrip("/")
    if not lab:
        return None
    text = str(value).replace("\\", "/")
    for name in FACILITY_ROOTS:
        real = f"{lab}/{name}"
        if text == real:
            return name, ""
        if text.startswith(real + "/"):
            return name, text[len(real) + 1:]
    return None


def facility_aliases_raw() -> dict[str, str]:
    """Aliases whose live target sits under a facility root (the unchecked set)."""
    aliases = lab_aliases()
    return {
        key: str(value)
        for key, value in aliases.items()
        if facility_split(value, aliases) is not None
    }


def skeleton_sections() -> dict[str, list[str]]:
    """`{facility root: [path inside it, ...]}` from the committed skeleton."""
    sections: dict[str, list[str]] = {}
    current: str | None = None
    for line in LAB_ROOT_SKELETON.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            current = line[1:-1]
            sections.setdefault(current, [])
            continue
        if current is None:
            raise AssertionError(
                f"{LAB_ROOT_SKELETON.name}: entry outside a [root] section: {line!r}"
            )
        sections[current].append(line)
    unknown = sorted(set(sections) - set(FACILITY_ROOTS))
    if unknown:
        raise AssertionError(
            f"{LAB_ROOT_SKELETON.name}: unknown root section(s) {unknown}; "
            f"expected a subset of {list(FACILITY_ROOTS)}"
        )
    return sections


def materialize_mock_root() -> Path:
    """Create the facility mock root named by MY_SKILLS_MOCK_ROOT."""
    root = mock_root()
    if root is None:
        raise AssertionError(f"{MOCK_ROOT_ENV} is not set")
    for name, entries in skeleton_sections().items():
        base = root / name
        base.mkdir(parents=True, exist_ok=True)
        for entry in entries:
            target = base / entry.rstrip("/").replace("/", os.sep)
            if entry.endswith("/"):
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.touch(exist_ok=True)
    return root


def facility_aliases() -> dict:
    """Aliases for the alias gate, with facility targets repointed at the CI mock.

    Without MY_SKILLS_MOCK_ROOT this is `lab_aliases()` verbatim, so the lab
    machine keeps checking the real trees. With it set, every alias that points
    under a facility root is rewritten under the mock root at the same relative
    position, and the mock is materialized so the alias gate has something real
    to check those citations against.
    """
    aliases = lab_aliases()
    root = mock_root()
    if root is None:
        return aliases
    materialize_mock_root()
    out = dict(aliases)
    for key, value in aliases.items():
        split = facility_split(value, aliases)
        if split is None:
            continue
        name, sub = split
        out[key] = str(root / name / sub) if sub else str(root / name)
    return out


_BT = re.compile(r"`([^`\n]+)`")
_FENCE = re.compile(r"^```.*?^```", re.S | re.M)
_FACILITY_TOKEN = re.compile(r"\{([A-Za-z0-9_]+)\}([^\s`]*)")
# Placeholders rather than paths: `…` continuations and XX year/version slots are
# skipped by the alias gate itself, so they never belong in the skeleton.
_PLACEHOLDER = re.compile(r"[<>*?\[\]{}]")


def write_skeleton_from_lab_tree() -> list[str]:
    """Regenerate `tests/fixtures/lab-root-skeleton.txt` from the live lab tree.

    Maintenance helper, not a test. Run it on the lab machine after adding a
    citation under a facility root::

        python -c "from tests.support import write_skeleton_from_lab_tree as w; w()"

    It records only cites whose target really exists on disk (in the same
    sub-section the alias points at), so the skeleton can never be padded into
    existence. The generated order is stable: section per facility root, then
    directories sorted, then files sorted.
    """
    if mock_root() is not None:
        raise AssertionError(
            f"{MOCK_ROOT_ENV} is set; regenerate the skeleton against the real lab tree"
        )
    aliases = lab_aliases()
    buckets: dict[str, dict[str, set]] = {
        name: {"d": set(), "f": set()} for name in FACILITY_ROOTS
    }
    for path in sorted(ROOT.rglob("*.md")):
        if any(part in {".git", "__pycache__", ".pytest_cache"} for part in path.parts):
            continue
        if path.parts[0] == "tests":
            continue
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(("VERSION.txt", "CHANGELOG.md")):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for match in _BT.finditer(_FENCE.sub("", text)):
            token = match.group(1).strip()
            for alias in _FACILITY_TOKEN.finditer(token):
                key, rest = alias.group(1), alias.group(2)
                if key not in aliases:
                    continue
                split = facility_split(aliases[key], aliases)
                if split is None:
                    continue
                section, sub = split
                if (
                    not rest
                    or _PLACEHOLDER.search(rest)
                    or "…" in rest
                    or re.search(r"X{2,}", rest)
                ):
                    continue
                root = Path(str(aliases[key]).replace("\\", "/"))
                rel_target = rest.replace("\\", "/").lstrip("/")
                if not (root / rel_target).exists():
                    continue
                full = posixpath.normpath(
                    posixpath.join(sub, rel_target) if sub else rel_target
                ).replace("\\", "/").lstrip("/")
                if full in ("", "."):
                    continue
                buckets[section]["d" if (root / rel_target).is_dir() else "f"].add(full)
    # The alias table itself names facility targets (doc_glossary, doc_grants, ...).
    # The mock must carry them too, or an alias would point at a path that does not
    # exist and the gate would skip it exactly as before.
    for key, value in sorted(aliases.items()):
        split = facility_split(value, aliases)
        if split is None:
            continue
        name, sub = split
        if not sub:
            continue
        real = Path(str(value).replace("\\", "/"))
        if not real.exists():
            continue
        buckets[name]["d" if real.is_dir() else "f"].add(sub)
    lines = [
        "# Lab facility-root skeleton (mock roots for the CI alias gate).",
        "#",
        "# The four facility aliases (lib_root/doc_root, RAW, DEL, mem_root)",
        "# point at drive-letter trees a GitHub runner does not have. The alias gate in",
        "# test_paths_resolve.py skips a cite whenever its alias root is absent, so on CI",
        "# that gate used to pass without checking anything. CI sets MY_SKILLS_MOCK_ROOT",
        "# and tests/support.py repoints those aliases at a mock tree built from this file.",
        "#",
        "# Format: `[root]` section headers, then one repo-relative path per line; a",
        "# trailing `/` marks a directory, anything else a file. Parents are created.",
        "#",
        "# Regenerate on the lab machine after adding a citation under a facility root:",
        '#   python -c "from tests.support import write_skeleton_from_lab_tree as w; w()"',
        "# Only cites whose target really exists are recorded, and",
        "# test_paths_resolve.py::AliasGateIsLive::test_skeleton_entries_exist_on_lab_tree",
        "# re-asserts every entry against the live tree, so the skeleton cannot be padded",
        "# to fake CI green. A facility cite missing from this file reddens CI on purpose:",
        "# either the cite is wrong, or the path is real and belongs here.",
    ]
    for name in FACILITY_ROOTS:
        lines += ["", f"[{name}]"]
        lines += [d + "/" for d in sorted(x for x in buckets[name]["d"] if x)]
        lines += [
            f for f in sorted(buckets[name]["f"]) if f not in buckets[name]["d"]
        ]
    out = "\n".join(lines) + "\n"
    LAB_ROOT_SKELETON.write_bytes(out.encode("utf-8"))
    return lines


def require_resolved(value, what: str, hint: str = ""):
    """Return `value` when resolved; skip only on an explicit partial checkout.

    Default is fail: a missing MY-CODES tool or sibling checkout must redden the
    suite, never go green as a silent skip.
    """
    if value is not None:
        return value
    if allow_missing_siblings():
        raise unittest.SkipTest(f"{what} absent (allowed by {ALLOW_MISSING_SIBLINGS_ENV})")
    raise AssertionError(
        f"{what} not found{hint}; clone the sibling repo or set "
        f"{ALLOW_MISSING_SIBLINGS_ENV}=1 only on a partial checkout"
    )


def codes_root() -> Path | None:
    """MY-CODES root: `paths.yaml` `{CODES}` if that tree exists, else the sibling clone.

    Live aliases may name `{github_root}` before the disk cutover; sibling lookup
    must still find the current checkout (ROOT.parent / MY-CODES).
    """
    raw = str(lab_aliases().get("CODES") or "").strip()
    if raw:
        path = Path(raw)
        if path.is_dir():
            return path
    sibling = ROOT.parent / "MY-CODES"
    if sibling.is_dir():
        return sibling
    return None
