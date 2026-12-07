---
name: similarity-test
description: Measure how repetitive ARise full-set exams are relative to each other, per section, and emit a structured similarity score and report. Use to audit whether generated papers are near-clones (same question types/styles, numbers changed), to verify variety after running create-papers, or when the user mentions similarity, repetition, cloning, or paper variety.
disable-model-invocation: true
---

# similarity-test

Quantify cross-paper repetition in the full sets so papers can be made more
varied. Problem it solves: `create-papers` tends to emit sets that are
near-clones (same question types and stem styles, often just numbers changed),
which trains students to rote-learn a few patterns instead of building breadth.

Two layers, one structured result:

1. **Deterministic** — `scripts/similarity_check.py` parses every set into
   sections and questions and measures verbatim reuse, shared options, and
   "same question, numbers changed" clones (via number-masked comparison).
2. **AI judgement** — `references/rubric.md` scores question-*type* and *style*
   variety that lexical overlap misses, and fills the qualitative report fields.

## Token efficiency (read first)

The papers are huge (~3,900 lines each). **Do not read them to do this audit.**
The script reads them from disk directly — it costs you no context. Your job:

- Run the script, then read only `similarity-reports/latest.json` (small).
- Open a paper **only** to confirm a flagged pair, reading the specific
  `\qn`/`\mcq` lines (use a line-bounded read or grep), never a whole section.
- Do not echo paper content or the full JSON back into chat — summarise.

## Workflow

1. **Confirm scope** — which sets (default: all found) and any custom target.
2. **Run the analyzer** (writes both artifacts):
   ```bash
   python3 .cursor/skills/similarity-test/scripts/similarity_check.py \
     --sets 3 4 5 6 \
     --json similarity-reports/latest.json \
     --md   similarity-reports/latest.md \
     --timestamped
   ```
   Add `--section-max N --overall-max N` to set a stricter target.
3. **Read `references/rubric.md`**, then read `latest.json`.
4. **Judge** — classify the top flagged pairs (clone / sister / coincidental),
   tally type coverage from the rubric taxonomy, confirm 2-3 pairs against the
   actual `\qn` lines if unsure.
5. **Enrich the result** — for each section, write `type_coverage` and
   `recommendations` into `latest.json`, adjust `repetition_score` per the
   rubric (record the final number and `band`), then regenerate `latest.md`
   from the updated JSON (or edit it to match).
6. **Report** — give the user the per-section table, pass/fail vs target, and
   the concrete variety fixes. This is read-only analysis: never edit papers.

## Structured output contract

`similarity-reports/latest.json` is the canonical machine-readable result other
skills consume. Shape:

```json
{
  "generated_at": "ISO-8601",
  "sets_compared": ["fs3", "fs4", "fs5", "fs6"],
  "targets": { "section_max": 40, "overall_max": 35 },
  "overall": { "repetition_score": 18, "band": "healthy", "pass": false },
  "sections": {
    "M": {
      "repetition_score": 45, "band": "too-repetitive", "pass": false,
      "clone_count": 14, "sister_count": 12,
      "clone_rate": 0.41, "sister_rate": 0.41, "mean_pair_cosine": 0.65,
      "paper_pair_cosine": { "fs3|fs4": 0.72 },
      "clone_pairs": [{ "a": "fs3 M q11", "b": "fs5 M q4", "score": 1.0, "kind": "numbers-masked" }],
      "sister_pairs": [ ... ],
      "type_coverage": { "types_seen": 12, "types_repeated": 4, "types_missing": [] },
      "recommendations": [ "..." ]
    }
  }
}
```

- **Score:** `repetition_score` is 0-100, **higher = more repetitive (worse)**.
  Bands: 0-25 healthy, 26-45 acceptable, 46-70 too-repetitive, 71-100 clones.
- **Gate:** `pass = repetition_score <= target`. Overall passes only if the
  overall score is within `overall_max` and every measured section passes.
- **Provenance:** the script fills all numeric/pair fields; the AI layer fills
  `type_coverage`, `recommendations`, and may adjust `repetition_score`/`band`.

## Verification loop (for consuming skills)

A skill such as `create-papers` uses this as a gate after generating papers:

```
1. Generate / edit papers.
2. Run similarity-test (step 2 above).
3. Read similarity-reports/latest.json.
4. If overall.pass is false OR any section pass is false:
     - take the failing section's clone_pairs + recommendations
     - regenerate those specific items with different types/contexts
     - re-run similarity-test.
5. Repeat until all pass (target reached) or a max-iteration cap is hit.
```

The `pass`/`target` semantics and JSON shape above are the stable interface —
rely on them rather than parsing the Markdown.

## Candidate mode (per-section gate during generation)

`create-papers` gates each section **while the paper is still being built**, before
it is assembled at its canonical path. For that, the script accepts a single
in-progress section fragment and scores it against **the same section** across
the corpus full sets:

```bash
python3 .cursor/skills/similarity-test/scripts/similarity_check.py \
  --candidate papers/full_sets/full_set_7/.build/sec_RC.tex \
  --section RC --candidate-label fs7-draft \
  --sets 1 2 3 \
  --json similarity-reports/_candidate_RC.json
```

- The fragment is parsed as a pseudo-set: it normally contains its
  `\sectionbanner ... \ariseendsec`; if it has no banner, pass `--section` and the
  whole file is treated as that section's body.
- Only the named section is scored, against the matching section of each
  `--sets` corpus paper. The gate is `result.pass` (`repetition_score <= --section-max`).
- **Never clobbers `latest.json`** — the script refuses a `--json` ending in
  `latest.json` in candidate mode. Use a per-section temp path
  (`similarity-reports/_candidate_<code>.json`) and delete it after reading.
- Output JSON shape: `{ mode, candidate, section, corpus, targets, result }`,
  where `result` is one section block (same fields as a section in whole-paper
  mode, including `clone_pairs`/`recommendations`).

The full whole-paper audit (above) is unchanged.

## Files

- `scripts/similarity_check.py` — deterministic analyzer (stdlib only; no deps).
- `references/rubric.md` — type taxonomy, scoring rubric, judgement procedure.
- `similarity-reports/` — output dir (`latest.json`, `latest.md`, timestamped copies).
