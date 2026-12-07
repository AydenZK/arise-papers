---
name: create-papers
description: Generate ARise SEHS practice exam papers (full sets, subject sets, singles) as monolithic LaTeX files. Use when creating, drafting, or extending exam papers for ARise Education.
---

# Create Papers

Generate high-quality SEHS practice exam papers for ARise Education as monolithic `.tex` files.

## Question location shorthand

When editing or reviewing existing items, the user may use compact codes:

| Part | Meaning | Example |
|------|---------|---------|
| `fsN` | `full_set_N` → `papers/full_sets/full_set_N/full_set_N.tex` | `fs5` |
| Section code | `m`, `nr`, `rc`, `vr`, `pw`, `cw` (see sehs-exam-info.md) | `m` = Mathematics |
| `qN` | Question number within that section | `q9` = question 9 |

**Example:** `fs5 m q9` = Mathematics question 9 in `full_set_5.tex`. Answer keys are handled by the [create-answers](../create-answers/SKILL.md) skill — if an edit changes a correct answer, update the matching key there.

## When to Use

- Creating a new **full set** (all 6 sections)
- Creating a **subject set** (focused pack, e.g. maths or writing)
- Creating a **single-section** paper
- Extending or drafting content for any paper in [`papers/`](../../../papers/)

## Required Reading (in order)

1. [`references/sehs-exam-info.md`](references/sehs-exam-info.md) — exam spec, ARise section codes, content asset tiers
2. [`references/latex-standards.md`](references/latex-standards.md) — LaTeX structure and macros
3. [`references/question-generation.md`](references/question-generation.md) — content rules per section
4. [`references/arise-background.md`](references/arise-background.md) — brand voice and copyright
5. [`../create-answers/references/latex-standards.md`](../create-answers/references/latex-standards.md) — answer-key structure and the **solution-style rules** (because each question is now authored together with its worked answer — see [Workflow](#workflow))

## Content Assets (read tier 1 first)

| Tier | Path | Purpose |
|------|------|---------|
| **1** | [`papers/full_sets/full_set_1/full_set_1.tex`](../../../papers/full_sets/full_set_1/full_set_1.tex), [`full_set_2/full_set_2.tex`](../../../papers/full_sets/full_set_2/full_set_2.tex) | Highest-tier content reference — read both |
| **2** | [`papers/subject_sets/`](../../../papers/subject_sets/) | Section-level content |
| **3** | [`papers/singles/`](../../../papers/singles/) | Content ideas only — never copy formatting |

**Formatting reference:** [`papers/full_sets/full_set_2/full_set_2.tex`](../../../papers/full_sets/full_set_2/full_set_2.tex)

Each `.tex` lives in its own per-file folder: `papers/<group>/<name>/<name>.tex`.

## Workflow

Papers are built **section by section, in parallel**, and **each question is authored together with its verified answer** so defects are caught at the source. The exam paper and its answer key are produced **together** as co-products.

The shape is a three-level subagent tree:

```
Main session (orchestrator)
  └─ Section agent  (one per section: M, NR, RC, VR, and PW+CW combined)
        └─ Block agent  (a block of questions within that section)
```

**Model rule:** all subagents must run on the **same model as the orchestrator**. With the `Task` tool this happens automatically — **never set the `model` param**; an omitted model inherits the parent's model (Opus, Composer, etc.).

### 1. Main session (orchestrator)

1. **Confirm scope** — paper type (full / subject / single), output path, exam set number.
2. **Read the reference docs** (small, distilled — they are the source of truth). Do **not** read full-set `.tex` files end to end. See [Token efficiency](#token-efficiency).
3. **Spawn one section agent per section, in parallel** (full set = 5: M, NR, RC, VR, and a combined **PW+CW** writing agent). Pass each a short brief: the section code, the target spec from `sehs-exam-info.md`, the output set number, and a reminder to run its own diversity pass. Do **not** override the subagent model.
4. **Wait for all section agents**, then **assemble** (see [Assembly](#assembly)): concatenate the `.build/` fragments into the two monolithic files, owning the preamble / cover / section banners yourself.
5. **Compile both files** (`./compile.sh`), fixing errors from log tails until clean — see [Compiling](#compiling). This is the **only** compile step; section agents do not compile.
6. **Clean up** `.build/` after a clean compile, then **stop for human review** — both the paper and the key are drafts until reviewed.

There is **no** final whole-paper similarity run and **no** per-section trial compile — the per-section similarity gate (below) and the embedded answer check are sufficient.

### 2. Section agent (one per section)

1. **Diversity pass** — sample **at least three sources** across tiers as curated **excerpts** (e.g. `full_set_1` M excerpt, `full_set_2` NR excerpt, `singles/nr_*.txt` ideas). Never read a full set end to end; never use the newest set as the sole template. See [Originality and diversity](#originality-and-diversity).
2. **Author a section plan** — the question-type sequence, contexts/settings, and diagram mix for the whole section (stems and formats, not yet full questions), drawn from multiple assets so it does not mirror any existing set.
   - **RC:** the plan **is** the passage structure — decide each passage's type, length tier, topic area, and how many questions it carries (per `question-generation.md`: ≥2 long passages of 12–15 Qs, plus poem / dual / language blocks). The block agent then **writes the passage and its questions**.
3. **Partition into dependency-aware blocks** — keep co-dependent items in the **same** block so a single block agent owns them:
   - **RC:** one block per passage (passage + its 12–15 questions); language blocks are their own small blocks (3–6 Qs).
   - **NR:** keep each shared-data table and its 2 questions in one block.
   - **M:** keep cross-referenced items (e.g. a graph defined in one question and reused later) in one block.
   - Otherwise use blocks of ~5–10 questions.
4. **Build a briefing pack** and pass it **inside each block agent's prompt** so children read nothing large: the distilled section rules, the curated sister **excerpts**, that block's slice of the plan (types/contexts to write, and for RC the passage spec), the LaTeX format for those item types, and the **answer solution-style rules** (from `create-answers` `latex-standards.md`). Hard rule for children: **never read full-set `.tex` files.**
5. **Spawn the block agents in parallel** (do not override the model). Each returns its questions LaTeX + worked-answer rows.
6. **Assemble the section fragments** to a scratch dir (see [Assembly](#assembly)): `papers/<group>/<name>/.build/sec_<code>.tex` (questions) and `sec_<code>_ans.tex` (answer rows).
7. **Similarity gate (per section)** — run the [similarity-test](../similarity-test/SKILL.md) script in **candidate mode** on `sec_<code>.tex` against the existing full sets' same section, writing to a temp report (not `latest.json`):
   ```bash
   python3 .cursor/skills/similarity-test/scripts/similarity_check.py \
     --candidate papers/<group>/<name>/.build/sec_<code>.tex \
     --section <CODE> --candidate-label <name>-draft \
     --sets <existing set numbers> \
     --json similarity-reports/_candidate_<CODE>.json
   ```
   If `result.pass` is false, **regenerate only the flagged clone/sister items** (re-dispatch just those to block agents with new types/contexts), **max 2 rounds**. If still failing, escalate to the human with a note rather than looping. Writing sections (PW/CW) and any section without a comparable corpus skip this gate. Delete the temp report when done.
8. **Return** the section's scratch-file paths (and a one-line status) to the orchestrator. Do **not** compile.

### 3. Block agent (a block of questions)

1. **Write each question, then immediately solve it** — derive the correct A–E answer and a concise worked solution following the briefing's solution-style rules.
2. **Fix defects at the source:** if a question has no single clean answer, an ambiguous/duplicate answer, or numbers that don't resolve cleanly, **rewrite the question** until exactly one option is unambiguously correct. Do **not** emit a flagged/broken item — this embedded check is the main reason Q and A are authored together.
3. **Return** the block's question LaTeX **and** its worked-answer rows (so the section agent can build both the paper fragment and the answer-key fragment).

### Assembly

- Block/section agents write LaTeX fragments to a scratch dir: `papers/<group>/<name>/.build/sec_<code>.tex` and `sec_<code>_ans.tex`. Fragments are **section bodies only** (questions / answer rows) — not full documents.
- The **orchestrator owns the document shell**: preamble, cover page, and `\sectionbanner{...}` / `\ariseendsec{...}` wrappers for both the paper (`papers/<group>/<name>/<name>.tex`) and the key (`papers/answers/<name>_answers/<name>_answers.tex`).
- Concatenate fragments with a **shell command** (`cat`) so large LaTeX never re-enters the model context. Read fragments into context only to debug a compile error in a specific span.
- Remove `.build/` after a clean compile.

### Paper-type collapse (singles & subject sets)

For 1-section (single) or 1–2-section (subject set) papers, **skip the orchestrator fan-out layer**: the main session acts as the section agent directly — plan, spawn block agents, embed Q&A, assemble, and emit **both** the paper and its answer key. Apply the per-section similarity gate only where a comparable full-set corpus exists (M/NR/RC/VR); writing-only subject sets skip the MC similarity gate.

### Fallback if subagents cannot nest

The design assumes a section agent can spawn block agents. If, at runtime, subagents **cannot** spawn their own subagents, each section agent **writes its whole section itself** — same plan, same dependency-aware blocks, same embedded Q&A and per-section similarity gate, just done sequentially in one agent instead of via child block agents. The orchestrator → section-agent fan-out and all gates are unchanged.

## Compiling

The orchestrator compiles **both co-products** to PDF before hand-off (this is the only compile step — section/block agents never compile). From the repo root:

```bash
./compile.sh papers/full_sets/full_set_N                     # build the exam
./compile.sh papers/answers/full_set_N_answers              # build the answer key
```

`compile.sh` auto-detects the engine (`latexmk` -> `pdflatex` -> `pdflatex.exe`) so it works on macOS and Windows/WSL. See [README.md](../../../README.md) for install details.

- **Inspect failures cheaply.** On error, read only the tail of `<name>.log` or grep it for `^!`, `Undefined`, `Error` — never open the generated PDF (it is binary and burns tokens for no benefit).
- **Fix and recompile** until the build is clean (watch especially for unclosed `\begin{center}`/`tikzpicture`, `\needspace` splits, and undefined symbols — see latex-standards.md pitfalls).
- **Locked PDF (Windows/WSL).** If the output PDF is open in a viewer, the file is locked and the build cannot overwrite it. `compile.sh` detects this and prints a clear message — ask the user to close the viewer, then re-run. Do **not** delete or rename the locked file.
- **Tidy up** with `./compile.sh papers/<group>/<name> --clean` to remove aux files while keeping the PDF.

## Paper-Type Rules

### Full set → `papers/full_sets/full_set_N/full_set_N.tex`

- All 6 sections in ARise order: **M → NR → RC → VR → PW → CW**
- Inline cover page (see latex-standards.md)
- Target spec: 35 M / 50 NR / 50 RC / 60 VR / 2 writing tasks, 165 min total, A–E options

### Subject set → `papers/subject_sets/{m|w}_set_N/{m|w}_set_N.tex`

- Relevant sections only (e.g. `w_set` = PW + CW)
- Same macros and section patterns as full_set_2

### Single → `papers/singles/{code}_{name}.tex`

- One section only, matching that section's format from full_set_2
- Prefix codes: `m`, `nr`, `rc`, `vr` (writing singles use descriptive names)

## Token efficiency

Paper assets are huge (a full set is ~3,900 lines / ~170 KB; reading two of them in full can cost 80k+ tokens). Be deliberate:

- **Trust the reference docs.** latex-standards.md, question-generation.md, and sehs-exam-info.md already extract every macro, pattern, and parameter you need. Reading them is usually enough — you rarely need the raw `.tex`.
- **Excerpt, don't ingest.** When you do consult a Tier 1 `.tex`, read a single relevant section with a bounded range or a targeted search, not the whole file. Never read both full sets end to end.
- **Skim Tier 3 singles selectively.** `singles/*.txt` are OCR-noisy idea sources — open only the one(s) for the section you are writing, and only as far as needed.
- **Don't re-read.** Keep a paper you have already loaded in working memory instead of re-reading it; after writing a draft, re-read only the spans you intend to edit.
- **Read build output, not artifacts.** Inspect the log tail or grep for errors; never read the compiled PDF, and don't dump full logs.
- **Don't echo large content.** Write files with the editing tools; do not paste the full paper back into the chat or narrate it line by line.
- **Assemble via files, not context.** Block/section agents write fragments to `.build/`; the orchestrator concatenates them with `cat`. Large LaTeX should pass through **disk**, not the model context — pull a fragment into context only to debug a specific compile error.
- **Brief children, don't make them re-read.** Section agents pass distilled rules + curated excerpts inside the block-agent prompt; block agents never open full-set `.tex` files.

## Originality and diversity

**The most common failure mode:** regenerating the previous full set with swapped numbers, renamed characters, and the same question order. That is unacceptable.

Before writing, build a **question-type plan** per section (stems + formats, not answers) drawn from **multiple** assets. Vary:

- **Question order and mix** — do not mirror another set's 1→35 / 1→50 / 1→60 sequence of types
- **Contexts and settings** — new scenarios, not reskins (e.g. warehouse→data centre, clockmaker→beekeeper)
- **Passages** — new plots, topics, and RC block layout (poem position, dual-passage theme, language-block placement)
- **Diagram types** — rotate chart/geometry styles across sets (bar vs line, triangle vs hexagon, etc.)

**Sister questions** (same structure, different numbers) are fine for **at most ~15%** of items in a section. The rest must use **different stems, formats, or reasoning paths**. Run the [originality checklist](references/question-generation.md#originality-and-anti-cloning) before compile.

**Verify variety with the [similarity-test](../similarity-test/SKILL.md) skill — per section, during generation.** Each section agent runs the script in **candidate mode** on its `.build/sec_<code>.tex` against the existing full sets' same section (see [Workflow step 2.7](#2-section-agent-one-per-section)), and regenerates only the flagged clone/sister items (max 2 rounds) before returning. This replaces the old "generate the whole paper, then audit" loop; there is no separate end-of-run whole-paper similarity pass.

**Banned workflow:** read `full_set_{N-1}` section-by-section and produce a parallel paper. That produces lazy clones even when numbers change.

## Prohibitions

- Do **not** copy formatting from `papers/singles/*.txt`
- Do **not** use `subject_sets/w_set_1.tex` layout as a formatting template
- Do **not** copy section counts from either full set — use sehs-exam-info.md
- Do **not** copy questions verbatim from any content asset
- Do **not** produce a parallel paper that maps question-for-question onto another full set (especially the most recent one)
- Do **not** use a single Tier 1 full set as the only content reference — always cross-read at least two full sets plus relevant singles/subject sets
- Do **not** override the `Task` model param for subagents — they must inherit the orchestrator's model
- Do **not** emit a flagged or knowingly-broken question — fix it at the source (rewrite until one clean A–E answer); the answer key is authored alongside the paper, not deferred
- Do **not** ship the paper without its paired answer key — both are co-products of this skill
- Do **not** treat output as final without human review

## After Human Review

Once approved, the paper joins [`papers/`](../../../papers/) as a content asset for future generation.
