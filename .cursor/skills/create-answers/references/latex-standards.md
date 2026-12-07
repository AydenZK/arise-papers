# Answer Key LaTeX Standards

Formatting standard for ARise answer keys. Keys are monolithic, compilable `.tex` files that pair with an exam paper and are distributed to students after review.

Reference example: [`papers/answers/full_set_3_answers/full_set_3_answers.tex`](../../../../papers/answers/full_set_3_answers/full_set_3_answers.tex).

## Path pairing

Each key lives in its own per-file folder under `papers/answers/`:

| Source paper | Answer key |
|--------------|------------|
| `papers/full_sets/full_set_N/full_set_N.tex` | `papers/answers/full_set_N_answers/full_set_N_answers.tex` |
| `papers/subject_sets/{name}/{name}.tex` | `papers/answers/{name}_answers/{name}_answers.tex` |
| `papers/singles/{code}_{name}.tex` | `papers/answers/{code}_{name}_answers/{code}_{name}_answers.tex` |

## Conventions

- **Student-facing** — distributed alongside the exam paper after review; no tutor-only notes or repo paths.
- Same ARise branding as the exam paper: brand colours, Helvetica (`helvet` + `\sfdefault`), copyright footer.
- `\raggedright` after the cover page.
- **Sections 1-4:** a `longtable` with three columns — **Question**, **Answer** (bold A-E), **Explanation**.
- **Sections 5-6 (writing):** review guide only — no single correct answer.

### Every-question solution rule

The **Explanation column must be filled for every Section 1-4 question** — no blank rows. Keep each to roughly one to two lines (more or less where a question warrants it):

- **M / NR:** short worked computation in math mode.
- **RC:** cite the passage evidence (paragraph/line or paraphrase) that justifies the answer.
- **VR:** state the rule/relationship (letter shift, analogy, odd-one-out, code) and, where useful, why distractors fail.

Wrap explanations in `{\small ...}`. Use LaTeX math/symbols (`$\heartsuit$`, `\$5`, `$\rightarrow$`) — never raw Unicode.

## Preamble

Full preamble (matches the exam paper's branding):

```latex
\documentclass[11pt,a4paper]{article}
\usepackage[left=2cm, right=2cm, top=2cm, bottom=2cm]{geometry}
\usepackage{helvet}
\renewcommand{\familydefault}{\sfdefault}
\usepackage[T1]{fontenc}
\usepackage{textcomp}
\usepackage{amsmath,amssymb}
\usepackage{array,booktabs,longtable}
\usepackage{tcolorbox}
\usepackage{xcolor}
\usepackage{fancyhdr}
\definecolor{arisegray}{RGB}{70,70,70}
\definecolor{lightgray}{RGB}{240,240,240}
\definecolor{medgray}{RGB}{180,180,180}
\definecolor{ariseblack}{RGB}{15,15,15}
\pagestyle{fancy}
\fancyhf{}
\fancyfoot[C]{Page \thepage}
\fancyfoot[R]{\textcopyright\ ARise Tutoring 2026}
\renewcommand{\headrulewidth}{0.5pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\setlength{\LTleft}{0pt}
\setlength{\LTright}{0pt}
\setlength{\LTpre}{6pt}
\setlength{\LTpost}{6pt}
```

Required packages: `array`, `booktabs`, `longtable`, `textcomp`, `amsmath`, `amssymb` (for math symbols in explanations).

### Section + table macros

```latex
\newcommand{\anssec}[1]{%
  \vspace{0.5cm}
  \begin{tcolorbox}[colback=arisegray,colframe=ariseblack,width=\textwidth,arc=0mm,boxrule=0pt,top=4pt,bottom=4pt]
    \color{white}\Large\textbf{#1}
  \end{tcolorbox}\vspace{0.25cm}}

\newcommand{\openanstable}{%
  \begin{longtable}{|>{\raggedright\arraybackslash}p{1.5cm}|>{\centering\arraybackslash}p{1.5cm}|>{\raggedright\arraybackslash}p{12.2cm}|}
    \hline
    \textbf{Question} & \textbf{Answer} & \textbf{Explanation} \\
    \hline
    \endfirsthead
    \hline
    \textbf{Question} & \textbf{Answer} & \textbf{Explanation} \\
    \hline
    \endhead
    \hline
    \endfoot
    \hline
    \endlastfoot
}
\newcommand{\closeanstable}{%
  \end{longtable}
}
```

Each data row ends with `\\ \hline`. `longtable` lets sections break across pages without overlapping the footer; the header repeats on continuation pages.

### Data row format

```latex
Q1 & \textbf{B} & {\small $2(9)+(-10)=8$} \\ \hline
Q9 & \textbf{C} & {\small Scale factor $\frac{27}{18}=\frac{3}{2}$; height $=12\times\frac{3}{2}=18$\,cm} \\ \hline
```

### Flawed or ambiguous questions (`[TYPO]`)

When the source question has no correct listed option or is ambiguous, leave **Answer** blank and use `\flag{...}` in **Explanation**:

```latex
\definecolor{flagred}{RGB}{150,0,0}
\newcommand{\flag}[1]{{\small\textcolor{flagred}{\textbf{[TYPO]}\ #1}}}

Q15 & & \flag{$5+7t=96-4t\Rightarrow 11t=91\Rightarrow t=91/11\approx8.27$\,min (non-integer); level $\approx62.9$, not exactly $63$.} \\ \hline
```

No cover-page legend for flagged items. Do not assign a placeholder letter or cite a "closest option".

## Cover page

- Title: `ANSWER KEY --- EXAM SET N` + subtitle `Practice Exam Set N` (use the paper's name for subject sets / singles).
- Brief intro box explaining Sections 1-4 (answers + explanations) and Sections 5-6 (writing review guide).
- `\newpage` then `\raggedright` before the first `\anssec`.

```latex
\begin{document}
\thispagestyle{empty}
\vspace*{0.5cm}
\begin{center}
{\Large\textbf{ARISE TUTORING}}\\[0.2cm]
{\LARGE\textbf{ANSWER KEY --- EXAM SET N}}\\[0.15cm]
{\large Practice Exam Set N}
\end{center}
\vspace{0.6cm}
\begin{tcolorbox}[colback=lightgray,colframe=ariseblack,arc=2mm,boxrule=1pt]
This answer key lists the correct multiple-choice answers (A--E) for Sections 1--4, with a worked solution for every question. Sections 5--6 include guidance for reviewing your writing responses.
\end{tcolorbox}
\newpage
\raggedright
```

## Sections 5-6 (writing review guide)

```latex
\anssec{Section 5: Persuasive Writing --- Review Guide}
\textbf{Prompt:} <prompt text>

\textbf{A strong response should:}
\begin{itemize}
  \item State a clear position in the opening
  \item Provide at least two distinct reasons with examples
  \item Acknowledge and counter at least one opposing viewpoint
  \item Use persuasive techniques and logical structure
  \item Aim for 200--280 words with controlled grammar and spelling
\end{itemize}
```

Use the corresponding creative-writing guidance for Section 6 (opening sentence, descriptive language, narrative arc, originality, word count).

## Quality checklist

- ✓ Monolithic compilable `.tex` with full preamble
- ✓ Brand colours and Helvetica sans-serif font
- ✓ `\raggedright` after the cover page `\newpage`
- ✓ `\anssec` banner + `\openanstable ... \closeanstable` for each of Sections 1-4
- ✓ Every Section 1-4 row has a filled Explanation; normal rows also have a bold A-E answer
- ✓ Flawed/ambiguous source questions: blank Answer column + `\flag{...}` (`[TYPO]`) explanation — no placeholder letter
- ✓ Sections 5-6 are review guides (prompt + bullet list), not tables
- ✓ Math/symbols in LaTeX (no raw Unicode)
- ✓ Compiles cleanly via `./compile.sh papers/answers/<name>_answers`
