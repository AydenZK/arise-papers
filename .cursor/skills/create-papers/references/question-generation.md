# Question Generation Best Practices

## Content Asset Tiers

Everything in [`papers/`](../../../papers/) is a **content asset**. Consult assets in tier order when generating new questions.

| Tier | Location | How to use |
|------|----------|------------|
| **1 — Highest** | [`papers/full_sets/full_set_1/full_set_1.tex`](../../../papers/full_sets/full_set_1/full_set_1.tex), [`full_set_2.tex`](../../../papers/full_sets/full_set_2/full_set_2.tex) | Primary reference — both are gold-standard complete exams. Read both for question style, passage types, difficulty, and section patterns. |
| **2** | [`papers/subject_sets/`](../../../papers/subject_sets/) | Section-level content (e.g. writing prompts from `w_set_1.tex`). Good for subject-pack ideas. |
| **3** | [`papers/singles/`](../../../papers/singles/) | Sister-company PDF→text conversions. **Content ideas only** — never copy formatting. Expect OCR noise and non-ARise style. |
| **Growing** | New reviewed papers in `papers/` | After human review, generated papers join the library as content assets (and formatting assets once they meet ARise standards). |

**Section parameters** (counts, timings, A–E options) always come from [`sehs-exam-info.md`](sehs-exam-info.md), not from asset files. Tier 1 full sets use older or partial counts in places — do not copy their section parameters.

**Formatting** comes from [`latex-standards.md`](latex-standards.md) / [`full_set_2.tex`](../../../papers/full_sets/full_set_2/full_set_2.tex).

## Core Principles

1. **Academic rigor** — Challenge high-achieving Year 8–9 students; require genuine thinking
2. **Clarity** — Unambiguous stems; one clearly correct answer; no trick wording
3. **Authenticity** — Mirror SEHS question types and difficulty; match real exam conditions
4. **Originality** — Create new questions inspired by assets, not copied from them
5. **Educational value** — Distractors should reflect common errors and misconceptions

> **Author each question together with its verified answer.** In the [create-papers](../SKILL.md) workflow every question is solved at the moment it is written: derive the correct A–E answer and a concise worked solution (per the [create-answers](../../create-answers/references/latex-standards.md) solution-style rules) before moving on. If a question has no single clean answer or an ambiguous one, **rewrite the question** until exactly one option is unambiguously correct — never ship a broken item. This catches defects at the source and produces the answer key as a co-product.

## General MC Guidelines

- Five options (A–E), one correct answer
- Distractors plausible but definitively wrong
- Options roughly equal in length; grammatically parallel
- No "all of the above" / "none of the above"
- Age-appropriate language; precise mathematical notation
- No outside knowledge required (especially RC)

---

## M — Mathematics (35 questions, 30 min)

**Reference content:** `full_set_2.tex` Section 1 (diagrams, word problems); `full_set_1.tex` for additional variety and harder multi-step items.

### Content areas

- **Algebra:** Equations, substitution, simplifying expressions, patterns
- **Geometry:** Area, perimeter, volume, angles, coordinate geometry — often with TikZ diagrams
- **Number:** Fractions, decimals, percentages, ratios, order of operations
- **Data:** Interpreting bar charts (pgfplots), tables, mean/median/range, probability

### Patterns from ARise papers

- Word problems with real-world context (school projects, shops, sports)
- Multi-step: solve for a variable, then evaluate a related expression
- Geometry with labelled diagrams — exterior angles, triangles, rectangles, 3D shapes (prisms)
- Data questions linked to charts: "A student is chosen at random… what is the probability…"
- Questions with given information in an `itemize` list before the stem

### Guidelines

- No calculator; mental math must be reasonable (e.g. $12 \times 15$, not $347 \times 893$)
- Include 4–6 questions with diagrams (`\hqn` + TikZ/pgfplots)
- Mix computational and conceptual questions
- Distractors from common errors: wrong operation, off-by-one, forgetting unit conversion

---

## NR — Numerical Reasoning (50 questions, 30 min)

**Reference content:** `full_set_2.tex` Section 2; `full_set_1.tex` NR sections; `singles/nr_*.txt` for additional pattern ideas.

### Question types

- **Number sequences:** Find the next term; identify the rule (multiply, add, alternating)
- **Number grids/matrices:** Missing value in a 3×3 table with an underlying pattern
- **Shared-data tables:** "Use the table below to answer Questions X and Y" — ratio, comparison, median
- **Quantitative word problems:** Profit, rate, distance, averages (lighter computation than M)
- **Code puzzles:** Letter-to-number mappings, symbol grids
- **Pattern groups:** `[20, 4, 5]` style triplets with a relationship rule
- **Logic puzzles:** Clock problems, scheduling, ranking

### Patterns from ARise papers

- Compact options on one line: `\item 12\item 13\item 14\item 16\item 18`
- Grids with `\textbf{?}` for missing cells
- Real-world tables (Melbourne suburbs, sales data, zoo feed calculations)
- Triangle/crossword-style logic: "centre value = product of corners ÷ sum"

### Guidelines

- Focus on pattern discovery, not heavy calculation
- Include 3–5 shared-data question clusters (2 questions per table/chart)
- Progress from simpler sequences to multi-step pattern rules
- Elegant patterns with a clear "aha" — avoid arbitrary number tricks

---

## RC — Reading Comprehension (50 questions, 35 min)

**Reference content:** `full_set_3.tex` RC section (long-passage mix); `full_set_1.tex` and `full_set_2.tex` for additional patterns; `singles/rc_*.txt` for topic ideas.

### Passage length tiers

Every 50-question RC section must include **at least 2 long passages** (~1 page each), each carrying **12–15 questions**.

| Tier | Word count | Questions per passage | Use |
|------|------------|----------------------|-----|
| **Long** | 500–700 (~1 page) | 12–15 | Fiction or non-fiction prose — anchor the section |
| **Medium** | 250–400 | 4–10 | Dual passages, medium fiction, extended non-fiction |
| **Short** | Poem (~15–20 lines) | 6–7 | Poetry, compact extracts |
| **Language blocks** | No passage | 3–6 | Grammar, punctuation, spelling, vocabulary |

### Example mix (50 questions)

| Block | Type | Questions |
|-------|------|-----------|
| Long fiction | *The Clockmaker's Niece* style | 1–13 |
| Poem | Short | 14–19 |
| Language | Grammar/vocab | 20–23 |
| Long non-fiction | Science/society topic | 24–36 |
| Dual passage | Two perspectives | 37–43 |
| Medium fiction | Narrative | 44–47 |
| Language | Idiom/usage | 48–50 |

Adjust ranges as needed; preserve the **2 long + language blocks + variety** principle.

### Passage types

- **Fiction prose** — original ARise compositions with narrative arc; at least one **long** piece
- **Poetry** — figurative language, tone, structure
- **Non-fiction / informational** — science, history, environment; at least one **long** piece
- **Dual passages** — two texts on a related theme for comparison
- **Language blocks** — no passage; grammar, punctuation, spelling (interspersed or grouped)

### Question types per passage (scale with length)

- **Long passages (12+ Qs):** main idea, multiple detail, inference, vocabulary in context, author's purpose/technique, tone, structure
- **Medium (4–10 Qs):** mix of detail, inference, comparison (dual passages)
- **Poem (6–7 Qs):** imagery, theme, word meaning, speaker attitude

### Passage presentation

Long passages — **breakable** tcolorbox (see [`latex-standards.md`](latex-standards.md)):

```latex
\noindent\textbf{Read the following passage to answer Questions 1--13.}

\begin{tcolorbox}[breakable,colback=white,colframe=medgray,arc=1mm,boxrule=0.5pt]
  \small
  [Long passage — 8+ paragraphs]

  \hfill\small\textit{Title}
\end{tcolorbox}
```

### Guidelines

- All questions answerable from the passage alone
- Mix literal, inferential, and evaluative questions within each passage
- Long passages justify more questions — do not pad short texts with 15 questions
- Original compositions only; passage footer is title only (right-aligned italic)
- Vary genres and topics across the 50 questions

---

## VR — Verbal Reasoning (60 questions, 30 min)

**Reference content:** `full_set_2.tex` Section 4; `full_set_1.tex` VR sections; `singles/vr_*.txt` for puzzle and analogy ideas.

### Question types (vary throughout section)

- **Synonyms / antonyms:** "Most similar in meaning to ELOQUENT?"
- **Analogies:** "PERSIST is to ENDURE as WAVER is to ___"
- **Word classification:** Which word does NOT belong; which fits as a fourth
- **Sentence completion:** Contrast signals ("Despite her ___ approach…")
- **Dictionary ordering:** "Which word would come third in a dictionary?"
- **Anagram puzzles:** "Which option, when rearranged, does NOT make a musical instrument?"
- **Word-picture puzzles:** Visual box representing a phrase
- **Verbal logic:** Ranking/ordering from given constraints
- **Language codes:** Simple invented-language translation
- **Context meaning:** "What is the meaning of LAMINATE in this sentence?"
- **Scenario reasoning:** Short situational logic (vet, teacher, etc.)

### Guidelines

- Sophisticated vocabulary appropriate for gifted Year 8–9 learners
- Avoid archaic or obscure words unless defined in context
- Test word relationships and reasoning, not just vocabulary size
- Include 2–3 puzzle-style questions (word pictures, anagrams, codes)
- Vary format every 3–5 questions to maintain engagement

---

## PW — Persuasive Writing (1 task, 20 min)

**Reference content:** `full_set_2.tex` Section 5; `subject_sets/w_set_1.tex` for additional prompt topics (content only, not formatting).

### Prompt structure

1. **Background information box** — balanced context presenting both sides of an issue (3–4 short paragraphs)
2. **Writing task box** — bold quoted statement; "Write a persuasive piece either for or against"
3. **Criteria bullets** — position, reasons, counterargument, persuasive techniques, word count
4. **Planning space** + **lined response area**

### Good prompt topics

- School policy (phones, uniforms, homework, four-day week)
- Community/environment (plastic bans, parks, public transport)
- Social issues age-appropriate for Year 8–9 (community service, screen time, team sports)
- Issues with genuine arguments on both sides

### Guidelines

- Target **200–280 words**
- Background info should enable evidence use without requiring research
- Prompt must allow either position to be argued convincingly
- Include bullet criteria matching SEHS assessment expectations

---

## CW — Creative Writing (1 task, 20 min)

**Reference content:** `full_set_2.tex` Section 6; `full_set_1.tex` and `w_set_1.tex` for prompt variety.

### Prompt types

- **Story starter:** "Write a story that begins with…"
- **Scenario:** "A letter arrives at your door addressed to someone who moved away years ago…"
- **"What if":** Unexpected ability or situation
- **Descriptive:** A place, moment, or character focus

### Guidelines

- Target **200–280 words**
- Open-ended enough for diverse interpretations
- Achievable complete narrative arc in 20 minutes
- Criteria should cover: engaging opening, descriptive language, structure, grammar/spelling, originality
- No specialised knowledge required

---

## Originality and anti-cloning

**Sister questions** = same reasoning structure and stem shape as an existing item, with only names/numbers/context swapped (e.g. warehouse folders → data-centre files; clockmaker niece → apiary ledger; chef cake slices → baker loaf slices).

### Rules for new full sets

| Rule | Target |
|------|--------|
| Sister questions per section | **≤ 15%** of items (e.g. ≤ 5 of 35 M, ≤ 8 of 50 NR) |
| Parallel mapping to one existing set | **Forbidden** — no 1:1 correspondence across an entire section |
| Primary content reference | **At least two** Tier 1 sets **plus** Tier 2/3 singles for the section being written |
| Newest set as sole template | **Forbidden** — do not walk `full_set_{N-1}` and reskin |

### Diversity sources (rotate across sets)

When planning a section, deliberately pull **different** patterns from the library:

| Section | Rotate across |
|---------|----------------|
| **M** | `full_set_2` itemize + line graphs + hexagon angles; `full_set_1` polygons, bearings, probability-from-words; `singles/m_*.txt` nutrition labels, ordering, factorising |
| **NR** | `singles/nr_*.txt` age/work-rate grids; `full_set_1` catering tables; avoid repeating the same opening 10-question arc as any existing set |
| **RC** | New passage genres and block order; `singles/rc_*.txt` for topic ideas only; never reuse another set's long-fiction apprenticeship/craft-loss arc |
| **VR** | `singles/vr_*.txt` spelling-in-context, bridge words, wheel games; vary opening question type (not always synonym Q1) |
| **PW/CW** | `subject_sets/w_set_1.tex` + prior sets — **new debate topic and creative prompt** each set |

### Pre-compile originality checklist

Before compiling, spot-check **every 5th question** (and any that feel familiar) against `full_set_1`, `full_set_2`, and `full_set_3`:

- [ ] Would a tutor describe this as "the same question with different numbers"? If yes for more than ~15% of a section → rewrite those items.
- [ ] Does the section's **question-type sequence** differ from the most recent full set? (e.g. if Set 3 opens M with powers-of-2 warehouse, Set 4 must not open with powers-of-2 hierarchy.)
- [ ] Are RC passages **new compositions** with distinct plot/topic, not the same narrative beat (elder craftsperson, environmental explainer, school-policy debate)?
- [ ] Are writing prompts **new issues/scenarios**, not reskins of prior sets?

### Red flags (rewrite immediately)

- Same first 5 NR question types in the same order as another set (slice-cutting → grid → profit → sequence → suburb table)
- Long RC fiction about a teenager inheriting a skilled relative's workshop/trade
- VR Q2 = vertical word-picture idiom puzzle in a set that already used that slot in the previous set
- M bar chart + linked Q14/Q28 mean/total pattern copied from the prior set

---

## Review Checklist

### All questions
- ✓ Clear, unambiguous wording
- ✓ Single correct answer (MC) or achievable prompt (writing)
- ✓ Age-appropriate (Year 8–9)
- ✓ Original content (inspired by assets, not copied)
- ✓ Correct section question count per sehs-exam-info.md

### Multiple-choice
- ✓ Five plausible options (A–E)
- ✓ Distractors reflect common errors
- ✓ No calculator required (M, NR)

### Reading
- ✓ Answerable from passage alone
- ✓ Mix of question types per passage

### Writing
- ✓ Completable in 20 minutes
- ✓ Clear genre and task
- ✓ 200–280 word target stated

---

## Common Pitfalls

| Avoid | Do instead |
|-------|------------|
| Copying questions from Tier 1/2/3 assets verbatim | Use assets for style and difficulty calibration only |
| Copying section counts from `full_set_1` or `full_set_2` | Use sehs-exam-info.md target spec |
| Copying formatting from `singles/*.txt` | Use latex-standards.md / `full_set_2.tex` |
| Calculator-dependent arithmetic | Keep numbers mental-math friendly |
| Passages requiring outside knowledge | All RC answers must be in the text |
| Ambiguous MC with two defensible answers | One option clearly correct |
| Overly simple questions (2+2=?) | Challenge high-achieving students |
| Reskinning the previous full set question-for-question | Cross-read multiple assets; ≤15% sister questions; new passages and prompts |
| Using only `full_set_{N-1}` as content template | Sample `full_set_1`, `full_set_2`, singles, and subject sets before writing |

---

**Remember:** Tier 1 full sets calibrate style and difficulty — they are not templates to parallel. Generate original, exam-aligned questions at the target spec in sehs-exam-info.md, formatted per latex-standards.md.
