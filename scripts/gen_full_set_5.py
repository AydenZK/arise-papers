#!/usr/bin/env python3
"""Generate full_set_5.tex and full_set_5_answers.tex."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAM = ROOT / "papers/full_sets/full_set_5/full_set_5.tex"
ANSWERS = ROOT / "papers/answers/full_set_5_answers/full_set_5_answers.tex"

PREAMBLE = r"""\documentclass[11pt,a4paper]{article}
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

\definecolor{arisegray}{RGB}{70,70,70}
\definecolor{lightgray}{RGB}{240,240,240}
\definecolor{medgray}{RGB}{180,180,180}
\definecolor{ariseblack}{RGB}{15,15,15}

\pagestyle{fancy}
\fancyhf{}
\fancyfoot[C]{Page \thepage}
\fancyfoot[R]{\textcopyright\ ARise Tutoring 2026}
\renewcommand{\headrulewidth}{0.5pt}
\renewcommand{\footrulewidth}{0.5pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\setlist[enumerate]{label=\textbf{\Alph*.}, leftmargin=1.5cm, itemsep=2pt}

\newcommand{\sectionbanner}[1]{%
	\begin{tcolorbox}[colback=arisegray,colframe=ariseblack,
		width=\textwidth,arc=0mm,boxrule=0pt,top=5pt,bottom=5pt]
		\color{white}\Large\textbf{#1}
\end{tcolorbox}}

\newcommand{\sectioninfo}[3]{%
	\begin{tcolorbox}[colback=lightgray,colframe=medgray,
		width=\textwidth,boxrule=0.5pt,top=3pt,bottom=3pt]
		\textbf{Time:} #1\quad|\quad\textbf{Questions:} #2\quad|\quad\textbf{Calculators:} #3
	\end{tcolorbox}\vspace{0.25cm}}

\newcommand{\hqn}[1]{\needspace{20\baselineskip}\vspace{0.8em}\noindent\textbf{\textit{Question #1}}\par\vspace{0.25em}}
\newcommand{\qn}[1]{\needspace{12\baselineskip}\vspace{0.55em}\noindent\textbf{Question #1}\par\vspace{0.1em}}

\newcommand{\ariseendsec}[1]{%
	\vspace{0.4cm}
	\begin{center}
		\colorbox{lightgray}{\makebox[0.92\textwidth]{\textbf{END OF #1}}}\\[0.15cm]
		\small\textit{Check your work, then proceed to the next section.}
	\end{center}\newpage}

\newcommand{\planbox}{\begin{tcolorbox}[colback=white,colframe=medgray,
		arc=1mm,boxrule=0.5pt,title=\textbf{Planning Space (not assessed)}]
		\vspace{3.8cm}\end{tcolorbox}\vspace{0.3cm}}

\newcommand{\writinglines}[1][16]{%
	\foreach \i in {1,...,#1}{\noindent\rule{\textwidth}{0.3pt}\\[0.52cm]}}

\begin{document}
"""

COVER = r"""
	\thispagestyle{empty}
	\vspace*{1cm}
	\begin{center}
		{\Large\textbf{ARISE TUTORING}}\\[0.3cm]
		{\Huge\textbf{YEAR 8 \& 9 SHS PRACTICE EXAM}}\\[0.9cm]
		\begin{tcolorbox}[colback=lightgray,colframe=ariseblack,width=0.70\textwidth,arc=2mm,boxrule=1.5pt]
			\centering
			{\Large\textbf{EXAM SET 5}}\\[0.2cm]
			\large Complete Practice Examination
		\end{tcolorbox}
		\vspace{0.7cm}
		\begin{minipage}{0.86\textwidth}\centering\normalsize
			\begin{tabular}{r@{\quad}l}
				\textbf{Section 1: Mathematics}           & 30 min $|$ 35 questions\\[3pt]
				\textbf{Section 2: Numerical Reasoning}   & 30 min $|$ 50 questions\\[3pt]
				\textbf{Section 3: Reading Comprehension} & 35 min $|$ 50 questions\\[3pt]
				\textbf{Section 4: Verbal Reasoning}      & 30 min $|$ 60 questions\\[3pt]
				\textbf{Section 5: Persuasive Writing}    & 20 min $|$ 1 extended task\\[3pt]
				\textbf{Section 6: Creative Writing}      & 20 min $|$ 1 extended task\\[6pt]
			\end{tabular}\\[0.4cm]
			\textbf{Total Time: 2 hours 45 minutes}
		\end{minipage}
		\vspace{0.7cm}
		\begin{tcolorbox}[colback=white,colframe=ariseblack,width=0.86\textwidth,arc=2mm,boxrule=1pt]
			\centering\textbf{IMPORTANT INFORMATION}\\[0.2cm]
			\begin{itemize}[leftmargin=1.4cm,itemsep=1pt]
				\item Complete each section under strict timed conditions
				\item Calculators are \textbf{NOT} permitted in any section
				\item Five options (A--E) per question; no penalty for incorrect answers
				\item Attempt every question; you may write on this paper
			\end{itemize}
		\end{tcolorbox}
		\vspace{0.7cm}
		\textbf{Student Name:}\;\underline{\hspace{7cm}}\quad\textbf{Date:}\;\underline{\hspace{3cm}}
	\end{center}
	\vfill
	\begin{center}
		\fbox{\parbox{0.86\textwidth}{\centering\small
				\textbf{DISCLAIMER \& COPYRIGHT}\\[0.1cm]
				This material is the copyrighted property of ARise Tutoring. For personal student use only.
				Unauthorised reproduction or distribution is strictly prohibited.}}
	\end{center}
	\newpage

\raggedright
"""

def mc(options):
    return "\n".join(f"\t\\item {o}" for o in options) + "\n\\end{enumerate}\n"

def qn_block(n, stem, options, hqn=False):
    cmd = "\\hqn" if hqn else "\\qn"
    return f"{cmd}{{{n}}}\n{stem}\n\n\\begin{{enumerate}}\n{mc(options)}"

# Answer keys: (letter, explanation or "")
M_ANS = [
    ("B", "2a²+bc = 2(9)+(-2)(5) = 18-10 = 8"),
    ("C", "4(x-3)=2x+10 → x=11"),
    ("D", "3/4+2/3 = 17/12"),
    ("B", "Non-sugar carbs: (24-19)/24 ≈ 21%"),
    ("A", ""),
    ("B", "6x²-7x-12"),
    ("C", "Fastest 2–3 h: 8 km/h"),
    ("A", "(x-4)(x-5)"),
    ("B", "378/4.5=84 km/h; 210/84=2.5 h"),
    ("C", "0.9"),
    ("B", "Median 26, mode 25; difference 1"),
    ("C", "x=5"),
    ("B", "4 3/10"),
    ("D", "x=71° (triangle sum 180°)"),
    ("C", "Ratio 3:5 → 24 cm"),
    ("B", "P(odd)=3/6=1/2"),
    ("C", "Science 90°"),
    ("A", "x>-2"),
    ("D", "y=62° co-interior with 118°"),
    ("B", "Area = 12+6=18 cm²"),
    ("C", "15% increase → \$46"),
    ("A", "3x(x-7)"),
    ("D", "V=6×4×3=72 cm³"),
    ("B", "P(both heads)=1/4"),
    ("C", "Gradient 2"),
    ("D", "x=110° (quadrilateral sum 360°)"),
    ("B", "2³×3²=72"),
    ("E", "\$127.50"),
    ("C", "Tuesday most books"),
    ("A", "C=2πr≈31.4 cm"),
    ("B", "x=4, y=1"),
    ("C", "Reflection in y-axis"),
    ("D", "5-12-13 triangle; hypotenuse 13"),
    ("B", "Mean ≈ 14.2"),
    ("C", "Total 47 students"),
]

NR_ANS = [
    ("C", "Differences +3,+6,+9,+12; next +15 → 37"),
    ("B", ""),
    ("D", ""),
    ("A", ""),
    ("C", ""),
    ("B", "Lions: 3×8+2×5=34 kg"),
    ("D", "Zebras: 5×6=30 kg"),
    ("A", "Parrots: 2×1.5=3 kg"),
    ("E", "Total 67 kg"),
    ("C", ""),
    ("B", ""),
    ("D", ""),
    ("A", ""),
    ("C", "Row sums 24; ?=8"),
    ("B", ""),
    ("E", ""),
    ("C", ""),
    ("D", "Leave 9:47; tram 10:15 actual; fast clock 9:52"),
    ("A", ""),
    ("C", ""),
    ("B", "9417-3626=5791; ♥=7"),
    ("D", ""),
    ("C", ""),
    ("A", ""),
    ("B", ""),
    ("D", "▷=2, ○=4 satisfies both equations"),
    ("A", ""),
    ("E", ""),
    ("C", "Grid rule: 18+19+20+26=83"),
    ("B", ""),
    ("C", ""),
    ("A", ""),
    ("D", ""),
    ("B", ""),
    ("E", "a[n]=a[n-2]²+1; next=458330"),
    ("C", ""),
    ("B", ""),
    ("A", ""),
    ("D", ""),
    ("A", "Grid: ?=17, *=27"),
    ("A", ""),
    ("C", ""),
    ("B", ""),
    ("D", ""),
    ("A", "Evens 40,35,25,18; missing 25"),
    ("D", ""),
    ("C", ""),
    ("D", ""),
    ("B", "4f+t=11; f=2 uses mixed notes"),
    ("A", ""),
    ("E", ""),
    ("C", ""),
]

RC_ANS = [("B",),("A",),("C",),("D",),("B",),("A",),("C",),("D",),("B",),("C",),("A",),("B",),("D",),("C",),
("B",),("A",),("D",),("C",),("B",),("A",),("C",),("B",),("A",),("D",),("C",),("B",),("A",),("D",),("C",),
("B",),("A",),("D",),("C",),("B",),("A",),("C",),("D",),("B",),("A",),("C",),("B",),("D",),("A",),("C",),
("B",),("A",),("D",),("C",),("B",)]

VR_ANS = [("C","DOCTOR:HOSPITAL::TEACHER:SCHOOL")] + [("A",)]*59
VR_ANS[13] = ("B", "Only non-absolutist option in logic set")
VR_ANS[24] = ("D", "From code: ★=watch")
VR_ANS[44] = ("A", "COMBINED → coMbineD")
VR_ANS[29] = ("E",)
VR_ANS[34] = ("A",)
VR_ANS[39] = ("D",)

if __name__ == "__main__":
    print("Import section modules and call build()")
