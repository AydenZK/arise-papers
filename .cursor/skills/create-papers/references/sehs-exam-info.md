# SEHS Exam Format and ARise Practice Spec

## Exam Overview

The **Selective Entry High School (SEHS) entrance exam** assesses skills essential for success at Victoria's selective entry high schools. Admission is highly competitive — thousands of students compete for limited spots each year.

**Key facts:**
- Administered annually, typically in **June**
- Students sit at designated testing centres across Victoria
- **Total duration: 165 minutes** (2 hours 45 minutes)
- **195 multiple-choice questions + 2 writing tasks**
- **Five options (A–E)** per multiple-choice question
- **No calculators**; no negative marking

## ARise Section Codes and Order

ARise practice papers use six sections in this order (not the official exam sitting order):

| Order | Code | ARise name | Official SEHS name | Time | Questions |
|-------|------|------------|---------------------|------|-----------|
| 1 | **M** | Mathematics | Reasoning – Mathematics | 30 min | 35 |
| 2 | **NR** | Numerical Reasoning | General Ability – Quantitative | 30 min | 50 |
| 3 | **RC** | Reading Comprehension | Reasoning – Reading | 35 min | 50 |
| 4 | **VR** | Verbal Reasoning | General Ability – Verbal | 30 min | 60 |
| 5 | **PW** | Persuasive Writing | Writing – Persuasive | 20 min | 1 task |
| 6 | **CW** | Creative Writing | Writing – Creative | 20 min | 1 task |
| | | | **TOTAL** | **165 min** | **195 + 2 tasks** |

**Target format rules for all new papers:**
- Five answer options (A–E) for every multiple-choice question
- One clearly correct answer per question
- No calculators in any section
- No penalty for incorrect answers — students should attempt every question
- Each section timed separately under exam conditions

## Official Exam Context

The real SEHS exam tests the same six skill areas but may use different section labels and sitting order. ARise papers mirror the **content, difficulty, and rigor** of the official exam while using ARise naming and section order above.

### What Makes the SEHS Exam Challenging

1. **Time pressure** — roughly 40 seconds per MC question in reasoning sections; only 20 minutes per writing task
2. **Breadth** — wide range of question types across mathematics, reading, verbal, and quantitative reasoning
3. **High-level thinking** — analysis, inference, multi-step problem-solving, pattern recognition
4. **Stamina** — nearly 3 hours of sustained concentration with limited breaks

## Section Breakdown

### M — Mathematics (30 min, 35 questions)

**Skills:** Problem-solving, algebra, geometry, measurement, data interpretation, numerical reasoning.

**Question types:** Word problems, equations, geometry (including diagrams), fractions/decimals/percentages, ratios, charts and tables.

**Requirements:** No calculator; mental math must be reasonable; multi-step problems appropriate.

### NR — Numerical Reasoning (30 min, 50 questions)

**Skills:** Number sequences, pattern recognition, abstract quantitative reasoning, logical thinking with numbers.

**Question types:** Sequences, number grids/matrices, quantitative analogies, shared-data table questions, code puzzles, rate/ratio problems.

**Requirements:** Focus on elegant, discoverable patterns; avoid tedious computation.

### RC — Reading Comprehension (35 min, 50 questions)

**Skills:** Critical reading, inference, text analysis, vocabulary in context, author's purpose and technique.

**Question types:** Passage-based comprehension (fiction, non-fiction, poetry), vocabulary in context, main idea, inference, text structure, dual-passage comparison.

**Requirements:** All questions answerable from the passage alone; no outside knowledge required; mix of literal, inferential, and evaluative questions. Include **at least 2 page-long passages** (500–700 words), each with **12–15 questions**; shorter poems, dual passages, and language blocks fill the remainder. See [`question-generation.md`](question-generation.md).

### VR — Verbal Reasoning (30 min, 60 questions)

**Skills:** Vocabulary, verbal analogies, verbal logic, word relationships, language patterns.

**Question types:** Synonyms/antonyms, analogies, word classification, sentence completion, verbal puzzles, logical ordering, dictionary ordering.

**Requirements:** Sophisticated but age-appropriate vocabulary (Year 8–9); test reasoning with words, not rote memorisation.

### PW — Persuasive Writing (20 min, 1 task)

**Skills:** Argumentative writing, structure, evidence, persuasive techniques.

**Format:** Background information box, clear writing task/prompt, planning space (not assessed), lined response area. Target **200–280 words**.

**Assessment focus:** Clear position, logical structure, supporting reasons, counterargument, persuasive language, grammar/spelling.

### CW — Creative Writing (20 min, 1 task)

**Skills:** Narrative writing, descriptive language, creativity, story structure.

**Format:** Writing task prompt (story starter, scenario, or open prompt), planning space, lined response area. Target **200–280 words**.

**Assessment focus:** Engaging narrative, descriptive language, structure, originality, grammar/spelling.

## Content Asset Library

All files in [`papers/`](../../../papers/) are **content assets**, tiered by quality and relevance:

| Tier | Location | Use |
|------|----------|-----|
| **1 — Highest** | [`papers/full_sets/full_set_1/full_set_1.tex`](../../../papers/full_sets/full_set_1/full_set_1.tex), [`full_set_2.tex`](../../../papers/full_sets/full_set_2/full_set_2.tex) | Primary content reference — both are gold-standard complete exams |
| **2** | [`papers/subject_sets/`](../../../papers/subject_sets/) | Section-level content (e.g. writing prompts) |
| **3** | [`papers/singles/`](../../../papers/singles/) | Sister-company content ideas only — never copy formatting |
| **Growing** | New reviewed papers | Join the library after human review |

**Answer keys (co-product of generation):** Student-facing keys live in [`papers/answers/`](../../../papers/answers/) and pair with full sets (e.g. `full_set_3.tex` → `full_set_3_answers.tex`). The [create-papers](../SKILL.md) workflow now **emits the key alongside the paper** — each question is authored together with its verified answer. The [create-answers](../../create-answers/SKILL.md) skill is the **standalone refresh / verify path** for papers that already exist or were made outside the pipeline.

**Formatting standard:** LaTeX structure and macros are derived from [`papers/full_sets/full_set_2/full_set_2.tex`](../../../papers/full_sets/full_set_2/full_set_2.tex). RC long-passage patterns follow [`full_set_3.tex`](../../../papers/full_sets/full_set_3/full_set_3.tex). See [`latex-standards.md`](latex-standards.md).

### Known gaps in current assets

[`full_set_2.tex`](../../../papers/full_sets/full_set_2/full_set_2.tex) is the formatting reference but deviates from this target spec:

- Uses **A–D** (4 options) — generate **A–E** for new papers
- NR: **45 questions** — target is **50**
- RC: **30 min / 36 questions** — target is **35 min / 50**
- Total time listed as **2h 40m** — target is **165 min**

[`full_set_1.tex`](../../../papers/full_sets/full_set_1/full_set_1.tex) is Tier 1 content but uses older counts (60 M, 50 NR, etc.) — use for question style and variety, not section parameters.

## Quality Checklist

Before finalising any practice paper:

- ✓ Correct number of questions per section (per table above)
- ✓ Correct time allocation per section
- ✓ Five answer options (A–E) for all multiple-choice
- ✓ One clearly correct answer per question
- ✓ Plausible distractors based on common errors
- ✓ No ambiguous questions
- ✓ No calculator-dependent math
- ✓ Age-appropriate content (Year 8–9)
- ✓ ARise LaTeX formatting (see latex-standards.md)
- ✓ Copyright notice: © ARise Tutoring 2026

---

**Remember:** Our practice materials should authentically prepare students for the competitive SEHS exam in format, difficulty, and rigor. Use Tier 1 content assets for inspiration; follow this spec for all section parameters.
