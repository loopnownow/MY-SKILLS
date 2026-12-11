#!/usr/bin/env python3
"""Build spec.html (single file, no external resources) from the spec and config.

Single source of truth:
  * rules, tables, comment example  <- Lab-STE-SPEC.md
  * thresholds, profiles, slots     <- config.yaml
  * latest change notes             <- CHANGELOG.md
Run from anywhere:  python tools/build_spec_html.py
Needs PyYAML:       pip install pyyaml
"""
import html
import re
from pathlib import Path

import yaml

# ---------------- CONFIG ----------------
ROOT = Path(__file__).resolve().parent.parent          # Lab-STE folder
SPEC = ROOT / "Lab-STE-SPEC.md"
CONFIG = ROOT / "config.yaml"
CHANGELOG = ROOT / "CHANGELOG.md"
OUT = ROOT / "spec.html"
PAGE_TITLE = "Lab-STE controlled-language spec"
# Rule groups shown as filter buttons: (key, label, id-prefix tuple)
GROUPS = [("all", "All", ()), ("en", "English EN", ("EN-",)), ("zh", "Chinese ZH", ("ZH-",)),
          ("cm", "Comment CM", ("CM-",)), ("ai", "De-AI", ("AI-",))]
# Fields shown on each rule card, in order.
FIELDS = ["语言 / 场景", "检测", "严重度", "正例", "反例", "豁免"]
# Short labels for the ordered process flow (step text, config key shown at right).
FLOW = [
    ("Input text", "manuscript / comment / model reply", ""),
    ("Select the profile", "take strength and enabled rules from the profile", "profiles"),
    ("Segment into sections and sentences, strip exempt blocks", "code, quotations, equations, number+unit", "exemptions"),
    ("Lock terms", "project table, default template, numerics, and quotations are marked as do-not-touch", "paths.term_lock*"),
    ("STE readability check", "EN-* / ZH-* / CM-01", "thresholds"),
    ("De-AI scan", "AI-L / AI-S / AI-D / AI-F", "thresholds.de_ai"),
    ("Conflict ruling", "decide by the fixed order", "conflict_order"),
    ("Rewrite", "change only what may be changed", ""),
]
# ---------------- END CONFIG ----------------

E = html.escape


# ---------- small markdown helpers ----------
def inline(s):
    """Escape, then render `code` and **bold**."""
    s = E(s.strip())
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)


def section(text, heading_regex):
    """Text of a '## ' section whose heading matches heading_regex."""
    m = re.search(rf"^##\s+{heading_regex}.*?$(.*?)(?=^##\s|\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


def tables(block):
    """All markdown tables in a block -> list of (header, rows)."""
    out, cur = [], []
    for line in block.splitlines() + [""]:
        if line.strip().startswith("|"):
            cur.append([c.strip() for c in line.strip().strip("|").split("|")])
        elif cur:
            if len(cur) >= 2:
                out.append((cur[0], [r for r in cur[2:]]))
            cur = []
    return out


def table_html(header, rows, cls=""):
    th = "".join(f"<th>{inline(h)}</th>" for h in header)
    body = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="scroll"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def parse_rules(text):
    """Return list of dicts: id, title, fields{...}."""
    rules = []
    for m in re.finditer(r"^###\s+([A-Z]+-[A-Z]*\d+)\s+(.+?)$(.*?)(?=^#{2,3}\s|\Z)", text, re.S | re.M):
        rid, title, body = m.group(1), m.group(2).strip(), m.group(3)
        fields = {}
        for fm in re.finditer(r"^-\s+\*\*(.+?)[：:]\*\*\s*(.*?)\s*$", body, re.M):
            fields[fm.group(1).strip()] = fm.group(2).strip()
        if rid == "CM-01":                                # example/counter-example sit below the entry
            fields.setdefault("语言 / 场景", fields.get("语言 / 场景", "zh"))
        rules.append({"id": rid, "title": title, "fields": fields})
    return rules


def meta(text, key):
    m = re.search(rf"\*\*{key}[：:]\*\*\s*(.+?)\s*$", text, re.M)
    return m.group(1).strip() if m else ""


# ---------- SVG builders ----------
def svg_flow():
    w, bx, bw, bh, gap, y0 = 860, 190, 330, 52, 26, 16
    parts, y = [], y0
    n = len(FLOW)
    for i, (title, sub, key) in enumerate(FLOW):
        parts.append(f'<rect class="box" x="{bx}" y="{y}" width="{bw}" height="{bh}" rx="8"/>')
        parts.append(f'<text class="t1" x="{bx + bw / 2}" y="{y + 22}" text-anchor="middle">{i + 1}. {E(title)}</text>')
        parts.append(f'<text class="t2" x="{bx + bw / 2}" y="{y + 40}" text-anchor="middle">{E(sub)}</text>')
        if key:
            parts.append(f'<text class="cfg" x="{bx + bw + 16}" y="{y + 32}">config: {E(key)}</text>')
        parts.append(f'<line class="ar" x1="{bx + bw / 2}" y1="{y + bh}" x2="{bx + bw / 2}" y2="{y + bh + gap}" marker-end="url(#a)"/>')
        y += bh + gap
    # decision diamond: semantic check
    cx, cy, dw, dh = bx + bw / 2, y + 48, 190, 48
    parts.append(f'<polygon class="dec" points="{cx},{cy - dh} {cx + dw},{cy} {cx},{cy + dh} {cx - dw},{cy}"/>')
    parts.append(f'<text class="t1" x="{cx}" y="{cy - 4}" text-anchor="middle">9. Recheck: semantics preserved?</text>')
    parts.append(f'<text class="t2" x="{cx}" y="{cy + 14}" text-anchor="middle">numbers, locked terms, and negations unchanged</text>')
    # loop back to rewrite (step 8)
    rewrite_y = y0 + (n - 1) * (bh + gap) + bh / 2
    lx = cx - dw - 36
    parts.append(f'<path class="ar" d="M{cx - dw},{cy} H{lx} V{rewrite_y} H{bx}" marker-end="url(#a)" fill="none"/>')
    parts.append(f'<text class="no" x="{lx - 6}" y="{cy - 8}" text-anchor="end">No: back to the rewrite</text>')
    parts.append(f'<text class="ok" x="{cx + 10}" y="{cy + dh + 22}">Yes</text>')
    parts.append(f'<line class="ar" x1="{cx}" y1="{cy + dh}" x2="{cx}" y2="{cy + dh + 30}" marker-end="url(#a)"/>')
    oy = cy + dh + 30
    parts.append(f'<rect class="box out" x="{bx}" y="{oy}" width="{bw}" height="{bh}" rx="8"/>')
    parts.append(f'<text class="t1" x="{cx}" y="{oy + 22}" text-anchor="middle">10. Output + verification metrics</text>')
    parts.append(f'<text class="t2" x="{cx}" y="{oy + 40}" text-anchor="middle">sentence length, term consistency, hit count, false-positive rate (§11)</text>')
    parts.append(f'<text class="cfg" x="{bx + bw + 16}" y="{oy + 32}">a failure counts as a conflict layer 1-2 failure</text>')
    h = oy + bh + 16
    return svg_wrap(w, h, "".join(parts), "Process flow")


def svg_conflict(order):
    labels = {"term_lock_and_numerics_and_citations": ("1", "term locks, numerics, statistics, quotations", "do not touch"),
              "factual_accuracy": ("2", "factual accuracy", "must not change the meaning or add or drop a negation"),
              "ste_readability": ("3", "STE readability rules", "sentence length, voice, one word one sense"),
              "de_ai": ("4", "de-AI rules", "decided last")}
    w, y, parts = 860, 14, []
    for i, key in enumerate(order):
        num, name, note = labels.get(key, (str(i + 1), key, ""))
        bw = 560 - i * 70
        parts.append(f'<rect class="box lv{i}" x="40" y="{y}" width="{bw}" height="44" rx="8"/>')
        parts.append(f'<text class="t1" x="58" y="{y + 27}">{num}. {E(name)}</text>')
        parts.append(f'<text class="t2" x="{40 + bw + 14}" y="{y + 27}">{E(note)}</text>')
        y += 56
    parts.append(f'<text class="cfg" x="40" y="{y + 12}">Priority decreases from top to bottom. config: conflict_order; the noun-repetition exemption applies only to registered terms (term_repeat_exemption).</text>')
    return svg_wrap(w, y + 28, "".join(parts), "Conflict priority")


def svg_slots(slots, example):
    names = {"location": "Location", "problem": "Problem", "basis": "Basis", "fix": "Suggested revision", "severity": "Severity"}
    parts_txt = [p.strip() for p in example.replace("\n", "").split("。") if p.strip()]
    w, parts, x, cw = 860, [], 20, 160
    for i, s in enumerate(slots):
        parts.append(f'<polygon class="box sl{i}" points="{x},12 {x + cw - 14},12 {x + cw},40 {x + cw - 14},68 {x},68 {x + 14},40"/>')
        parts.append(f'<text class="t1" x="{x + cw / 2}" y="46" text-anchor="middle">{i + 1}. {E(names.get(s, s))}</text>')
        txt = parts_txt[i] if i < len(parts_txt) else ""
        parts.append(f'<foreignObject x="{x}" y="78" width="{cw - 10}" height="70"><div xmlns="http://www.w3.org/1999/xhtml" class="slot-ex">{E(txt)}</div></foreignObject>')
        x += cw + 8
    return svg_wrap(w, 150, "".join(parts), "Five comment slots")


def svg_dict_flow():
    w = 860
    parts = []
    boxes = [(20, "word", "box"), (200, "In the project lock table?", "dec2"), (400, "In the default lock template?", "dec2"), (610, "In the approved dictionary?", "dec2")]
    for x, t, c in boxes:
        parts.append(f'<rect class="{c}" x="{x}" y="20" width="160" height="48" rx="8"/>')
        parts.append(f'<text class="t1" x="{x + 80}" y="49" text-anchor="middle">{E(t)}</text>')
    for i, (a, b) in enumerate([(180, 200), (360, 400), (560, 610)]):  # i=0: word -> first test
        parts.append(f'<line class="ar" x1="{a}" y1="44" x2="{b - 2}" y2="44" marker-end="url(#a)"/>')
        if i > 0:                                  # first arrow has no condition
            parts.append(f'<text class="no" x="{(a + b) / 2}" y="36" text-anchor="middle">No</text>')
    parts.append('<text class="ok" x="280" y="98" text-anchor="middle">a hit in any layer = registered</text>')
    parts.append('<line class="ar" x1="690" y1="68" x2="690" y2="108" marker-end="url(#a)"/>')
    parts.append('<text class="no" x="700" y="92">No</text>')
    parts.append('<rect class="box warn" x="520" y="110" width="330" height="52" rx="8"/>')
    parts.append('<text class="t1" x="685" y="132" text-anchor="middle">EN-L01 hit (should_fix)</text>')
    parts.append('<text class="t2" x="685" y="150" text-anchor="middle">change it to a registered word, or register it in a lock layer</text>')
    parts.append('<text class="cfg" x="20" y="150">Padding coverage with specialty synonyms is banned; adding a word to the approved dictionary requires a CHANGELOG note.</text>')
    return svg_wrap(w, 176, "".join(parts), "Word lookup flow")


def svg_wrap(w, h, inner, label):
    defs = ('<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            '<path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs>')
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{E(label)}" xmlns="http://www.w3.org/2000/svg">{defs}{inner}</svg>'


# ---------- page parts ----------
def rule_cards(rules):
    out = []
    for r in rules:
        grp = next((k for k, _, pre in GROUPS[1:] if r["id"].startswith(pre)), "other")
        rows = "".join(f"<dt>{E(k)}</dt><dd>{inline(r['fields'][k])}</dd>" for k in FIELDS if k in r["fields"])
        sev = r["fields"].get("严重度", "")
        badge = "must" if "must_fix" in sev else ("should" if "should_fix" in sev else "hint")
        out.append(f'<details class="rule" data-g="{grp}" data-text="{E((r["id"] + r["title"] + " ".join(r["fields"].values())).lower())}">'
                   f'<summary><span class="rid">{E(r["id"])}</span><span class="rt">{E(r["title"])}</span>'
                   f'<span class="bd {badge}">{badge}</span></summary><dl>{rows}</dl></details>')
    return "\n".join(out)


def thresholds_html(cfg):
    out = []
    names = {"en": "English en", "zh": "Chinese zh", "de_ai": "De-AI de_ai"}
    for grp, items in cfg["thresholds"].items():
        rows = "".join(f"<tr><td><code>{E(k)}</code></td><td>{E(str(v))}</td></tr>" for k, v in items.items())
        out.append(f'<div class="card"><h4>{E(names.get(grp, grp))}</h4><div class="scroll"><table><thead><tr><th>Key</th><th>Value</th></tr></thead><tbody>{rows}</tbody></table></div></div>')
    return '<div class="grid3">' + "".join(out) + "</div>"


def profiles_html(cfg):
    rows = []
    lvl = {"high": "high", "mid": "mid", "low": "low"}
    for name, p in cfg["profiles"].items():
        rules = " ".join(f"<code>{E(x)}</code>" for x in p.get("enable_rules", []))
        skip = " ".join(f"<code>{E(x)}</code>" for x in p.get("skip_rules", []))
        extra = f"<br><small>Skipped: {skip}</small>" if skip else ""
        rows.append(f"<tr><td><code>{E(name)}</code></td><td>{'Chinese' if p['language'] == 'zh' else 'English'}</td>"
                    f"<td>{lvl.get(p['ste'], p['ste'])}</td><td>{lvl.get(p['de_ai'], p['de_ai'])}</td>"
                    f"<td class='rules'>{rules}{extra}</td><td>{E(p.get('notes', ''))}</td></tr>")
    head = "<tr><th>Profile</th><th>Language</th><th>STE</th><th>De-AI</th><th>Enabled rules</th><th>Notes</th></tr>"
    return f'<div class="scroll"><table><thead>{head}</thead><tbody>{"".join(rows)}</tbody></table></div>'


def changelog_latest(text):
    m = re.search(r"^##\s+(.+?)$(.*?)(?=^##\s|\Z)", text, re.S | re.M)
    if not m:
        return ""
    items = [i[2:].strip() for i in m.group(2).splitlines() if i.startswith("- ")]
    return f"<h4>{E(m.group(1))}</h4><ul>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>"


CSS = """
:root{--bg:#fbfbfa;--fg:#1d2430;--mut:#5c6675;--line:#cfd5de;--box:#ffffff;--card:#ffffff;--acc:#2b6cb0;--ok:#2f855a;--no:#c05621;
--must:#c53030;--should:#b7791f;--hint:#2b6cb0;--lv0:#e6f0fb;--lv1:#eaf6ee;--lv2:#fdf3df;--lv3:#f3e8f7;--code:#eef1f5;--warn:#fff4e5}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#14181f;--fg:#e4e8ee;--mut:#9aa5b5;--line:#364050;--box:#1c222c;--card:#1a1f28;--acc:#63a4e8;--ok:#58c08a;--no:#f0a066;
--must:#f07a7a;--should:#e6b457;--hint:#63a4e8;--lv0:#1d2b3d;--lv1:#1b2f26;--lv2:#352c18;--lv3:#2d2236;--code:#252c38;--warn:#3a2c16}}
:root[data-theme=dark]{--bg:#14181f;--fg:#e4e8ee;--mut:#9aa5b5;--line:#364050;--box:#1c222c;--card:#1a1f28;--acc:#63a4e8;--ok:#58c08a;--no:#f0a066;
--must:#f07a7a;--should:#e6b457;--hint:#63a4e8;--lv0:#1d2b3d;--lv1:#1b2f26;--lv2:#352c18;--lv3:#2d2236;--code:#252c38;--warn:#3a2c16}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.7 -apple-system,"PingFang SC","Microsoft YaHei","Noto Sans CJK SC","Segoe UI",sans-serif}
header{padding:28px 20px 12px;max-width:1040px;margin:0 auto}
h1{font-size:26px;margin:0 0 6px}h2{font-size:20px;margin:0 0 12px;padding-top:6px}h4{margin:0 0 8px}
.sub{color:var(--mut);font-size:13px}
nav{position:sticky;top:0;background:var(--bg);border-bottom:1px solid var(--line);z-index:5}
nav div{max-width:1040px;margin:0 auto;padding:8px 20px;display:flex;gap:14px;flex-wrap:wrap;align-items:center}
nav a{color:var(--acc);text-decoration:none;font-size:13px}nav button{margin-left:auto}
main{max-width:1040px;margin:0 auto;padding:0 20px 60px}
section{margin:30px 0}
.note{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--acc);padding:10px 14px;border-radius:6px}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:13.5px;background:var(--card)}
th,td{border:1px solid var(--line);padding:6px 9px;text-align:left;vertical-align:top}
th{background:var(--code)}
code{background:var(--code);padding:1px 5px;border-radius:4px;font:12.5px ui-monospace,Menlo,Consolas,monospace}
.diagram{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px;overflow-x:auto}
.diagram svg{width:100%;min-width:640px;height:auto;display:block}
.box{fill:var(--box);stroke:var(--line);stroke-width:1.4}.box.out{stroke:var(--ok)}.box.warn{fill:var(--warn);stroke:var(--no)}
.dec{fill:var(--warn);stroke:var(--no);stroke-width:1.4}.dec2{fill:var(--box);stroke:var(--acc);stroke-width:1.4}
.lv0{fill:var(--lv0)}.lv1{fill:var(--lv1)}.lv2{fill:var(--lv2)}.lv3{fill:var(--lv3)}
.sl0{fill:var(--lv0)}.sl1{fill:var(--lv1)}.sl2{fill:var(--lv2)}.sl3{fill:var(--lv3)}.sl4{fill:var(--warn)}
.sl0,.sl1,.sl2,.sl3,.sl4{stroke:var(--line);stroke-width:1.2}
.t1{fill:var(--fg);font-size:14px;font-weight:600}.t2{fill:var(--mut);font-size:12px}
.cfg{fill:var(--mut);font-size:12px;font-family:ui-monospace,Menlo,Consolas,monospace}
.ar{stroke:var(--mut);stroke-width:1.6;fill:none}.ah{fill:var(--mut)}.ok{fill:var(--ok);font-size:12.5px;font-weight:600}.no{fill:var(--no);font-size:12.5px;font-weight:600}
.slot-ex{font-size:12.5px;line-height:1.5;color:var(--fg);padding:2px 4px;word-break:break-all}
.bar{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 12px;align-items:center}
.bar button,nav button{border:1px solid var(--line);background:var(--card);color:var(--fg);padding:4px 12px;border-radius:999px;cursor:pointer;font-size:13px}
.bar button.on{background:var(--acc);color:#fff;border-color:var(--acc)}
.bar input{flex:1;min-width:160px;padding:5px 10px;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--fg)}
details.rule{background:var(--card);border:1px solid var(--line);border-radius:8px;margin:6px 0}
details.rule summary{cursor:pointer;padding:8px 12px;display:flex;gap:10px;align-items:center}
.rid{font:600 13px ui-monospace,Menlo,Consolas,monospace;color:var(--acc);min-width:84px}.rt{flex:1}
.bd{font-size:11.5px;padding:1px 8px;border-radius:999px;border:1px solid currentColor}
.bd.must{color:var(--must)}.bd.should{color:var(--should)}.bd.hint{color:var(--hint)}
details.rule dl{margin:0;padding:4px 14px 12px;display:grid;grid-template-columns:96px 1fr;gap:4px 12px}
details.rule dt{color:var(--mut);font-size:13px}details.rule dd{margin:0}
.grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 12px}
td.rules code{display:inline-block;margin:1px 2px}small{color:var(--mut)}
footer{max-width:1040px;margin:0 auto;padding:0 20px 40px;color:var(--mut);font-size:12.5px}
@media print{nav,.bar{display:none}details.rule{break-inside:avoid}details.rule dl{display:grid}}
"""

JS = """
(function(){
  var btns=document.querySelectorAll('.bar button[data-g]'),cards=document.querySelectorAll('details.rule'),q=document.getElementById('q'),g='all';
  function run(){var t=(q.value||'').toLowerCase();cards.forEach(function(c){
    var ok=(g==='all'||c.dataset.g===g)&&(!t||c.dataset.text.indexOf(t)>-1);c.style.display=ok?'':'none';});}
  btns.forEach(function(b){b.addEventListener('click',function(){g=b.dataset.g;btns.forEach(function(x){x.classList.toggle('on',x===b)});run();});});
  q.addEventListener('input',run);
  document.getElementById('openall').addEventListener('click',function(){var any=[].some.call(cards,function(c){return c.open;});cards.forEach(function(c){c.open=!any;});});
  var root=document.documentElement,tb=document.getElementById('theme');
  tb.addEventListener('click',function(){var d=root.dataset.theme==='dark'||(!root.dataset.theme&&matchMedia('(prefers-color-scheme: dark)').matches);root.dataset.theme=d?'light':'dark';});
})();
"""


def main():
    spec = SPEC.read_text(encoding="utf-8")
    cfg = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    log = CHANGELOG.read_text(encoding="utf-8")
    rules = parse_rules(spec)
    version, date = meta(spec, "Version"), meta(spec, "Date")
    if str(cfg.get("version")) != version:
        print(f"WARNING: spec version {version} != config version {cfg.get('version')}")

    # section 7 example (for the five-slot diagram)
    s7 = section(spec, r"7\.")
    ex = re.search(r"\*\*正例：\*\*\s*\n\s*>\s*(.+?)\n", s7)
    example = ex.group(1) if ex else ""
    s9 = section(spec, r"9\.")
    s11 = section(spec, r"11\.")
    s10 = section(spec, r"10\.")
    s10_tables = tables(s10)
    metrics = tables(s11)
    buttons = "".join(f'<button type="button" data-g="{k}"{" class=on" if k == "all" else ""}>{E(l)}</button>' for k, l, _ in GROUPS)

    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(PAGE_TITLE)} {E(version)}</title><style>{CSS}</style></head><body>
<header><h1>{E(PAGE_TITLE)}</h1>
<div class="sub">Version {E(version)} · {E(date)} · internal lab spec · not a translation or an excerpt of ASD-STE100 · this page is generated from Lab-STE-SPEC.md and config.yaml, do not hand-edit</div></header>
<nav><div><a href="#flow">Flow</a><a href="#profiles">Profiles</a><a href="#rules">Rules</a><a href="#conflict">Conflicts</a><a href="#comment">Comments</a><a href="#dict">Dictionary</a><a href="#thr">Thresholds</a><a href="#metrics">Metrics</a><a href="#log">Changes</a>
<button id="theme" type="button">Dark / light</button></div></nav>
<main>
<section><div class="note">Lab-STE governs "how to write so the text is detectable, fixable, and factually unchanged". It does not govern whether the statistics are correct, whether the references exist, or whether the ethics number is real. The rule body states only rules; every number lives in <code>config.yaml</code>.</div></section>
<section id="flow"><h2>1. Process flow</h2><div class="diagram">{svg_flow()}</div></section>
<section id="profiles"><h2>2. Profiles</h2>{profiles_html(cfg)}
<p class="sub">One rule set; the strength changes with the profile. This version implements <code>manuscript-methods-en</code> and <code>review-comment-zh</code> first.</p></section>
<section id="rules"><h2>3. Rule reference ({len(rules)} rules)</h2>
<div class="bar">{buttons}<input id="q" type="search" placeholder="Search rule ID or keyword" aria-label="Search rules"><button id="openall" type="button">Expand all / collapse all</button></div>
{rule_cards(rules)}</section>
<section id="conflict"><h2>4. Conflict priority</h2><div class="diagram">{svg_conflict(cfg["conflict_order"])}</div></section>
<section id="comment"><h2>5. Five comment slots (CM-01)</h2><div class="diagram">{svg_slots(cfg["comment_schema"]["slots"], example)}</div>
<p class="sub">One comment states only one problem; the suggested revision must be directly executable; the Word author field is the display name of the executing seat (<code>{E(str(cfg["comment_schema"]["word_author_field"]))}</code>); A only denotes the owner. This spec does not change that field.</p></section>
<section id="dict"><h2>6. Dictionary and lock tables</h2>
{"".join(table_html(h, r) for h, r in s10_tables)}
<div class="diagram" style="margin-top:12px">{svg_dict_flow()}</div></section>
<section id="thr"><h2>7. Thresholds (from config.yaml)</h2>{thresholds_html(cfg)}</section>
<section id="metrics"><h2>8. Verification metrics</h2>{"".join(table_html(h, r) for h, r in metrics)}
<p class="sub">Without metrics, thresholds cannot be changed. A semantic-preservation failure counts as a conflict layer 1-2 failure and may not be excused by an STE or de-AI score.</p></section>
<section id="log"><h2>9. Changes in this version</h2><div class="card">{changelog_latest(log)}</div></section>
</main>
<footer>Lab-STE {E(version)} · single file, no external resources, readable and archivable offline.</footer>
<script>{JS}</script></body></html>"""
    # Write bytes so the page keeps LF endings on every platform (text mode would
    # translate LF to CRLF on Windows), and the repo stays free of CRLF files.
    OUT.write_bytes(page.encode("utf-8"))
    print(f"wrote {OUT} ({len(page) // 1024} KB, {len(rules)} rules)")


if __name__ == "__main__":
    main()
