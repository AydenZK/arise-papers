#!/usr/bin/env python3
"""Deterministic cross-paper similarity analyzer for ARise full sets.

Parses each full set into its six sections, then per section measures how
repetitive the papers are relative to each other (verbatim reuse, shared
options, and "same question, numbers changed" clones). Emits a structured
JSON contract and a human-readable Markdown report.

Stdlib only. The agent never needs to read the papers itself: run this
script and read the small JSON/MD it writes.

Usage (whole-paper audit):
    python3 similarity_check.py --sets 3 4 5 6 \
        --json similarity-reports/latest.json \
        --md   similarity-reports/latest.md

Usage (candidate per-section gate, used by create-papers during generation):
    python3 similarity_check.py \
        --candidate papers/full_sets/full_set_7/.build/sec_RC.tex \
        --section RC --candidate-label fs7-draft \
        --sets 1 2 3 \
        --json similarity-reports/_candidate_RC.json
Compares only the candidate section against the same section of the corpus
sets; never overwrites latest.json.
"""

import argparse
import datetime
import glob
import json
import math
import os
import re
from collections import Counter, defaultdict

# --- locate repo root (script lives at .cursor/skills/similarity-test/scripts/) ---
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "..", "..", ".."))

SECTION_KEYWORDS = [
    ("MATHEMATICS", "M"),
    ("NUMERICAL", "NR"),
    ("READING", "RC"),
    ("VERBAL", "VR"),
    ("PERSUASIVE", "PW"),
    ("CREATIVE", "CW"),
]
SECTION_ORDER = ["M", "NR", "RC", "VR", "PW", "CW"]
SECTION_NAMES = {
    "M": "Mathematics", "NR": "Numerical Reasoning", "RC": "Reading Comprehension",
    "VR": "Verbal Reasoning", "PW": "Persuasive Writing", "CW": "Creative Writing",
}

# scoring
CLONE_T = 0.80      # >= -> clone
SISTER_T = 0.55     # >= -> sister (and < CLONE_T)
DEFAULT_SECTION_MAX = 40
DEFAULT_OVERALL_MAX = 35
BANDS = [(25, "healthy"), (45, "acceptable"), (70, "too-repetitive"), (100, "clones")]


def band_for(score):
    for ceil, name in BANDS:
        if score <= ceil:
            return name
    return "clones"


# ---------------------------------------------------------------- parsing

def strip_comments(tex):
    out = []
    for line in tex.split("\n"):
        # drop from first unescaped % to end of line
        m = re.search(r"(?<!\\)%", line)
        out.append(line[: m.start()] if m else line)
    return "\n".join(out)


def clean_latex(text):
    """Reduce a LaTeX fragment to comparable lowercase plain text."""
    text = strip_comments(text)
    # drop diagram/plot environments entirely (coordinate noise)
    text = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", " ", text, flags=re.S)
    # unescape common specials
    for esc, rep in [(r"\%", "%"), (r"\$", " "), (r"\&", " "), (r"\#", "#"),
                     (r"\_", "_"), (r"\{", " "), (r"\}", " ")]:
        text = text.replace(esc, rep)
    text = re.sub(r"\\[,;!:]", " ", text)   # thin spaces
    text = text.replace("\\\\", " ")         # line breaks
    text = re.sub(r"\\[a-zA-Z]+\*?", " ", text)  # remaining commands
    text = re.sub(r"[{}\[\]$]", " ", text)       # braces / math delims
    text = text.lower()
    text = re.sub(r"\s+", " ", text).strip()
    return text


NUM_RE = re.compile(r"\d+(?:[.,]\d+)?")


def tokenize(text, mask_numbers=False):
    if mask_numbers:
        text = NUM_RE.sub(" num ", text)
    toks = re.findall(r"[a-z0-9#%]+", text)
    # drop pure-noise single chars except meaningful ones
    return [t for t in toks if len(t) > 1 or t in {"%"}]


QSTART_RE = re.compile(r"\\(hmcq|hqn|mcq|qn)\{(\d+)\}")


def split_sections(tex):
    """Return ordered list of (code, title, body_text)."""
    banner_re = re.compile(r"\\sectionbanner\{(SECTION[^}]*)\}")
    matches = list(banner_re.finditer(tex))
    sections = []
    for i, m in enumerate(matches):
        title = m.group(1)
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(tex)
        body = tex[start:end]
        # cut at end-of-section marker if present
        cut = body.find("\\ariseendsec")
        if cut != -1:
            body = body[:cut]
        code = None
        for kw, c in SECTION_KEYWORDS:
            if kw in title:
                code = c
                break
        if code:
            sections.append((code, title.strip(), body))
    return sections


def extract_questions(code, body):
    """Return list of {qid, raw} text blocks for a section body."""
    if code in ("PW", "CW"):
        chunks = []
        for label in ("BACKGROUND INFORMATION", "WRITING TASK"):
            idx = body.find(label)
            if idx != -1:
                tail = body[idx:]
                stop = tail.find("\\end{tcolorbox}")
                chunks.append(tail[:stop] if stop != -1 else tail[:600])
        text = clean_latex(" ".join(chunks)) if chunks else clean_latex(body)
        return [{"qid": "task", "raw": text}] if text else []

    starts = list(QSTART_RE.finditer(body))
    questions = []
    for i, m in enumerate(starts):
        qid = m.group(2)
        start = m.start()
        end = starts[i + 1].start() if i + 1 < len(starts) else len(body)
        raw = clean_latex(body[start:end])
        if raw:
            questions.append({"qid": qid, "raw": raw})
    return questions


def parse_set(set_num):
    path = os.path.join(REPO_ROOT, "papers", "full_sets",
                        f"full_set_{set_num}", f"full_set_{set_num}.tex")
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as fh:
        tex = fh.read()
    data = {}
    for code, _title, body in split_sections(tex):
        data[code] = extract_questions(code, body)
    return data


def parse_candidate(path, section_code=None):
    """Parse a single-section fragment file into {code: [questions]}.

    The fragment normally contains its ``\\sectionbanner ... \\ariseendsec`` so
    the standard parser can identify the section. If no banner is found and
    ``section_code`` is given, the whole file is treated as that section's body
    (so a bare fragment from a ``.build`` dir still works).
    """
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as fh:
        tex = fh.read()
    data = {}
    secs = split_sections(tex)
    if secs:
        for code, _title, body in secs:
            data[code] = extract_questions(code, body)
    elif section_code:
        code = section_code.upper()
        data[code] = extract_questions(code, tex)
    return data


# ---------------------------------------------------------------- tf-idf

def build_idf(token_lists):
    n = len(token_lists)
    df = Counter()
    for toks in token_lists:
        for t in set(toks):
            df[t] += 1
    return {t: math.log((n + 1) / (c + 1)) + 1.0 for t, c in df.items()}, n


def tfidf_vec(tokens, idf):
    tf = Counter(tokens)
    vec = {t: (c / len(tokens)) * idf.get(t, 0.0) for t, c in tf.items() if t in idf}
    return vec


def cosine(a, b):
    if not a or not b:
        return 0.0
    small, large = (a, b) if len(a) <= len(b) else (b, a)
    dot = sum(v * large.get(k, 0.0) for k, v in small.items())
    if dot == 0.0:
        return 0.0
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0


# ---------------------------------------------------------------- analysis

def analyse_section(code, papers_questions):
    """papers_questions: dict label -> list[{qid, raw}]."""
    labels = [lab for lab in papers_questions if papers_questions[lab]]
    # gather all questions with raw + masked token lists
    items = []  # (label, qid, toks_raw, toks_masked)
    for lab in labels:
        for q in papers_questions[lab]:
            items.append((lab, q["qid"], tokenize(q["raw"]),
                          tokenize(q["raw"], mask_numbers=True)))

    result = {
        "papers_present": labels,
        "question_counts": {lab: len(papers_questions[lab]) for lab in labels},
        "clone_pairs": [], "sister_pairs": [],
        "clone_count": 0, "sister_count": 0,
        "paper_pair_cosine": {}, "mean_pair_cosine": 0.0,
        "clone_rate": 0.0, "sister_rate": 0.0,
        "repetition_score": 0, "band": "healthy", "pass": True,
        "type_coverage": {}, "recommendations": [],
    }
    if len(labels) < 2 or len(items) < 2:
        return result

    idf_raw, _ = build_idf([it[2] for it in items])
    idf_msk, _ = build_idf([it[3] for it in items])
    vraw = [tfidf_vec(it[2], idf_raw) for it in items]
    vmsk = [tfidf_vec(it[3], idf_msk) for it in items]

    # per-question best cross-paper match
    pairs = {}
    total_q = len(items)
    clone_q = sister_q = 0
    for i in range(total_q):
        best_score, best_j, best_kind = 0.0, -1, "raw"
        for j in range(total_q):
            if items[j][0] == items[i][0]:
                continue
            sr = cosine(vraw[i], vraw[j])
            sm = cosine(vmsk[i], vmsk[j])
            s = max(sr, sm)
            kind = "numbers-masked" if sm > sr else "verbatim"
            if s > best_score:
                best_score, best_j, best_kind = s, j, kind
        if best_j == -1:
            continue
        if best_score >= CLONE_T:
            clone_q += 1
        elif best_score >= SISTER_T:
            sister_q += 1
        if best_score >= SISTER_T:
            a = f"{items[i][0]} {code} q{items[i][1]}"
            b = f"{items[best_j][0]} {code} q{items[best_j][1]}"
            key = tuple(sorted([a, b]))
            prev = pairs.get(key)
            if prev is None or best_score > prev["score"]:
                pairs[key] = {"a": key[0], "b": key[1],
                              "score": round(best_score, 3), "kind": best_kind}

    clone_pairs = sorted([p for p in pairs.values() if p["score"] >= CLONE_T],
                         key=lambda p: -p["score"])
    sister_pairs = sorted([p for p in pairs.values() if p["score"] < CLONE_T],
                          key=lambda p: -p["score"])

    # paper-level section cosine (aggregate tokens per paper)
    agg = defaultdict(list)
    for lab, _qid, traw, _tm in items:
        agg[lab].extend(traw)
    pvec = {lab: tfidf_vec(toks, idf_raw) for lab, toks in agg.items()}
    pair_cos, cos_vals = {}, []
    for a_i in range(len(labels)):
        for b_i in range(a_i + 1, len(labels)):
            la, lb = labels[a_i], labels[b_i]
            c = round(cosine(pvec[la], pvec[lb]), 3)
            pair_cos[f"{la}|{lb}"] = c
            cos_vals.append(c)
    mean_pair = sum(cos_vals) / len(cos_vals) if cos_vals else 0.0

    clone_rate = clone_q / total_q
    sister_rate = sister_q / total_q
    score = round(100 * (0.6 * clone_rate + 0.25 * sister_rate + 0.15 * mean_pair))

    result.update({
        "clone_pairs": clone_pairs[:25], "sister_pairs": sister_pairs[:25],
        "clone_count": len(clone_pairs), "sister_count": len(sister_pairs),
        "paper_pair_cosine": pair_cos, "mean_pair_cosine": round(mean_pair, 3),
        "clone_rate": round(clone_rate, 3), "sister_rate": round(sister_rate, 3),
        "repetition_score": score, "band": band_for(score),
    })
    return result


def analyse(sets, section_max, overall_max):
    parsed = {}
    for n in sets:
        d = parse_set(n)
        if d is not None:
            parsed[f"fs{n}"] = d
    sections = {}
    for code in SECTION_ORDER:
        pq = {lab: parsed[lab].get(code, []) for lab in parsed}
        res = analyse_section(code, pq)
        res["pass"] = res["repetition_score"] <= section_max
        sections[code] = res

    scored = [sections[c]["repetition_score"] for c in SECTION_ORDER
              if len(sections[c]["papers_present"]) >= 2]
    overall_score = round(sum(scored) / len(scored)) if scored else 0
    report = {
        "generated_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "sets_compared": [lab for lab in parsed],
        "targets": {"section_max": section_max, "overall_max": overall_max},
        "overall": {
            "repetition_score": overall_score,
            "band": band_for(overall_score),
            "pass": overall_score <= overall_max and all(
                sections[c]["pass"] for c in SECTION_ORDER
                if len(sections[c]["papers_present"]) >= 2),
        },
        "sections": sections,
    }
    return report


def analyse_candidate(candidate_path, candidate_label, section_code, sets,
                      section_max):
    """Score one in-progress section against the same section across the corpus.

    Used by create-papers as a per-section variety gate during generation:
    the candidate (a fragment not yet at a canonical full-set path) is compared
    only against the matching section of the existing full sets. Returns a small
    report whose ``result.pass`` is the gate.
    """
    code = section_code.upper()
    cand = parse_candidate(candidate_path, code)
    if not cand or not cand.get(code):
        raise SystemExit(
            f"candidate file has no parseable section {code}; include its "
            f"\\sectionbanner...\\ariseendsec or pass --section {code}")
    pq = {candidate_label: cand[code]}
    corpus = []
    for n in sets:
        d = parse_set(n)
        if d is not None and d.get(code):
            lab = f"fs{n}"
            pq[lab] = d[code]
            corpus.append(lab)
    res = analyse_section(code, pq)
    res["pass"] = res["repetition_score"] <= section_max
    return {
        "generated_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "mode": "candidate",
        "candidate": candidate_label,
        "section": code,
        "corpus": corpus,
        "targets": {"section_max": section_max},
        "result": res,
    }


# ---------------------------------------------------------------- output

def render_md(report):
    o = report["overall"]
    lines = [
        "# Cross-Paper Similarity Report",
        "",
        f"- Generated: {report['generated_at']}",
        f"- Sets compared: {', '.join(report['sets_compared'])}",
        f"- Targets: section <= {report['targets']['section_max']}, "
        f"overall <= {report['targets']['overall_max']} (higher score = more repetitive)",
        "",
        f"## Overall: {o['repetition_score']}/100 ({o['band']}) — "
        f"{'PASS' if o['pass'] else 'FAIL'}",
        "",
        "| Section | Score | Band | Pass | Clones | Sisters | Mean cos |",
        "|---------|------:|------|:----:|-------:|--------:|---------:|",
    ]
    for code in SECTION_ORDER:
        s = report["sections"][code]
        if len(s["papers_present"]) < 2:
            lines.append(f"| {code} | - | (insufficient data) | - | - | - | - |")
            continue
        lines.append(
            f"| {code} | {s['repetition_score']} | {s['band']} | "
            f"{'YES' if s['pass'] else 'NO'} | {s['clone_count']} | "
            f"{s['sister_count']} | {s['mean_pair_cosine']} |")
    lines.append("")
    for code in SECTION_ORDER:
        s = report["sections"][code]
        if len(s["papers_present"]) < 2:
            continue
        lines.append(f"## {code} — {SECTION_NAMES[code]}: "
                     f"{s['repetition_score']}/100 ({s['band']})")
        lines.append("")
        lines.append(f"- Questions: " + ", ".join(
            f"{k}={v}" for k, v in s["question_counts"].items()))
        lines.append(f"- Paper-pair cosine: " + ", ".join(
            f"{k} {v}" for k, v in s["paper_pair_cosine"].items()))
        if s["clone_pairs"]:
            lines.append(f"- Clone pairs (>= {CLONE_T}):")
            for p in s["clone_pairs"]:
                lines.append(f"  - {p['a']} <-> {p['b']}  {p['score']} ({p['kind']})")
        if s["sister_pairs"]:
            lines.append(f"- Sister pairs ({SISTER_T}-{CLONE_T}):")
            for p in s["sister_pairs"][:15]:
                lines.append(f"  - {p['a']} <-> {p['b']}  {p['score']} ({p['kind']})")
        if s.get("type_coverage"):
            lines.append(f"- Type coverage: {json.dumps(s['type_coverage'])}")
        if s.get("recommendations"):
            lines.append("- Recommendations:")
            for r in s["recommendations"]:
                lines.append(f"  - {r}")
        lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sets", nargs="+", type=int, default=None,
                    help="full set numbers (default: all found)")
    ap.add_argument("--section-max", type=int, default=DEFAULT_SECTION_MAX)
    ap.add_argument("--overall-max", type=int, default=DEFAULT_OVERALL_MAX)
    ap.add_argument("--json", default=None, help="path to write JSON contract")
    ap.add_argument("--md", default=None, help="path to write Markdown report")
    ap.add_argument("--timestamped", action="store_true",
                    help="also write <stem>-<timestamp> copies next to --json/--md")
    # --- candidate (per-section gate) mode ---
    ap.add_argument("--candidate", default=None,
                    help="path to an in-progress section fragment to gate "
                         "against the corpus (enables candidate mode)")
    ap.add_argument("--section", default=None,
                    help="section code (M/NR/RC/VR) of the candidate fragment")
    ap.add_argument("--candidate-label", default="candidate",
                    help="label for the candidate in the report (default: candidate)")
    args = ap.parse_args()

    def write(path, content):
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(content)

    def discover_sets():
        found = glob.glob(os.path.join(REPO_ROOT, "papers", "full_sets",
                                       "full_set_*", "full_set_*.tex"))
        return sorted({int(re.search(r"full_set_(\d+)\.tex$", p).group(1))
                       for p in found if re.search(r"full_set_(\d+)\.tex$", p)})

    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")

    # ---------------------------------------------------------- candidate mode
    if args.candidate:
        if not args.section:
            ap.error("--candidate requires --section <M|NR|RC|VR>")
        if args.sets is None:
            args.sets = discover_sets()
        report = analyse_candidate(args.candidate, args.candidate_label,
                                   args.section, args.sets, args.section_max)
        if args.json:
            if os.path.basename(args.json) == "latest.json":
                ap.error("refusing to overwrite the canonical latest.json in "
                         "candidate mode; use a per-section temp path, e.g. "
                         "similarity-reports/_candidate_<code>.json")
            write(args.json, json.dumps(report, indent=2))
        r = report["result"]
        print(f"candidate {report['candidate']} {report['section']} vs "
              f"{','.join(report['corpus']) or '(no corpus)'}: "
              f"{r['repetition_score']}/100 ({r['band']}) "
              f"pass={r['pass']} clones={r['clone_count']} "
              f"sisters={r['sister_count']}")
        return

    # ---------------------------------------------------------- whole-paper mode
    if args.sets is None:
        args.sets = discover_sets()

    report = analyse(args.sets, args.section_max, args.overall_max)

    if args.json:
        write(args.json, json.dumps(report, indent=2))
        if args.timestamped:
            base, ext = os.path.splitext(args.json)
            write(f"{base}-{stamp}{ext}", json.dumps(report, indent=2))
    md = render_md(report)
    if args.md:
        write(args.md, md)
        if args.timestamped:
            base, ext = os.path.splitext(args.md)
            write(f"{base}-{stamp}{ext}", md)

    # always print a compact summary to stdout
    print(md if not (args.json or args.md) else
          f"overall {report['overall']['repetition_score']}/100 "
          f"({report['overall']['band']}) "
          f"pass={report['overall']['pass']} | " + " ".join(
              f"{c}:{report['sections'][c]['repetition_score']}"
              for c in SECTION_ORDER
              if len(report['sections'][c]['papers_present']) >= 2))


if __name__ == "__main__":
    main()
