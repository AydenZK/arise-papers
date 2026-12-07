# ARise Education — Exam Paper Repository

This repository creates and maintains high-quality SEHS (Selective Entry High School) practice exam papers for **ARise Education**, a private tutoring company specialising in Victorian selective school entrance exam preparation.

## Purpose

ARise uses AI-assisted paper generation at scale, combined with human review, to produce exam materials efficiently. This repo is the home for:

- **Content assets** — reviewed exam papers in [`papers/`](papers/)
- **Generation standards** — the [`create-papers`](.cursor/skills/create-papers/SKILL.md) skill and its references

## Getting Started

Agents and contributors generating papers should read in this order:

1. This file (AGENTS.md)
2. [`.cursor/skills/create-papers/SKILL.md`](.cursor/skills/create-papers/SKILL.md)
3. Reference docs in [`.cursor/skills/create-papers/references/`](.cursor/skills/create-papers/references/)
4. Relevant content assets in [`papers/`](papers/) — Tier 1 first

### Environment & Tool Integration

This repository is configured to seamlessly share system prompts and agentic behaviors across both **Cursor** and **Claude Code** tools using WSL-compatible symlinks.

*   **Instruction Source of Truth:** `AGENTS.md` 
    *   `CLAUDE.md` is symlinked directly to `AGENTS.md`. Any modifications to core instructions or project guidelines should be authored in `AGENTS.md`.
*   **Agent Skills Source of Truth:** `.cursor/skills/`
    *   Custom workflows (e.g., `create-papers`, `grill-me`) live natively within the `.cursor` directory.
    *   The Claude configuration directory is linked via `.claude/skills -> ../.cursor/skills`, ensuring both tools execute identical, up-to-date tool definitions without file duplication.

## Content Asset Library (`papers/`)

Everything in `papers/` is a **content asset**, tiered by quality and relevance:

| Tier | Directory | Description |
|------|-----------|-------------|
| **1 — Highest** | [`papers/full_sets/`](papers/full_sets/) | Reviewed gold-standard complete exams (`full_set_1/full_set_1.tex`, `full_set_2/full_set_2.tex`) |
| **2** | [`papers/subject_sets/`](papers/subject_sets/) | Focused subject packs (e.g. maths, writing) |
| **3** | [`papers/singles/`](papers/singles/) | Sister-company PDF→text references — content ideas only, never formatting |
| **Growing** | New reviewed papers | Generated papers join the library after human review |

When generating new content, consult **Tier 1 first**, then Tier 2/3 for additional ideas in the relevant subject.

## Formatting Standard

LaTeX structure and macros are defined by [`papers/full_sets/full_set_2/full_set_2.tex`](papers/full_sets/full_set_2/full_set_2.tex) and documented in [`.cursor/skills/create-papers/references/latex-standards.md`](.cursor/skills/create-papers/references/latex-standards.md).

New papers are monolithic `.tex` files following that structure. Each `.tex` lives in its own per-file folder (`papers/<group>/<name>/<name>.tex`) so build artifacts stay contained. Section parameters (counts, timings, A–E options) come from [`.cursor/skills/create-papers/references/sehs-exam-info.md`](.cursor/skills/create-papers/references/sehs-exam-info.md).

## Exam Structure

ARise practice papers have six sections in this order:

| Code | Section | Time | Questions |
|------|---------|------|-----------|
| M | Mathematics | 30 min | 35 |
| NR | Numerical Reasoning | 30 min | 50 |
| RC | Reading Comprehension | 35 min | 50 |
| VR | Verbal Reasoning | 30 min | 60 |
| PW | Persuasive Writing | 20 min | 1 task |
| CW | Creative Writing | 20 min | 1 task |

## Paper Types and Naming

Each `.tex` lives in its own folder named after the file (path pattern `papers/<group>/<name>/<name>.tex`). Singles remain flat `.txt` reference files.

| Type | Output path | Example |
|------|-------------|---------|
| Full set | `papers/full_sets/full_set_N/full_set_N.tex` | `full_set_3/full_set_3.tex` |
| Answer key | `papers/answers/full_set_N_answers/full_set_N_answers.tex` | `full_set_3_answers/full_set_3_answers.tex` |
| Subject set | `papers/subject_sets/{m\|w}_set_N/{m\|w}_set_N.tex` | `m_set_1/m_set_1.tex`, `w_set_2/w_set_2.tex` |
| Single | `papers/singles/{code}_{name}.txt` | `m_hearts.txt`, `vr_maple.txt` |

## Answer Keys (`papers/answers/`)

Answer keys pair with full sets and are distributed to students:

| Exam paper | Answer key |
|------------|------------|
| `papers/full_sets/full_set_N/full_set_N.tex` | `papers/answers/full_set_N_answers/full_set_N_answers.tex` |

Keys list MC answers (A–E) and explanations for Sections 1–4, plus writing review guidance for Sections 5–6.

## Compiling

Compiling each paper to PDF is the **final step** of generation — a paper is not done until it builds cleanly. Use the cross-platform helper from the repo root:

```bash
./compile.sh papers/full_sets/full_set_N            # exam
./compile.sh papers/answers/full_set_N_answers      # answer key
./compile.sh papers/full_sets/full_set_N --clean    # remove aux files, keep PDF
```

`compile.sh` auto-detects the engine (`latexmk` -> `pdflatex` -> `pdflatex.exe`), so it works on macOS and Windows/WSL with no per-machine command changes. Full install and usage details are in [README.md](README.md).

When a build fails, read only the tail of the `.log` (or grep it for errors) — never open the generated PDF binary. If the output PDF is open in a viewer, the file is locked and the build cannot overwrite it; `compile.sh` detects this and asks you to close the viewer and re-run. Do not delete or rename the locked file.

## Token Efficiency

Content assets are large (a full set is ~3,900 lines / ~170 KB). Reading them carelessly wastes a lot of tokens, so agents must read deliberately:

- **Prefer the reference docs over raw papers.** The files in [`.cursor/skills/create-papers/references/`](.cursor/skills/create-papers/references/) already distill the formatting, content rules, and section parameters. They are usually all you need.
- **Excerpt large `.tex`/`.txt` files** with bounded line ranges or targeted searches; do not read full sets (or both at once) end to end.
- **Avoid re-reading** files already loaded this session, and re-read only the spans you are about to edit.
- **Inspect build output, not artifacts** — log tails and error greps, never the compiled PDF.
- **Don't echo large file contents** back into the conversation; edit files with the tools and summarise briefly.

The [create-papers](.cursor/skills/create-papers/SKILL.md) skill restates these rules in workflow context.

## Skills

Use the **[create-papers](.cursor/skills/create-papers/SKILL.md)** skill for all paper generation. It runs a parallel, section-by-section pipeline (an orchestrator spawns one section agent per section, each spawning block agents on the same model), **authors every question together with its verified answer**, gates each section for similarity during generation, and **emits both the exam paper and its paired answer key** as co-products.

Use the **[create-answers](.cursor/skills/create-answers/SKILL.md)** skill as the standalone **refresh / verify** path for answer keys — for papers that have no key yet, or to re-derive and correct an existing key. New papers from create-papers already ship with their key, so this skill is not needed for them.

Use the **[similarity-test](.cursor/skills/similarity-test/SKILL.md)** skill to audit cross-paper repetition. It scores per-section question similarity across the full sets and writes a structured result (`similarity-reports/latest.json`). It also provides a **candidate mode** that scores a single in-progress section against the corpus, which `create-papers` uses as a per-section variety gate during generation.

## Reference Docs

| File | Purpose |
|------|---------|
| [`sehs-exam-info.md`](.cursor/skills/create-papers/references/sehs-exam-info.md) | Exam spec — single source of truth for section parameters |
| [`latex-standards.md`](.cursor/skills/create-papers/references/latex-standards.md) | LaTeX formatting, macros, section patterns |
| [`question-generation.md`](.cursor/skills/create-papers/references/question-generation.md) | Content rules per section, asset tier usage |
| [`arise-background.md`](.cursor/skills/create-papers/references/arise-background.md) | Company background, brand voice, copyright |
