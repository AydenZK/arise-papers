# LaTeX Standards

All formatting guidance is derived from [`papers/full_sets/full_set_2/full_set_2.tex`](../../../papers/full_sets/full_set_2/full_set_2.tex), the **formatting standard** for ARise papers. Content comes from the tiered asset library (see [`sehs-exam-info.md`](sehs-exam-info.md)); this document covers structure and LaTeX only.

**Important:** `full_set_2.tex` currently uses **A–D** (4 options). All **new papers must use A–E** (5 options). Adjust the `enumerate` setup and cover-page instructions accordingly.

## Document Setup

### Document class and packages

```latex
\documentclass[11pt,a4paper]{article}

\usepackage[left=2cm, right=2cm, top=2cm, bottom=2cm]{geometry}
\usepackage{amsmath,amssymb}
\usepackage{fancyhdr}
\usepackage{enumitem}
\usepackage{helvet}
\renewcommand{\familydefault}{\sfdefault}
\usepackage[T1]{fontenc}
\usepackage{textcomp}
\usepackage{array,colortbl,booktabs,tabularx}
\usepackage{tcolorbox}
\tcbuselibrary{breakable}
\usepackage{xcolor}
\usepackage{tikz}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\usepackage{multicol}
\usepackage{pgffor}
\usepackage{graphicx}
\usepackage{needspace}
\usetikzlibrary{calc,arrows.meta,angles,quotes,intersections}
```

Papers are **monolithic `.tex` files** — include the full preamble inline; do not use a separate shared template file.

### Brand colours

```latex
\definecolor{arisegray}{RGB}{70,70,70}
\definecolor{lightgray}{RGB}{240,240,240}
\definecolor{medgray}{RGB}{180,180,180}
\definecolor{ariseblack}{RGB}{15,15,15}
```

### Page layout

```latex
\pagestyle{fancy}
\fancyhf{}
\fancyfoot[C]{Page \thepage}
\fancyfoot[R]{\textcopyright\ ARise Tutoring 2026}
\renewcommand{\headrulewidth}{0.5pt}
\renewcommand{\footrulewidth}{0.5pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
```

### Answer options (target: A–E)

```latex
\setlist[enumerate]{label=\textbf{\Alph*.}, leftmargin=1.5cm, itemsep=2pt}
```

Each `enumerate` block must contain **five** `\item` entries for multiple-choice questions.

## Custom Commands

Define these in the preamble (from `full_set_2.tex`):

### `\sectionbanner{title}`

Dark grey full-width section header with white bold text.

```latex
\newcommand{\sectionbanner}[1]{%
  \begin{tcolorbox}[colback=arisegray,colframe=ariseblack,
    width=\textwidth,arc=0mm,boxrule=0pt,top=5pt,bottom=5pt]
    \color{white}\Large\textbf{#1}
  \end{tcolorbox}}
```

Example: `\sectionbanner{SECTION 1: MATHEMATICS}`

### `\sectioninfo{time}{questions}{calculator}`

Light grey info box with time, question count, and calculator policy.

```latex
\newcommand{\sectioninfo}[3]{%
  \begin{tcolorbox}[colback=lightgray,colframe=medgray,
    width=\textwidth,boxrule=0.5pt,top=3pt,bottom=3pt]
    \textbf{Time:} #1\quad|\quad\textbf{Questions:} #2\quad|\quad\textbf{Calculators:} #3
  \end{tcolorbox}\vspace{0.25cm}}
```

Typical values:
- MC sections: `{30 minutes}{35 questions}{NOT permitted}` (adjust per section)
- RC: `{35 minutes}{50 questions}{NOT permitted}`
- Writing: `{20 minutes}{1 extended task}{Pen only --- plan first}`

### `\qn{number}` and `\hqn{number}`

Question number formatting:
- `\qn{n}` — standard questions
- `\hqn{n}` — questions with diagrams, charts, or longer stems (slightly more vertical space; italic "Question")

```latex
\newcommand{\hqn}[1]{\needspace{20\baselineskip}\vspace{0.8em}\noindent\textbf{\textit{Question #1}}\par\vspace{0.25em}}
\newcommand{\qn}[1]{\needspace{12\baselineskip}\vspace{0.55em}\noindent\textbf{Question #1}\par\vspace{0.1em}}
```

`\needspace` (from the `needspace` package) inserts a page break when insufficient room remains for the question stem plus all five options. Use `\hqn` for diagram/chart questions — they need more headroom (20 baselineskip vs 12). After generating a paper, compile and spot-check that no question is split mid-page (stem on one page, options on the next).

### `\ariseendsec{section_name}`

End-of-section marker with page break.

```latex
\newcommand{\ariseendsec}[1]{%
  \vspace{0.4cm}
  \begin{center}
    \colorbox{lightgray}{\makebox[0.92\textwidth]{\textbf{END OF #1}}}\\[0.15cm]
    \small\textit{Check your work, then proceed to the next section.}
  \end{center}\newpage}
```

Example: `\ariseendsec{MATHEMATICS SECTION}`

### `\planbox` and `\writinglines`

For writing sections:

```latex
\newcommand{\planbox}{\begin{tcolorbox}[colback=white,colframe=medgray,
    arc=1mm,boxrule=0.5pt,title=\textbf{Planning Space (not assessed)}]
    \vspace{3.8cm}\end{tcolorbox}\vspace{0.3cm}}

\newcommand{\writinglines}[1][16]{%
  \foreach \i in {1,...,#1}{\noindent\rule{\textwidth}{0.3pt}\\[0.52cm]}}
```

Usage: `\planbox` then `\textbf{Your Response:}\\[0.15cm]` then `\writinglines[16]`

## Cover Page (inline — no macro)

The cover page is written inline at the start of `\begin{document}`, not via a `\coverpage` command. Pattern from `full_set_2.tex`:

```latex
\thispagestyle{empty}
\vspace*{1cm}
\begin{center}
  {\Large\textbf{ARISE TUTORING}}\\[0.3cm]
  {\Huge\textbf{YEAR 8 \& 9 SHS PRACTICE EXAM}}\\[0.9cm]
  \begin{tcolorbox}[colback=lightgray,colframe=ariseblack,width=0.70\textwidth,arc=2mm,boxrule=1.5pt]
    \centering
    {\Large\textbf{EXAM SET N}}\\[0.2cm]
    \large Complete Practice Examination
  \end{tcolorbox}
  % Section table with times and question counts (use target spec from sehs-exam-info.md)
  % IMPORTANT INFORMATION box
  % Student Name / Date fields
\end{center}
% DISCLAIMER & COPYRIGHT footer box
\newpage

\raggedright
```

Cover page must list all six sections with **target** times and counts from [`sehs-exam-info.md`](sehs-exam-info.md), and state **five options (A–E)**.

### Body text alignment

Immediately after the cover page `\newpage`, add `\raggedright` so all question stems and prompts are **left-aligned**:

```latex
\newpage

\raggedright

% SECTION 1: MATHEMATICS ...
```

Question text must never be centered. Only use `\begin{center}...\end{center}` for diagrams, charts, and intentional layout elements (cover page, end-of-exam banner). A broken TikZ block that fails to close can leave centering active for the rest of the document — always compile and spot-check alignment after adding diagrams.

## Section Headers

Each section begins with running headers, banner, info box, and instructions:

```latex
\fancyhead[L]{\small\textit{ARise Year 8 \& 9 --- SHS Practice Exam \ |\ Exam Set N}}
\fancyhead[R]{\small\textit{Section 1: Mathematics}}
\sectionbanner{SECTION 1: MATHEMATICS}
\sectioninfo{30 minutes}{35 questions}{NOT permitted}

\textbf{Instructions:} For each question choose the best answer from \textbf{A}, \textbf{B}, \textbf{C}, \textbf{D} or \textbf{E}.
You may write on this paper. No calculators permitted.
```

Update `\fancyhead[R]` for each section.

## Section-Specific Patterns

### Mathematics (M)

- Use `\hqn` for questions with TikZ geometry diagrams or pgfplots bar/line charts
- Inline math with `$...$`; display math with `\[...\]`
- Word problems may include an `itemize` list of given information before the question stem

**Diagram example (TikZ triangle with angles):**

Use named coordinates for `\pic` angle marks. **Do not** put `$...$` calc expressions directly inside the `angle=` argument — this breaks compilation and can center all subsequent text.

#### Interior angle marks (`angles` library)

`\pic{angle=A--B--C}` draws the arc at vertex **B** from ray **B→A** to ray **B→C**, sweeping **counter-clockwise**. There is no automatic “pick the smaller angle” — if you reverse the order, you get the reflex/exterior arc on the opposite side of the vertex.

**Label size:** use `font=\scriptsize` (not `\footnotesize` or `\small` — both read too large inside a small arc). Keep `angle radius=0.5cm` unless the arc overlaps an edge; then nudge with `xshift`/`yshift` on the `\pic` options.

**Standard upward triangle** (base left→right, apex above), drawn as `(Left)--(Right)--(Apex)--cycle`:

| Vertex | Interior arc | Why |
|--------|--------------|-----|
| Left base | `angle=Right--Left--Apex` | CCW from base ray to side toward apex |
| Right base | `angle=Apex--Right--Left` | CCW from side toward apex to base ray |
| Apex | `angle=Left--Apex--Right` | CCW between the two sides inside the triangle |

For triangle $PQR$ with $Q$ and $R$ on the base and $P$ above: `R--Q--P`, `P--R--Q`, `Q--P--R`.

**Checklist after drawing:**
1. Compile and confirm the arc sits **inside** the shape (not below the base or outside the triangle).
2. If the arc is on the wrong side, **swap the first and third vertices** in `angle=`.
3. Mark unknown angles with `\pic` at the correct vertex — not a floating `\node` on a side.

```latex
% ✓ CORRECT — interior angles, scriptsize labels, unknown at vertex P
\begin{center}
  \begin{tikzpicture}[scale=0.95]
    \coordinate (Q) at (0,0);
    \coordinate (R) at (5.5,0);
    \coordinate (P) at (2.2,3.2);
    \draw[thick] (Q)--(R)--(P)--cycle;
    \node[below] at (Q) {$Q$};
    \node[below] at (R) {$R$};
    \node[above] at (P) {$P$};
    \pic[draw,thick,"$38^\circ$" {font=\scriptsize},angle radius=0.5cm]{angle=R--Q--P};
    \pic[draw,thick,"$71^\circ$" {font=\scriptsize},angle radius=0.5cm]{angle=P--R--Q};
    \pic[draw,thick,"$x$" {font=\scriptsize},angle radius=0.5cm]{angle=Q--P--R};
  \end{tikzpicture}
\end{center}

% ✓ CORRECT — parallel lines: use intersections library for transversal crossing points
\coordinate (E) at (1.5,-0.8);
\coordinate (F) at (4.5,2.8);
\draw[thick, name path=AB] (-0.5,2)--(6.5,2);
\draw[thick, name path=CD] (-0.5,0)--(6.5,0);
\draw[thick, name path=EF] (E)--(F);
\path[name intersections={of=AB and EF, by=Ttop}];
\path[name intersections={of=CD and EF, by=Tbot}];
\coordinate (TtopA) at ($(Ttop)+(1,0)$);
\coordinate (TtopE) at ($(Ttop)!0.65!(E)$);
\coordinate (TbotA) at ($(Tbot)+(1,0)$);
\coordinate (TbotF) at ($(Tbot)!0.65!(F)$);
\pic[draw,thick,"$118^\circ$" {font=\scriptsize,xshift=1pt},angle radius=0.5cm]{angle=TtopA--Ttop--TtopE};
\pic[draw,thick,"$y$" {font=\scriptsize},angle radius=0.5cm]{angle=TbotA--Tbot--TbotF};

% ✗ WRONG — inline calc inside angle= breaks \pic parsing
% \pic{angle=($(T1)+(1,0)$)--T1--($(T1)+(-0.35,0.35)$)};

% ✗ WRONG — arbitrary offset coords (not on actual lines) place labels in wrong positions
% ✗ WRONG — angle=P--Q--R at Q sweeps CCW from QP to QR → exterior arc below the base
% ✗ WRONG — font=\footnotesize or font=\small for degree labels (too large for the arc)
```

Every `\begin{tikzpicture}` must have a matching `\end{tikzpicture}` inside its `\begin{center}...\end{center}` block. Test-compile after adding any diagram.

**Chart example (pgfplots):**

```latex
\begin{center}
  \begin{tikzpicture}
    \begin{axis}[ybar, bar width=0.35cm, width=9cm, height=6cm, ...]
      \addplot coordinates {...};
    \end{axis}
  \end{tikzpicture}
\end{center}
```

### Numerical Reasoning (NR)

- Number grids: `\begin{tabular}{|c|c|c|}` with `\textbf{?}` for missing values
- Shared-data questions: `\noindent\textbf{Use the table below to answer Questions X and Y.}`
- Options may be compact: `\item 12\item 13\item 14\item 16\item 18`

### Reading Comprehension (RC)

**Short/medium passages** use a standard `tcolorbox`. **Page-long passages** (500–700 words) use a **breakable** box so text flows across pages:

```latex
\noindent\textbf{Read the following passage to answer Questions 1--13.}

\begin{tcolorbox}[breakable,colback=white,colframe=medgray,arc=1mm,boxrule=0.5pt]
  \small
  [Long passage — 8+ paragraphs, 500--700 words]

  \hfill\small\textit{Title}
\end{tcolorbox}
```

Shorter passages (poems, dual texts, medium fiction) may use a non-breakable box:

```latex
\begin{tcolorbox}[colback=white,colframe=medgray,arc=1mm,boxrule=0.5pt]
  \small
  [Passage text with paragraph breaks]

  \hfill\small\textit{Title}
\end{tcolorbox}
```

See [`full_set_3.tex`](../../../papers/full_sets/full_set_3/full_set_3.tex) RC section for the target long-passage mix.

Passage types: fiction prose (long and medium), poetry, non-fiction/informational (long), dual passages, language/grammar blocks (no passage).

### Verbal Reasoning (VR)

Mix of question formats — analogies, synonyms, word grids, puzzles in light grey boxes, logical ordering, sentence completion. Word-picture puzzles use a small `tcolorbox`:

```latex
\begin{tcolorbox}[colback=lightgray,colframe=medgray,arc=1mm,boxrule=0.5pt,width=0.30\textwidth]
  \centering\large\textbf{TOO}\\\textbf{LITTLE}\\...
\end{tcolorbox}
```

**Symbol / code puzzles:** Use symbols available from `amssymb` (already loaded). Do **not** use `\varheartsuit`, `\varbox`, `\vartriangle`, or other commands from extra packages unless explicitly added to the preamble.

Safe symbols for VR code questions:

| Symbol | Command |
|--------|---------|
| Circle | `\circledcirc` or `\bigcirc` |
| Triangle | `\triangle` |
| Heart | `\heartsuit` |
| Star | `\circledast` or `\ast` |
| Square | `\square` |
| Diamond | `\diamondsuit` |

```latex
% ✓ CORRECT
$\circledcirc\;\triangle\;\heartsuit$ = ``Monkeys like bananas.''

% ✗ WRONG — undefined without wasysym/stmaryrd
% $\varheartsuit\;\vartriangle\;\varbox$
```

### Persuasive Writing (PW)

```latex
\sectionbanner{SECTION 5: PERSUASIVE WRITING}
\sectioninfo{20 minutes}{1 extended task}{Pen only --- plan first}

\begin{tcolorbox}[colback=white,colframe=ariseblack,arc=2mm,boxrule=1pt]
  \textbf{\large BACKGROUND INFORMATION}\\[0.2cm]
  \small
  [Context paragraph(s) presenting both sides of the issue]
\end{tcolorbox}

\vspace{0.3cm}
\begin{tcolorbox}[colback=lightgray,colframe=ariseblack,arc=2mm,boxrule=1.2pt]
  \centering\textbf{\large WRITING TASK}\\[0.2cm]
  \large\textit{``[Prompt statement]''}\\[0.2cm]
  \normalsize Write a persuasive piece \textbf{either for or against} this statement.
\end{tcolorbox}

\vspace{0.3cm}
\textbf{When writing your response:}
\begin{itemize}[itemsep=1pt]
  \item State your position clearly in your opening paragraph
  \item Support your argument with at least \textbf{two distinct reasons}
  \item Acknowledge and counter at least one opposing viewpoint
  \item Aim for \textbf{200--280 words}
\end{itemize}

\planbox
\textbf{Your Response:}\\[0.15cm]
\writinglines[16]

\ariseendsec{PERSUASIVE WRITING SECTION}
```

### Creative Writing (CW)

Same structure as PW but without the background information box — prompt only in the task box.

### End of Exam

After the final section, use a closing banner instead of `\ariseendsec`:

```latex
\begin{center}
  \begin{tcolorbox}[colback=arisegray,colframe=ariseblack,width=0.88\textwidth,arc=2mm,boxrule=1.5pt]
    \color{white}\centering\large\textbf{END OF EXAM SET N}\\[0.15cm]
    \normalsize\textit{You have completed all six sections. Please review your work.}\\[0.1cm]
    \small\textit{ARise Tutoring Practice Exam Package\ \ |\ \ \textcopyright\ ARise Tutoring 2026}
  \end{tcolorbox}
\end{center}
```

## Paper-Type Formatting

| Paper type | Output path | Formatting |
|------------|-------------|------------|
| **Full set** | `papers/full_sets/full_set_N/full_set_N.tex` | Full cover page + all 6 sections |
| **Subject set** | `papers/subject_sets/{m\|w}_set_N.tex` | Relevant sections only, same macros and section patterns |
| **Single** | `papers/singles/{code}_{name}.tex` | One section, same macros as the matching full-set section |

> **Answer keys** are a separate deliverable produced by the [create-answers](../../create-answers/SKILL.md) skill — see its [`latex-standards.md`](../../create-answers/references/latex-standards.md). This skill does not generate answer keys.

## Quality Checklist

- ✓ Monolithic compilable `.tex` with full preamble
- ✓ Brand colours and Helvetica sans-serif font
- ✓ `\raggedright` immediately after cover page `\newpage`
- ✓ Question stems left-aligned (center only for diagrams/banners)
- ✓ `\sectionbanner` + `\sectioninfo` for every section
- ✓ Five options (A–E) in every MC `enumerate`
- ✓ `\ariseendsec` between MC sections
- ✓ Cover page with target section table from sehs-exam-info.md
- ✓ Copyright: © ARise Tutoring 2026
- ✓ Writing sections: `\planbox` + `\writinglines[16]`
- ✓ `\qn`/`\hqn` use `\needspace` — questions must not split between stem and options
- ✓ TikZ angle diagrams: `\scriptsize` labels, interior arc directions, unknown angles at correct vertex
- ✓ VR symbol puzzles: `amssymb` symbols only
- ✓ RC long passages use `breakable` tcolorbox; `\tcbuselibrary{breakable}` in preamble
- ✓ Compiles cleanly with pdfLaTeX (no undefined commands)
- ✓ No placeholders — generate actual question content
- ✓ Math notation properly escaped

## Common Compilation Pitfalls

Lessons from [`full_set_3.tex`](../../../papers/full_sets/full_set_3/full_set_3.tex) review:

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| All question text centered from a certain page onward | Unclosed `\begin{center}` or broken `\begin{tikzpicture}` | Fix the diagram; add `\raggedright` after cover page |
| Angle label overlaps triangle edge or marks exterior arc | Wrong `angle=` vertex order (CCW sweep) or labels too large | Swap first/third vertices (e.g. at $Q$ use `R--Q--P`, not `P--Q--R`); `font=\scriptsize`, `angle radius=0.5cm` |
| Co-interior / transversal diagram labels misplaced | Arbitrary offset coords instead of line intersections | Use `intersections` library; define helper coords along actual lines |
| Question options split across pages | No vertical-space guard before question | Add `needspace` to `\qn`/`\hqn`; add explicit `\newpage` for stubborn diagram questions |
| `\pic` / `pgfkeys` errors on angle diagrams | Inline `($(coord)+(...)$)` inside `angle=` | Define auxiliary `\coordinate`s first, reference by name |
| `\begin{tikzpicture} ended by \end{enumerate}` | Diagram failed mid-parse; enumerate swallowed the error | Fix diagram syntax; recompile from scratch |
| `\varheartsuit`, `\varbox` undefined | Symbols from unlisted packages | Use `\heartsuit`, `\square`, `\triangle` from `amssymb` |
| Font shape warnings (`T1/phv/b/it` not available) | Harmless — Helvetica substitutes slanted for italic | No action needed |

Always compile the full document after generating diagrams or VR symbol questions — partial errors cascade and produce misleading output PDFs.

## Do Not Use

These patterns exist in [`full_set_1.tex`](../../../papers/full_sets/full_set_1/full_set_1.tex) but are **not** the current formatting standard:

- `\examheader`, `\coverpage`, `\endsection` macros
- Table of contents pages
- Multiple exam sets in one file
- A–E without updating from the 4-option `full_set_2` enumerate (always use 5 options in new papers)

Do not copy formatting from [`papers/singles/*.txt`](../../../papers/singles/) or legacy layout from [`papers/subject_sets/w_set_1/w_set_1.tex`](../../../papers/subject_sets/w_set_1/w_set_1.tex).

- Inline `$...$` calc coordinates inside TikZ `\pic{angle=...}` arguments
- `\varheartsuit`, `\varbox`, `\vartriangle`, and other symbols requiring extra packages
- Leaving `\begin{center}` or `\begin{tikzpicture}` unclosed

---

**Remember:** Consistency in formatting lets students focus on content. Match `full_set_2.tex` structure; generate A–E and target section counts from `sehs-exam-info.md`.
