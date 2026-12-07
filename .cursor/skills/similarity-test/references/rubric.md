# Similarity Rubric (AI layer)

The script (`scripts/similarity_check.py`) gives objective surface signals. This
file is the **AI judgement layer**: it catches what lexical overlap misses —
shared question *types*, repeated stem *styles*, and reskinned contexts that
read as clones even when wording differs.

Read this only after running the script. Work from `latest.json`; open the
papers themselves only to confirm flagged pairs (token-efficient: read the
specific `\qn`/`\mcq` lines, never whole sections).

## Question-type taxonomy

Tally, per section, how many distinct types appear and how many recur across
sets. A healthy 4-set spread covers most types with little recurrence; clones
reuse the same few types in the same slots.

| Section | Recognised types (non-exhaustive) |
|---------|-----------------------------------|
| **M** | linear-equation solve, ratio/proportion, percentage change, fraction arithmetic, sequence/nth-term, geometry-angle (triangle/parallel-lines/polygon), area/volume/surface, mean/median from table, probability, bar/line-chart read, factorising, speed/distance/time, simultaneous reasoning |
| **NR** | number-grid missing value, sequence-next-term, symbol-substitution, letter/number coding, work-rate/age, table/catering totals, profit/cost, calendar/clock logic, fraction-of-quantity, pattern-matrix |
| **RC** | long fiction, medium fiction, poetry, non-fiction/informational, dual-passage compare, vocabulary-in-context, inference, author-purpose/tone, grammar/language block, sequence/structure |
| **VR** | synonym, antonym, analogy, odd-one-out, word-picture/idiom puzzle, letter-series, embedded/hidden word, sentence completion, logical ordering, code/cipher |
| **PW** | debate topic + stance (the *issue*) |
| **CW** | prompt genre + scenario (the *stimulus*) |

## Classifying flagged pairs

For each pair the script flags, label it:

- **clone** — same type AND same structure; only numbers/names/context swapped
  (the `numbers-masked` kind at score ~1.0 is almost always this). Counts fully
  against variety.
- **sister** — same type and reasoning path, meaningfully different framing.
  Acceptable in moderation (the create-papers budget is <=15% per section).
- **coincidental** — shared vocabulary but genuinely different task. Discount it.

## Repetition Score (0-100, higher = worse)

The script computes a deterministic score per section:
`100 * (0.6*clone_rate + 0.25*sister_rate + 0.15*mean_pair_cosine)`.

Adjust it up or down (typically +/-10) from your judgement, then record the
final number in `repetition_score`. Reasons to adjust:

- **Up:** same type appears in the **same question slot** across sets; RC reuses
  a narrative beat (e.g. inheriting a craftsperson's workshop); writing prompts
  reskin the same issue; option *values* (not just structure) repeat.
- **Down:** flagged pairs are mostly coincidental; sets genuinely vary order and
  context even where a type recurs.

### Bands and targets

| Score | Band | Meaning |
|-------|------|---------|
| 0-25 | healthy | Good variety; students see breadth |
| 26-45 | acceptable | Some repetition, within tolerance |
| 46-70 | too-repetitive | Students can rote-learn a few patterns — rewrite |
| 71-100 | clones | Effectively the same paper with numbers changed |

Default targets (overridable): `section_max = 40`, `overall_max = 35`.
`pass = repetition_score <= target`. Overall passes only if the overall score
is within `overall_max` AND every measured section passes.

## Filling the JSON judgement fields

For each section add:

- `type_coverage`: `{"types_seen": N, "types_repeated": N, "types_missing": [...]}`
  using the taxonomy above. `types_repeated` = types that appear in 3+ sets.
- `recommendations`: 1-3 concrete, actionable variety fixes that feed back into
  `create-papers`, e.g. "Replace the solve-for-x linear equation in 3 of 4 sets
  with distinct algebra types (simultaneous, inequality, formula rearrange)."

Keep recommendations specific to flagged clones — they are the regeneration
brief a consuming skill acts on.
