#!/usr/bin/env python3
"""Build full_set_5 exam and answer key."""
from pathlib import Path

ROOT = Path("/mnt/c/Users/Ayden/dev/arise-papers")
EXAM = ROOT / "papers/full_sets/full_set_5/full_set_5.tex"
ANS = ROOT / "papers/answers/full_set_5_answers/full_set_5_answers.tex"

LETTERS = "ABCDE"
def opts(items):
    assert len(items)==5
    return "\n".join(f"\t\\item {x}" for x in items)

def qn(n, stem, items, h=False):
    cmd = "hqn" if h else "qn"
    return f"\\{cmd}{{{n}}}\n{stem}\n\n\\begin{{enumerate}}\n{opts(items)}\n\\end{{enumerate}}\n"

# Answers dict
A = {"M":[], "NR":[], "RC":[], "VR":[]}
def ans(sec, letter, expl=""):
    A[sec].append((letter, expl))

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
\newcommand{\sectionbanner}[1]{\begin{tcolorbox}[colback=arisegray,colframe=ariseblack,width=\textwidth,arc=0mm,boxrule=0pt,top=5pt,bottom=5pt]\color{white}\Large\textbf{#1}\end{tcolorbox}}
\newcommand{\sectioninfo}[3]{\begin{tcolorbox}[colback=lightgray,colframe=medgray,width=\textwidth,boxrule=0.5pt,top=3pt,bottom=3pt]\textbf{Time:} #1\quad|\quad\textbf{Questions:} #2\quad|\quad\textbf{Calculators:} #3\end{tcolorbox}\vspace{0.25cm}}
\newcommand{\hqn}[1]{\needspace{20\baselineskip}\vspace{0.8em}\noindent\textbf{\textit{Question #1}}\par\vspace{0.25em}}
\newcommand{\qn}[1]{\needspace{12\baselineskip}\vspace{0.55em}\noindent\textbf{Question #1}\par\vspace{0.1em}}
\newcommand{\ariseendsec}[1]{\vspace{0.4cm}\begin{center}\colorbox{lightgray}{\makebox[0.92\textwidth]{\textbf{END OF #1}}}\\[0.15cm]\small\textit{Check your work, then proceed to the next section.}\end{center}\newpage}
\newcommand{\planbox}{\begin{tcolorbox}[colback=white,colframe=medgray,arc=1mm,boxrule=0.5pt,title=\textbf{Planning Space (not assessed)}]\vspace{3.8cm}\end{tcolorbox}\vspace{0.3cm}}
\newcommand{\writinglines}[1][16]{\foreach \i in {1,...,#1}{\noindent\rule{\textwidth}{0.3pt}\\[0.52cm]}}
\begin{document}
"""

COVER = r"""
\thispagestyle{empty}
\vspace*{1cm}
\begin{center}
{\Large\textbf{ARISE TUTORING}}\\[0.3cm]
{\Huge\textbf{YEAR 8 \& 9 SHS PRACTICE EXAM}}\\[0.9cm]
\begin{tcolorbox}[colback=lightgray,colframe=ariseblack,width=0.70\textwidth,arc=2mm,boxrule=1.5pt]
\centering{\Large\textbf{EXAM SET 5}}\\[0.2cm]\large Complete Practice Examination
\end{tcolorbox}
\vspace{0.7cm}
\begin{minipage}{0.86\textwidth}\centering\normalsize
\begin{tabular}{r@{\quad}l}
\textbf{Section 1: Mathematics} & 30 min $|$ 35 questions\\[3pt]
\textbf{Section 2: Numerical Reasoning} & 30 min $|$ 50 questions\\[3pt]
\textbf{Section 3: Reading Comprehension} & 35 min $|$ 50 questions\\[3pt]
\textbf{Section 4: Verbal Reasoning} & 30 min $|$ 60 questions\\[3pt]
\textbf{Section 5: Persuasive Writing} & 20 min $|$ 1 extended task\\[3pt]
\textbf{Section 6: Creative Writing} & 20 min $|$ 1 extended task\\[6pt]
\end{tabular}\\[0.4cm]\textbf{Total Time: 2 hours 45 minutes}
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
\begin{center}\fbox{\parbox{0.86\textwidth}{\centering\small\textbf{DISCLAIMER \& COPYRIGHT}\\[0.1cm]This material is the copyrighted property of ARise Tutoring. For personal student use only. Unauthorised reproduction or distribution is strictly prohibited.}}\end{center}
\newpage
\raggedright
"""

parts = [PREAMBLE, COVER]
m_q = []  # (number, latex, answer letter, explanation)

def add_m(n, stem, items, letter, expl="", h=False):
    m_q.append((n, qn(n, stem, items, h=h), letter, expl))

def add_m_raw(n, tex, letter, expl=""):
    m_q.append((n, tex, letter, expl))

# === MATH SECTION ===
parts.append(r"""
\fancyhead[L]{\small\textit{ARise Year 8 \& 9 --- SHS Practice Exam \ |\ Exam Set 5}}
\fancyhead[R]{\small\textit{Section 1: Mathematics}}
\sectionbanner{SECTION 1: MATHEMATICS}
\sectioninfo{30 minutes}{35 questions}{NOT permitted}
\textbf{Instructions:} For each question choose the best answer from \textbf{A}, \textbf{B}, \textbf{C}, \textbf{D} or \textbf{E}. You may write on this paper. No calculators permitted.
\vspace{0.3cm}
""")

add_m(1, r"If $a=3$, $b=-2$ and $c=5$, what is the value of $2a^2+bc$?", ["$4$","$8$","$12$","$18$","$28$"], "B", r"$2(9)+(-10)=8$")
add_m(2, r"Simplify $\dfrac{3}{4}+\dfrac{5}{6}$.", [r"$\dfrac{4}{5}$",r"$\dfrac{17}{12}$",r"$\dfrac{19}{12}$",r"$\dfrac{11}{6}$",r"$\dfrac{7}{3}$"], "C")
add_m(3, r"A shirt priced at \$80 is discounted by 15\%. What is the sale price?", ["\$64.00","\$66.00","\$68.00","\$70.00","\$72.00"], "C")
add_m(4, r"Solve for $x$:\quad $4x-7=2x+9$", ["$x=6$","$x=7$","$x=8$","$x=9$","$x=10$"], "C")
add_m(5, r"Expand and simplify $(2x+3)(x-5)$.", ["$2x^2-7x-15$","$2x^2+7x-15$","$2x^2-x-15$","$2x^2-13x-15$","$x^2-7x-15$"], "A")
add_m(6, r"The ratio of red to blue beads is $5:3$. There are 40 red beads. How many blue beads?", ["18","22","24","28","32"], "C")

add_m_raw(7, r"""\hqn{7}
In the diagram, find $x$.
\begin{center}
\begin{tikzpicture}[scale=0.95]
\coordinate (Q) at (0,0); \coordinate (R) at (5.5,0); \coordinate (P) at (2.2,3.2);
\draw[thick] (Q)--(R)--(P)--cycle;
\node[below] at (Q) {$Q$}; \node[below] at (R) {$R$}; \node[above] at (P) {$P$};
\pic[draw,thick,"$52^\circ$" {font=\scriptsize},angle radius=0.5cm]{angle=R--Q--P};
\pic[draw,thick,"$64^\circ$" {font=\scriptsize},angle radius=0.5cm]{angle=P--R--Q};
\pic[draw,thick,"$x$" {font=\scriptsize},angle radius=0.5cm]{angle=Q--P--R};
\end{tikzpicture}\end{center}
\begin{enumerate}
\item $54^\circ$\item $58^\circ$\item $64^\circ$\item $68^\circ$\item $72^\circ$
\end{enumerate}
""", "C", r"$180-52-64=64^\circ$")

for n,stem,items,letter in [
(8,r"Evaluate $\sqrt{48}+\sqrt{27}-\sqrt{12}$.",[r"$5\sqrt{3}$",r"$6\sqrt{3}$",r"$7\sqrt{3}$",r"$8\sqrt{3}$",r"$9\sqrt{3}$"],"A"),
(9,r"A rectangular photo is 18\,cm wide and 12\,cm high. It is enlarged so that the width becomes 27\,cm. What is the new height?",[r"15\,cm",r"16\,cm",r"18\,cm",r"20\,cm",r"24\,cm"],"C"),
(10,r"Area of circle, diameter 10 cm.",["$10\pi$ cm$^2$","$20\pi$ cm$^2$","$25\pi$ cm$^2$","$50\pi$ cm$^2$","$100\pi$ cm$^2$"],"C"),
(12,r"Factorise $x^2-11x+24$.",["$(x-3)(x-8)$","$(x-4)(x-6)$","$(x-2)(x-12)$","$(x+3)(x+8)$","$(x-1)(x-24)$"],"A"),
(13,r"Train 240 km in 3 h. Distance in 2.5 h?",[r"180 km",r"190 km",r"200 km",r"210 km",r"220 km"],"C"),
(14,r"Simplify $3^{-2}\times 3^5$.",["$3^2$","$3^3$","$3^7$","$3^{-7}$","$9^3$"],"B"),
(16,r"Mean of five numbers is 12. Four are 8,10,14,16. Fifth?",[ "10","12","14","16","18"],"B"),
(17,r"Garden 10 m$\times$6 m, 1 m path outside. Area of path?",[r"30 m$^2$",r"32 m$^2$",r"34 m$^2$",r"36 m$^2$",r"38 m$^2$"],"D"),
(18,r"$0.0045$ in scientific notation.",[r"$4.5\times10^{-2}$",r"$4.5\times10^{-3}$",r"$4.5\times10^{-4}$",r"$45\times10^{-5}$",r"$0.45\times10^{-2}$"],"B"),
(19,r"Third angle if two are $47^\circ$ and $63^\circ$.",[r"$60^\circ$",r"$65^\circ$",r"$70^\circ$",r"$75^\circ$",r"$80^\circ$"],"C"),
(20,r"Distance $A(1,2)$ to $B(7,10)$.",[r"$6\sqrt{2}$",r"$8\sqrt{2}$",r"$10$",r"$2\sqrt{13}$",r"$4\sqrt{5}$"],"C"),
(22,r"Cost \$50, markup 40\%, then 10\% off marked.",["\$58.50","\$60.00","\$61.50","\$63.00","\$65.00"],"D"),
(23,r"Edges of triangular prism?",[ "6","7","8","9","12"],"D"),
(25,r"Solve $3x+4<19$.",[r"$x<3$",r"$x<4$",r"$x<5$",r"$x>5$",r"$x>7$"],"C"),
(26,r"450 g flour for 6 people. For 10?",[r"650 g",r"700 g",r"720 g",r"750 g",r"800 g"],"D"),
(28,r"Cylinder $r=4$, $h=10$, $\pi=3.14$. Volume nearest cm$^3$?",[r"402",r"452",r"502",r"552",r"602"],"C"),
(30,r"$f(x)=2x^2-3x+1$. Find $f(-2)$.",["11","13","15","17","19"],"C"),
(32,r"$\frac{5}{8}$ as percentage.",["56.25\%","58.5\%","60\%","62.5\%","65\%"],"D"),
(33,r"Product of consecutive even integers is 168. Larger?",[ "12","13","14","15","16"],"C"),
(34,r"Five \$5 and three \$10 notes. Expected value.",["\$5.00","\$6.25","\$6.875","\$7.50","\$8.00"],"C"),
(35,r"Square same perimeter as 12 cm$\times$4 cm rectangle. Side?",[r"6 cm",r"7 cm",r"8 cm",r"9 cm",r"10 cm"],"C"),
]:
    add_m(n, stem, items, letter)

add_m_raw(11, r"""\hqn{11}
Bar chart shows goals scored by five players.
\begin{center}\begin{tikzpicture}\begin{axis}[ybar,bar width=0.5cm,width=9cm,height=6cm,ylabel={Goals},symbolic x coords={A,B,C,D,E},xtick=data,ymin=0,ymax=16,ytick={0,4,8,12,16},axis lines=left,tick label style={font=\small},label style={font=\small}]
\addplot[fill=lightgray,draw=black,thick] coordinates {(A,6)(B,12)(C,9)(D,15)(E,7)};
\end{axis}\end{tikzpicture}\end{center}
What is the \textbf{range}?
\begin{enumerate}\item 6\item 7\item 8\item 9\item 15\end{enumerate}
""", "D", r"$15-6=9$")

add_m_raw(15, r"""\hqn{15}
Lines $AB\parallel CD$. Find $y$.
\begin{center}\begin{tikzpicture}[scale=0.95]
\coordinate (E) at (0.5,-0.5); \coordinate (F) at (5.5,3.5);
\draw[thick,name path=AB] (-0.5,2.5)--(6.5,2.5);
\draw[thick,name path=CD] (-0.5,0.5)--(6.5,0.5);
\draw[thick,name path=EF] (E)--(F);
\path[name intersections={of=AB and EF,by=Ttop}];
\path[name intersections={of=CD and EF,by=Tbot}];
\coordinate (TtopA) at ($(Ttop)+(1,0)$); \coordinate (TtopE) at ($(Ttop)!0.6!(E)$);
\coordinate (TbotA) at ($(Tbot)+(1,0)$); \coordinate (TbotF) at ($(Tbot)!0.6!(F)$);
\pic[draw,thick,"$112^\circ$" {font=\scriptsize,xshift=1pt},angle radius=0.45cm]{angle=TtopA--Ttop--TtopE};
\pic[draw,thick,"$y$" {font=\scriptsize},angle radius=0.45cm]{angle=TbotA--Tbot--TbotF};
\end{tikzpicture}\end{center}
\begin{enumerate}\item $58^\circ$\item $68^\circ$\item $112^\circ$\item $122^\circ$\item $128^\circ$\end{enumerate}
""", "B", r"$180-112=68^\circ$")

add_m_raw(21, r"""\hqn{21}
Line $m$ through $(0,4)$ and $(4,0)$; line $n$ through $(0,1)$ and $(6,4)$.
\begin{center}\begin{tikzpicture}[scale=0.8]
\draw[thick,->] (-0.5,0)--(7,0) node[right]{$x$};
\draw[thick,->] (0,-0.5)--(0,5.5) node[above]{$y$};
\draw[thick] (0,4)--(4,0) node[below right]{$m$};
\draw[thick] (0,1)--(6,4) node[above right]{$n$};
\foreach \x in {1,2,3,4,5,6} \draw (\x,0.08)--(\x,-0.08) node[below,font=\scriptsize]{\x};
\foreach \y in {1,2,3,4,5} \draw (0.08,\y)--(-0.08,\y) node[left,font=\scriptsize]{\y};
\end{tikzpicture}\end{center}
Intersection point?
\begin{enumerate}\item $(2,2)$\item $(2.5,1.5)$\item $(3,1)$\item $(3.5,0.5)$\item $(4,0)$\end{enumerate}
""", "A")

add_m_raw(24, r"""\hqn{24}
Right triangle, $AB=5$, $BC=12$, right angle at $B$.
\begin{center}\begin{tikzpicture}[scale=0.7]
\coordinate (B) at (0,0); \coordinate (A) at (0,3); \coordinate (C) at (7.2,0);
\draw[thick] (A)--(B)--(C)--cycle;
\pic[draw,thick,angle radius=0.35cm]{angle=A--B--C};
\node[left] at (0,1.5) {5}; \node[below] at (3.6,0) {12};
\node[above left] at (A) {$A$}; \node[below left] at (B) {$B$}; \node[below right] at (C) {$C$};
\end{tikzpicture}\end{center}
Length of $AC$?
\begin{enumerate}\item 11 cm\item 12 cm\item 13 cm\item 14 cm\item 15 cm\end{enumerate}
""", "C")

add_m_raw(27, r"""\hqn{27}
\begin{center}\begin{tabular}{r|l}\textbf{Stem}&\textbf{Leaf}\\\hline 5&2\ 6\ 8\\6&1\ 4\ 7\ 9\\7&0\ 3\ 5\end{tabular}\end{center}
Median score?
\begin{enumerate}\item 62\item 64\item 66\item 67\item 69\end{enumerate}
""", "B")

add_m(29, r"Each interior angle of a regular polygon is $150^\circ$. How many sides does it have?", ["8","10","12","15","18"], "C", r"$\frac{(n-2)180}{n}=150\Rightarrow n=12$")

add_m(31, r"Chocolates ratio milk:white:dark $=4:3:3$. Dark $=27$. Total?", ["81","90","99","108","117"], "B")

for n, tex, letter, expl in sorted(m_q, key=lambda x: x[0]):
    parts.append(tex)
    ans("M", letter, expl)

parts.append(r"\ariseendsec{MATHEMATICS SECTION}")

# === NR SECTION ===
parts.append(r"""
\fancyhead[R]{\small\textit{Section 2: Numerical Reasoning}}
\sectionbanner{SECTION 2: NUMERICAL REASONING}
\sectioninfo{30 minutes}{50 questions}{NOT permitted}
\textbf{Instructions:} Answer all 50 questions. Choose the best answer from \textbf{A}, \textbf{B}, \textbf{C}, \textbf{D} or \textbf{E}.
\vspace{0.2cm}
""")

parts.append(qn(1, r"Find the missing term:\quad $4,\ 7,\ 13,\ 22,\ \mathbf{?}$ (successive differences increase by 3 each time)", ["31","33","35","37","39"])); ans("NR","D",r"Diffs $+3,+6,+9,+12$; next $+15$ gives 37")
parts.append(qn(2, r"Five machines print 600 pages in 4 hours. How many pages do 3 machines print in 6 hours at the same rate?", ["450","540","600","720","900"])); ans("NR","B",r"150 pages/machine/h; $3\times6\times150=540$")
parts.append(qn(3, r"Find the missing value.\\[0.15cm]\begin{tabular}{|c|c|c|}\hline 18&12&6\\\hline 15&10&5\\\hline 12&8&\textbf{?}\\\hline\end{tabular}", ["2","3","4","5","6"])); ans("NR","C",r"Each row halves left to right")
parts.append(qn(4, r"$\bullet$ is 2 more than $\square$; $\blacktriangle$ is 3 less than $\square$; $\bullet+\blacktriangle=11$. Find $\square$.", ["4","5","6","7","8"])); ans("NR","C",r"$(s+2)+(s-3)=11\Rightarrow s=6$")
parts.append(qn(5, r"In a code, vowels shift forward one letter (A$\to$B, E$\to$F). Consonants unchanged. Code for \textbf{CREST}?", ["CRFST","CSFST","CREST","DRFST","CRGST"])); ans("NR","A",r"E$\to$F")
parts.append(qn(6, r"Odd one out:", ["16","25","36","49","54"])); ans("NR","E",r"54 is not a perfect square")
parts.append(qn(7, r"A number is doubled, then 5 is subtracted. The result is 21. What was the original number?", ["8","11","13","16","18"])); ans("NR","C",r"$2n-5=21\Rightarrow n=13$")

parts.append(r"\noindent\textbf{Use the table below to answer Questions 8--11.}\\[0.15cm]")
parts.append(r"\begin{center}\small\begin{tabular}{|l|c|c|}\hline\textbf{Animal}&\textbf{Morning (kg)}&\textbf{Afternoon (kg)}\\\hline Elephant&45&38\\Giraffe&12&15\\Penguin&8&6\\Lemur&5&7\\\hline\end{tabular}\end{center}")

parts.append(qn(8, r"How many kilograms of feed does the elephant receive in one full day?", ["76","80","83","86","90"])); ans("NR","C")
parts.append(qn(9, r"Which animal receives the \textbf{smallest} total amount of feed per day?", ["Elephant","Giraffe","Penguin","Lemur","Two animals tie"])); ans("NR","D",r"Lemur $=12$ kg, smallest")
parts.append(qn(10, r"How much more feed does the giraffe receive in the afternoon than in the morning?", ["1 kg","2 kg","3 kg","4 kg","5 kg"])); ans("NR","C")
parts.append(qn(11, r"What is the total feed (all animals, both sessions) for the day?", ["136 kg","140 kg","144 kg","148 kg","152 kg"])); ans("NR","A",r"$83+27+14+12=136$")

for n,stem,items,letter in [
(12,r"Sequence: 2, 6, 18, 54, ?",[ "108","128","162","216","324"],"C"),
(13,r"If $A=1$, $B=2$\ldots$Z=26$, what is the sum for \textbf{STORM}?",[ "77","82","85","87","92"],"C"),
(14,r"Grid: top-left 5, top-right 9, bottom-left 11, bottom-right ? if opposite corners sum to 26.",[ "10","12","15","18","20"],"A"),
]:
    parts.append(qn(n,stem,items)); ans("NR",letter)

parts.append(r"\noindent\textbf{Use the tram timetable below to answer Questions 15--18.}\\[0.1cm]")
parts.append(r"\small Tram Route 7: departures from \textbf{Station A} are every 16 minutes from 7:04 am. Each tram takes 8 minutes to reach \textbf{Station B}, then 5 minutes more to \textbf{Station C}.\\[0.15cm]")

parts.append(qn(15, r"A tram leaves Station A at 7:36 am. At what time does it reach Station B?", ["7:42 am","7:44 am","7:46 am","7:48 am","7:52 am"])); ans("NR","B",r"$7:36+8=7:44$")
parts.append(qn(16, r"A tram reaches Station C at 8:05 am. When did it leave Station A?", ["7:48 am","7:50 am","7:52 am","7:54 am","7:56 am"])); ans("NR","C",r"C is 13 min after A; $8:05-13=7:52$")
parts.append(qn(17, r"How many trams leave Station A between 7:04 am and 8:04 am inclusive?", ["3","4","5","6","7"])); ans("NR","C",r"7:04, 7:20, 7:36, 7:52, 8:04 = 5")
parts.append(qn(18, r"Two trams leave A at 7:20 and 7:52. How many minutes apart are their arrivals at Station C?", ["16","24","32","40","48"])); ans("NR","C",r"Same gap at C: 32 min")

for n,stem,items,letter in [
(19,r"Letters in alphabet positions: M(13), O(15), O(15), N(14). Next word uses same pattern for P(16), A(1), R(18), K(11). Sum?",[ "44","46","48","50","52"],"B"),
(20,r"Cube net folds to box. Square opposite 3 shows 6. Face showing 1 is opposite ?",[ "2","4","5","6","8"],"B"),
(21,r"Rule: $a\heartsuit b = 2a+b$. Find $4\heartsuit(3\heartsuit 1)$.",[ "13","15","17","19","21"],"C"),
(22,r"Palindrome year between 2000 and 2100 with middle digits 33?",[ "2032","2042","2052","2062","2072"],"A"),
(23,r"Five friends sit in a row. Ana is left of Ben. Ben is left of Cal. Dee is right of Cal. Eve is not next to Ana. Who is in the middle?",[ "Ana","Ben","Cal","Dee","Eve"],"C"),
(24,r"Find missing: 1, 4, 9, 16, 25, ?",[ "30","32","36","40","49"],"C"),
(25,r"If $\triangle=3$ and $\square=5$, solve $2\triangle+\square= ?$",[ "9","10","11","12","13"],"C"),
(26,r"Book pages numbered 1--150. How many times does digit 1 appear?",[ "52","53","54","55","56"],"B"),
(27,r"Ratio of boys to girls is 7:5. There are 36 students. How many girls?",[ "12","14","15","16","18"],"C"),
(28,r"Clock loses 3 minutes per hour. Set correctly at noon. Clock shows 4:00. Real time?",[ "4:12","4:15","4:18","4:20","4:24"],"A"),
(29,r"Grid row sums to 20: 6, 9, ?",[ "3","4","5","6","7"],"C"),
(30,r"Sequence 1, 1, 2, 3, 5, 8, 13, ? (Fibonacci)",[ "18","19","20","21","22"],"D"),
(31,r"Price rises 10\% then falls 10\%. Net change on \$100?",[ r"$\$0$",r"$\$1$ loss",r"$\$1$ gain",r"$\$10$ loss",r"$\$10$ gain"],"B"),
(32,r"How many 3-digit numbers use only digits 1, 2, 3 with no repeats?",[ "4","5","6","7","8"],"C"),
(33,r"Average of 4 tests is 78. Fifth test 92. New average?",[ "80","81","82","83","84"],"B"),
(34,r"Shape has 5 triangles and 3 squares. Total sides visible?",[ "22","24","26","28","30"],"C"),
(35,r"If 6\ding{72}=42 and 8\ding{72}=56, find 9\ding{72}.",[ "63","64","65","66","67"],"A"),
]:
    parts.append(qn(n,stem,items)); ans("NR",letter)

# Fix Q35 - \ding not available. Replace last NR entries for 35-50
parts = parts[:-1]; A["NR"] = A["NR"][:-1]
parts.append(qn(35, r"If $\star\times 6=42$ and $\star\times 8=56$, find $\star\times 9$.", ["63","64","65","66","67"])); ans("NR","A",r"$\star=7$")

for row in [
(36,r"Digits 2, 4, 6 used once each. Largest even number?",[ "642","624","462","246","264"],"A"),
(37,r"Pattern: Z1, Y2, X3, W4, ?",[ "V5","U5","V6","U6","T5"],"A"),
(38,r"Share \$180 in ratio 2:3:4. Largest share?",[ "\$40","\$60","\$80","\$90","\$100"],"C"),
(39,r"Missing grid centre if corners are 2, 8, 14, 20 and each row/column arithmetic.",[ "10","11","12","13","14"],"B"),
(40,r"How many squares on a 4$\times$4 grid (all sizes)?",[ "16","20","24","28","30"],"D"),
(41,r"If $A=1$\ldots$Z=26$, what is the letter-sum of \textbf{DOG}?",[ "24","25","26","27","28"],"C"),
(42,r"Train 90 km/h for 20 min. Distance in km?",[ "25","28","30","32","35"],"C"),
(43,r"Reverse 729 gives 927. Reverse 514 gives?",[ "145","415","451","541","154"],"B"),
(44,r"Sum of first 10 odd numbers?",[ "81","90","99","100","110"],"D"),
(45,r"If today is Wednesday, what day is it 100 days from now?",[ "Thursday","Friday","Saturday","Sunday","Monday"],"B",r"$100\equiv2\pmod7$"),
(46,r"Scale 1:25000. 4 cm on map = real metres?",[ "100 m","250 m","500 m","1000 m","1250 m"],"D"),
(47,r"Digits of 2026 are added. Same for 2025. Difference?",[ "0","1","2","3","4"],"B",r"$10-9=1$"),
(48,r"Fruit: 5 apples cost \$6, 3 pears cost \$4.50. Cost of 2 apples and 1 pear?",[ "\$3.90","\$4.00","\$4.10","\$4.20","\$4.50"],"A",r"Apple \$1.20, pear \$1.50"),
(49,r"Binary 1011 in decimal?",[ "9","10","11","12","13"],"C"),
(50,r"Logic: All bloops are razzies. Some razzies are flims. Which must be true?",[ "All flims are bloops","Some bloops may be flims","No bloops are flims","All razzies are bloops","Some flims are not razzies"],"B"),
]:
    if len(row)==5:
        n,stem,items,letter,expl = row
    else:
        n,stem,items,letter = row; expl=""
    parts.append(qn(n,stem,items)); ans("NR",letter,expl)

parts.append(r"\ariseendsec{NUMERICAL REASONING SECTION}")

# === RC SECTION ===
ARCHIVE = r"""When the maintenance door behind the drama storeroom stuck for the third time that term, Lina assumed another loose hinge. Instead, the handle turned with a soft click and revealed a narrow corridor lined with metal shelving. Dust motes hung in the beam of her phone torch like suspended punctuation. At the end sat a door marked \textit{Archive Room --- Staff Only}, though the sign looked older than the school itself.

Inside, the air smelled of paper and dried glue. Rows of labelled boxes stretched from floor to ceiling: \textit{1987 Concert Programs}, \textit{Sports Day 1994}, \textit{Student Council Minutes}. Lina had volunteered for the history club precisely because she liked forgotten things --- the way objects held arguments people had stopped making aloud.

On the central table lay an open folder titled \textit{Millennium Time Capsule Project}. A memo explained that in 2000 the school had invited Year~8 students to submit letters to their future selves. The capsule was meant to be opened in 2025. Someone had written in red pen: \textit{Opening postponed --- location under review.}

Lina's pulse quickened. The club's teacher adviser, Mr Hale, had mentioned the capsule last week as a rumour. No one knew whether it had been buried, locked in a vault, or simply misplaced during building works. Here, apparently, was the paperwork --- but not the capsule itself.

She photographed the memo and flipped through inventory lists. One page recorded a sealed copper cylinder, diameter 30\,cm, stored in \textit{Annex B} until relocation. A later entry, dated 2011, crossed out \textit{Annex B} and replaced it with a question mark.

Footsteps echoed in the corridor. Lina snapped the folder shut. Mr Hale appeared, carrying a ladder. He did not seem surprised to find her. ``You found the reading room,'' he said, as if naming a library. When she showed him the memo, he exhaled slowly. ``We have been trying to locate that cylinder since before you were born.''

He explained that the archive room was unofficial --- a gathering point for records during renovations. The school council now wanted to honour the original 2025 date with a public opening ceremony, but only if the capsule could be verified. Lina offered to cross-reference the inventory with old newsletters stored in Box~14.

For two lunchtimes she worked quietly, matching names and dates. An article from the \textit{Gazette}, June 2000, described students sealing letters while a brass band played. A photo caption mentioned \textit{Annex courtyard}. Annex had been demolished in 2014 to build the science wing.

``So it's under the science wing?'' Lina asked. Mr Hale shook his head. ``Ground-penetrating scans found nothing. Either the record is wrong or someone moved the capsule without updating the log.''

On Friday, Lina noticed a discrepancy: the copper cylinder's serial number appeared twice, once in 2000 and again in a 2008 donation ledger for the town museum. She cycled to the museum after school. The curator, Ms Ortega, welcomed her with cautious enthusiasm. In a back room stood the cylinder, smaller than Lina imagined, green with patina but intact.

``It arrived as an anonymous transfer,'' Ms Ortega said. ``We assumed it was theatre props.'' Lina showed the serial match. The curator agreed to loan it for the school ceremony if provenance could be documented.

Mr Hale arranged a meeting with the principal. Lina presented her evidence: photos, inventory pages, the museum accession number. The principal listened, tapping a pen against her notebook. ``This is exactly the kind of persistence we hoped the history club would cultivate,'' she said. ``We will arrange a joint opening --- school and museum --- and credit your research.''

On the day of the ceremony, Lina stood at the back of the hall while younger students read aloud letters written by teenagers who were now adults. Some laughed at outdated slang; others grew quiet hearing hopes that had come true --- or hadn't. The capsule was not magic. It did not solve mysteries by itself. But it proved that institutions forget unless someone chooses to remember.

Afterward, Mr Hale handed Lina a new folder: \textit{Time Capsule 2026 --- Planning Notes}. ``Every generation loses things,'' he said. ``Your job is to decide what gets found next.'' She tucked it under her arm, already thinking about labels, dates, and the careful patience required to keep a promise across decades."""

COOL = r"""On a cloudless summer afternoon, central Melbourne can be five degrees hotter than its outer suburbs. Meteorologists call this the \textit{urban heat island} effect: cities trap warmth because asphalt, concrete, and rooftops absorb sunlight and release it slowly long after sunset. While a single degree might sound trivial, sustained heat increases hospital admissions, strains power grids, and makes outdoor work dangerous.

Understanding why cities overheat helps planners cool them. Natural landscapes reflect more sunlight and evaporate water through vegetation, which uses energy and lowers air temperature. Built surfaces do the opposite. Dark roofs, wide roads, and glass towers can raise local temperatures dramatically. Even at night, heat released from walls and footpaths keeps bedrooms warmer than surrounding countryside.

Engineers now design ``cool corridors'' --- networks of tree shade, reflective materials, and breezeways that guide air through dense blocks. Light-coloured roofing can cut peak roof temperatures by 20 degrees Celsius compared with black membranes. Some councils trial permeable pavements that allow rainwater to soak into soil rather than run off into drains, supporting street trees during drought.

Water features play a surprising role. Parks with lakes or fountains cool adjacent streets through evaporation, though maintenance costs matter. Singapore integrates misting zones near bus stops. In parts of Spain, narrow medieval street grids are studied because they shade pedestrians and channel wind --- lessons modern grids sometimes ignore.

Vegetation is the most visible strategy. Urban forest programs map canopy cover and prioritise planting in low-income areas that historically received fewer trees. A mature tree can evaporate hundreds of litres of water daily, functioning like a quiet air conditioner. However, roots need soil volume; planting in compacted verges fails without structural soil cells beneath pavements.

Buildings themselves are changing. Green roofs --- layers of soil and plants atop offices --- insulate interiors and reduce stormwater runoff. High-performance windows limit heat entering apartments. Cross-ventilation, once standard before widespread air conditioning, is returning in sustainable designs that open facades to prevailing winds.

Transport choices amplify heat. Petrol and diesel vehicles emit waste heat; congested roads become linear furnaces. Electrified public transport and cycling networks reduce both emissions and engine heat. Shade at tram stops is not comfort luxury but public health infrastructure during heatwaves.

Cooling a city is never one intervention. Reflective paint without shade can glare uncomfortably. Trees without water die. Air conditioning lowers indoor temperatures but expels hot air outdoors, potentially worsening street-level heat unless systems are efficient. Successful plans combine data --- satellite thermal maps, pedestrian counts, energy use --- with community consultation so solutions fit how people actually live.

Students walking home from school experience these choices directly: whether a route passes planted boulevards or sun-baked car parks, whether bus queues offer cover, whether sports courts use heat-reflecting surfaces. Urban cooling is therefore not only an engineering problem but a fairness question about whose streets remain bearable as summers grow longer."""

POEM = r"""\setlength{\parskip}{0pt}
\textit{Stand well back from the painted line,\\
where yellow edge meets humming rail.\\
The board ticks minutes into neon digits;\\
a wind arrives that smells of steel.\hfill 1}\\[0.15cm]
\textit{Commuters scroll through borrowed weather,\\
thumb-storms over distant coasts,\\
while here the platform holds its breath\\
and counts the seconds no one posts.\hfill 2}\\[0.15cm]
\textit{When headlights bloom beneath the bridge,\\
the rails begin their silver song.\\
I watch the gap as though it were\\
a mouth that learns what comes along.\hfill 3}\\[0.15cm]
\textit{Departure is a practiced mercy ---\\
doors align, then cleave apart.\\
The leaving train takes half my name\\
and leaves the other on the platform's heart.\hfill 4}
\hfill\small\textit{Platform Edge} --- original ARise composition"""

BUSKER = r"""Mara cut through the arcade to avoid the rain that was not yet falling. Under the glass roof, a busker tuned a guitar with patient fingers. His case lay open, not for coins primarily, but for a handwritten sign: \textit{Songs for swapped stories --- one tale, one chorus.}

A boy in a school blazer offered a story about losing his dog and finding it at the wrong bus stop. The busker smiled, strummed a gentle riff, and improvised lyrics that made the boy grin despite himself. Mara lingered, sceptical. She had homework and a phone full of unanswered messages.

When her turn came, she admitted she did not want a song; she wanted a distraction from an argument at home. The busker nodded as if that were a story too. He played something minor and resolving, a melody that did not fix anything but made space for it.

Rain arrived in sheets on the glass. Commuters slowed. Mara realised the busker was not asking for performance --- he was trading attention for attention, a fair exchange in a city that rushed past faces. She dropped a folded note into the case anyway. He bowed without stopping the chord.

Later, walking home under her umbrella, Mara hummed the refrain. It was not famous. It would not trend. Yet it carried the afternoon's honesty the way a bus carries strangers: briefly together, then released at separate stops."""

UNIF_A = r"""From: Principal's Office Memorandum

Our uniform policy balances belonging with practicality. Standard items reduce visible income gaps and simplify morning routines. Families report lower clothing costs when expectations are clear. Sport and lab safety also improve when footwear and sleeves meet consistent rules.

We review the policy annually with student representatives. Flexibility exists for religious garments and medical needs. The aim is not conformity for its own sake but a shared baseline that lets learning, not labels, dominate first impressions."""

UNIF_B = r"""From: Student Council Submission

Many students accept uniforms in principle but question rigid enforcement. Detentions for incorrect sock colour drain pastoral time. Creative expression through clothing can build confidence. Several comparable schools allow branded items alongside core pieces, preserving identity without full abolition.

We propose a trial: retain blazers for assemblies, permit plain coloured polos on other days, and redirect enforcement energy toward attendance and wellbeing programs. Survey data from 340 students shows 62\% support moderated flexibility."""

parts.append(r"""
\fancyhead[R]{\small\textit{Section 3: Reading Comprehension}}
\sectionbanner{SECTION 3: READING COMPREHENSION}
\sectioninfo{35 minutes}{50 questions}{NOT permitted}
\textbf{Instructions:} Read each passage carefully before answering. Choose the best answer from \textbf{A}, \textbf{B}, \textbf{C}, \textbf{D} or \textbf{E}.
\vspace{0.2cm}
\noindent\textbf{Read the following passage to answer Questions 1--13.}
\begin{tcolorbox}[breakable,colback=white,colframe=medgray,arc=1mm,boxrule=0.5pt]
\small
""" + ARCHIVE + r"""
\hfill\small\textit{The Archive Room} --- original ARise composition
\end{tcolorbox}
""")

rc_archive = [
(1,"Lina first enters the archive area because",["She is sent by the principal","A stuck maintenance door leads her to it","She is looking for sports equipment","The museum curator invites her","She follows a map in a textbook"],"B"),
(2,"The Millennium Time Capsule was originally planned to open in",["2000","2011","2014","2025","2026"],"D"),
(3,"Mr Hale's reaction when Lina shows the memo suggests he",["Already knew about the records but lacked proof","Does not believe the capsule exists","Wants to keep the discovery secret from students","Plans to cancel the history club","Blames Lina for trespassing"],"A"),
(4,"The Annex courtyard is significant because",["It is where the capsule was built","It was demolished before scans could locate the cylinder","It contains the archive room","It is now the museum","It was never part of the school"],"B"),
(5,"Lina's visit to the museum demonstrates",["She prefers museums to school","Independent research can solve institutional gaps","The capsule was destroyed","Mr Hale refused to help","The serial number was recorded incorrectly"],"B"),
(6,"The curator initially thought the cylinder was",["A science experiment","Theatre props","Sports equipment","A donation from the principal","An empty container"],"B"),
(7,"The principal's response to Lina's evidence is best described as",["Dismissive and angry","Proud and willing to act","Indifferent","Fearful of publicity","Sceptical about museums"],"B"),
(8,"During the ceremony, letters are read by",["Adults who wrote them as teenagers","Lina alone","Mr Hale only","Museum staff","Current Year 12 students"],"A"),
(9,"The passage suggests the capsule's value lies mainly in",["Financial worth of copper","Connecting past intentions with present community","Proving the school is older than the town","Winning a history competition","Replacing lost sports trophies"],"B"),
(10,"The phrase ``suspended punctuation'' (paragraph 1) implies",["The corridor is poorly written","Dust particles resemble marks that pause a sentence","Lina finds a grammar textbook","The archive is underwater","Mr Hale edits documents there"],"B"),
(11,"Lina's final attitude toward the new 2026 folder is",["Reluctant and bored","Ready to continue careful record-keeping","Angry that more work is assigned","Certain the task is impossible","Determined to leave the club"],"B"),
(12,"Which title best summarises the passage?",["The Lost Sports Day","Finding What Institutions Forget","A Guide to Museum Law","The Demolition of Annex B","Letters Never Opened"],"B"),
(13,"The overall tone of the ending is",["Hopeful and purposeful","Comic and light","Bitter and defeated","Frightening","Satirical"],"A"),
]
for n,stem,items,letter in rc_archive:
    parts.append(qn(n,stem,items)); ans("RC",letter)

parts.append(r"\vspace{0.3cm}\noindent\textbf{Read the following poem to answer Questions 14--18.}")
parts.append(r"\begin{tcolorbox}[colback=white,colframe=medgray,arc=1mm,boxrule=0.5pt]\small" + POEM + r"\end{tcolorbox}")

rc_poem = [
(14,"In stanza 1, the platform environment feels",["Empty of technology","Industrial and expectant","Dangerously overcrowded","Abandoned overnight","Celebratory and loud"],"B"),
(15,"``Thumb-storms'' (stanza 2) most likely refers to",["Damaged phones","People scrolling quickly on screens","Rain on the roof","Train delays","Angry messages"],"B"),
(16,"The ``gap'' in stanza 3 is portrayed as",["A safety hazard only","Something alive and receptive","A printing error","A ticket machine","A historical monument"],"B"),
(17,"``Departure is a practiced mercy'' suggests leaving can be",["Cruel and unavoidable","Skilled, routine, yet still painful","Illegal on this platform","Funny to observers","Always welcomed"],"B"),
(18,"The poem's mood is best described as",["Reflective and restrained","Furious","Mocking","Chaotic","Triumphant"],"A"),
]
for n,stem,items,letter in rc_poem:
    parts.append(qn(n,stem,items)); ans("RC",letter)

parts.append(r"\vspace{0.3cm}\noindent\textbf{Questions 19--22 refer to language and grammar.}")

rc_lang1 = [
(19,"Which sentence uses the correct homophone?",["The council will site the new library on Main Road.","Students should cite quietly in the exam hall.","She will sight her homework before dinner.","They will set the quote on the shelf.","The principal will sight the building code."],"A"),
(20,"Which line uses personification?",["The wind argued with the umbrellas.","The wind was like a shout.","The wind, a shout, tore the umbrellas.","The umbrellas shook in wind.","Wind speed reached 40 km/h."],"A"),
(21,"Which punctuation is correct?",["``Finish the draft,'' said Ms Chen, ``before Friday.''","``Finish the draft,'' said Ms Chen ``before Friday.''","``Finish the draft'' said Ms Chen, ``before Friday.''","``Finish the draft,'' Said Ms Chen, ``before Friday.''","Finish the draft, said Ms Chen before Friday."],"A"),
(22,"Which sentence has correct subject--verb agreement?",["The team of researchers are ready.","The team of researchers is ready.","The team of researchers were ready.","The team of researchers have been ready.","The team of researchers were being ready."],"B"),
]
for n,stem,items,letter in rc_lang1:
    parts.append(qn(n,stem,items)); ans("RC",letter)

parts.append(r"\vspace{0.3cm}\noindent\textbf{Read the following passage to answer Questions 23--35.}")
parts.append(r"\begin{tcolorbox}[breakable,colback=white,colframe=medgray,arc=1mm,boxrule=0.5pt]\small " + COOL + r"\hfill\small\textit{How Cities Cool Themselves} --- original ARise composition\end{tcolorbox}")

rc_cool = [
(23,"Urban areas can be hotter than suburbs mainly because",["There is less rainfall","Built surfaces absorb and retain heat","Mountains block wind","Schools use more power","People exercise more"],"B"),
(24,"Vegetation cools air partly by",["Blocking all sunlight permanently","Evaporating water, using energy","Painting leaves white","Removing oxygen","Increasing traffic speed"],"B"),
(25,"Light-coloured roofing is effective because it",["Absorbs more heat","Reflects more sunlight than dark roofing","Eliminates need for trees","Stops evaporation","Increases glare only"],"B"),
(26,"The passage presents green roofs as",["Too expensive to ever use","Helpful for insulation and stormwater","Replacements for all parks","Dangerous in wind","Useful only in winter"],"B"),
(27,"Air conditioning can worsen street heat when",["It is turned off","Hot air is expelled outdoors inefficiently","Buildings are painted white","Trees are planted nearby","Trams are electrified"],"B"),
(28,"Medieval Spanish street grids are mentioned to show",["Old cities had no heat problems","Narrow layouts can shade and channel wind","Modern cities should copy castles","Tourism reduces temperature","Markets cool neighbourhoods"],"B"),
(29,"The author implies urban cooling is a fairness issue because",["Only wealthy people use buses","Heat exposure differs by where people walk and wait","Country students are unaffected","Airports are always cool","Uniforms trap heat"],"B"),
(30,"Permeable pavements help trees by",["Allowing water into soil","Heating the roots","Removing shade","Blocking roots with plastic","Stopping rainfall"],"A"),
(31,"Which strategy is warned as insufficient alone?",["Community consultation","Reflective paint without shade","Planting in compacted soil","Electrified transport","Cross-ventilation"],"B"),
(32,"Singapore's bus-stop misting is cited as an example of",["Water-based local cooling","Uniform policy","Indoor air conditioning","Road widening","Removing vegetation"],"A"),
(33,"The passage's primary purpose is to",["Argue against all city living","Explain how cities overheat and ways to cool them","Describe one building project","Promote a single product","Criticise students"],"B"),
(34,"Satellite thermal maps are mentioned as",["Entertainment tools","Data sources for planning","Ways to cool roofs directly","Student homework","Replacements for trees"],"B"),
(35,"The tone of the passage is best described as",["Informative and balanced","Comic","Angry","Fictional and nostalgic","Sarcastic"],"A"),
]
for n,stem,items,letter in rc_cool:
    parts.append(qn(n,stem,items)); ans("RC",letter)

parts.append(r"\vspace{0.3cm}\noindent\textbf{Read Passage A and Passage B to answer Questions 36--41.}")
parts.append(r"\begin{tcolorbox}[colback=white,colframe=medgray,arc=1mm,boxrule=0.5pt]\small\textbf{Passage A --- Uniform Policy Memo}\par\vspace{0.2em}" + UNIF_A + r"\end{tcolorbox}")
parts.append(r"\begin{tcolorbox}[colback=white,colframe=medgray,arc=1mm,boxrule=0.5pt]\small\textbf{Passage B --- Student Council Submission}\par\vspace{0.2em}" + UNIF_B + r"\end{tcolorbox}")

rc_dual = [
(36,"Both passages agree that uniforms",["Should be abolished immediately","Relate to student wellbeing or belonging","Are unrelated to learning","Cost families nothing","Are never reviewed"],"B"),
(37,"Passage A emphasises",["Creative expression above all","Shared baseline and equity","Survey statistics","Sock-colour detentions","Museum partnerships"],"B"),
(38,"Passage B proposes",["No uniforms ever","Moderated flexibility with retained blazers for assemblies","Identical policies to Passage A","Eliminating sport uniforms","Mandatory creative dress days"],"B"),
(39,"Which issue does Passage B criticise more directly?",["Lab safety","Rigid enforcement over minor details","Religious garments","Annual reviews","Income gaps"],"B"),
(40,"The 62\% figure in Passage B supports",["Complete abolition","Moderated flexibility","Stricter rules","Longer assemblies","Higher clothing costs"],"B"),
(41,"Together the passages could best inform",["A balanced policy review","A creative writing task only","A mathematics test","A science experiment","A museum opening"],"A"),
]
for n,stem,items,letter in rc_dual:
    parts.append(qn(n,stem,items)); ans("RC",letter)

parts.append(r"\vspace{0.3cm}\noindent\textbf{Read the following passage to answer Questions 42--47.}")
parts.append(r"\begin{tcolorbox}[colback=white,colframe=medgray,arc=1mm,boxrule=0.5pt]\small " + BUSKER + r"\hfill\small\textit{One Chorus} --- original ARise composition\end{tcolorbox}")

rc_busker = [
(42,"The busker's sign offers",["Free food","Songs in exchange for stories","Piano lessons","Bus tickets","Weather forecasts"],"B"),
(43,"Mara initially stops because",["She recognises the song","She is sceptical but drawn in","She has no homework","The rain has already soaked her","The principal asked her to listen"],"B"),
(44,"The busker treats Mara's admission as",["A story worth a melody","Too private to acknowledge","A reason to call security","An advertisement","A joke"],"A"),
(45,"The glass roof is important because",["It amplifies the guitar","It keeps rain off while allowing the scene to continue","It blocks all sound","It is mentioned as unsafe","It hides the busker"],"B"),
(46,"Mara's final feeling is best described as",["Unchanged irritation","Quiet carry-over of the moment","Anger at the busker","Desire to become famous","Confusion about the rain"],"B"),
(47,"The passage's main theme is",["Cheating on homework","Human attention exchanged generously","The history of arcades","Why buses are late","Museum research"],"B"),
]
for n,stem,items,letter in rc_busker:
    parts.append(qn(n,stem,items)); ans("RC",letter)

parts.append(r"\vspace{0.3cm}\noindent\textbf{Questions 48--50 refer to language and grammar.}")
rc_lang2 = [
(48,"Which word is spelled correctly?",["accomodate","accommodate","acommodate","accomodation","accommadate"],"B"),
(49,"Which revision best reduces wordiness?",["Due to the fact that it was raining, we stayed.","Because it was raining, we stayed.","On account of rain being present, we stayed.","Seeing as how it was raining, we stayed.","The reason was because of rain, so we stayed."],"B"),
(50,"Which sentence is punctuated correctly?",["Students who arrive late, must sign in.","Students, who arrive late must sign in.","Students who arrive late must sign in.","Students who arrive late must, sign in.","Students who arrive late must sign, in."],"C"),
]
for n,stem,items,letter in rc_lang2:
    parts.append(qn(n,stem,items)); ans("RC",letter)

parts.append(r"\ariseendsec{READING COMPREHENSION SECTION}")

# === VR SECTION ===
parts.append(r"""
\fancyhead[R]{\small\textit{Section 4: Verbal Reasoning}}
\sectionbanner{SECTION 4: VERBAL REASONING}
\sectioninfo{30 minutes}{60 questions}{NOT permitted}
\textbf{Instructions:} Choose the best answer from \textbf{A}, \textbf{B}, \textbf{C}, \textbf{D} or \textbf{E}.
\vspace{0.2cm}
""")

parts.append(qn(1, r"\textbf{DOCTOR} is to \textbf{HOSPITAL} as \textbf{TEACHER} is to:", ["school","hospital","library","office","kitchen"])); ans("VR","A")

vr_data = [
(2,r"Synonym for \textbf{BRISK}:",["slow","lively","heavy","silent","gloomy"],"B"),
(3,r"Antonym for \textbf{SCARCE}:",["rare","plentiful","thin","fragile","hidden"],"B"),
(4,r"\textbf{KEY} is to \textbf{LOCK} as \textbf{PASSWORD} is to:",["door","account","screen","letter","bank"],"B"),
(5,r"Odd one out:",["violin","cello","flute","viola","double bass"],"C"),
(6,r"Complete: IMPossible, IMmature, IM\_\_\_\_",["polite","mortal","perfect","patient","partial"],"B"),
(7,r"\textbf{AUTHOR} is to \textbf{BOOK} as \textbf{COMPOSER} is to:",["concert","symphony","audience","piano","theatre"],"B"),
(8,r"Most similar to \textbf{METICULOUS}:",["careless","precise","rapid","noisy","hostile"],"B"),
(9,r"If CLOUD is coded as DMPVE, how is STORM coded?",["TUSP N","TUSPN","TUQNO","TUPSN","TUSPO"],"B",r"Each letter +1"),
(10,r"Sentence completion: Despite the \_\_\_\_ forecast, the picnic went ahead.",["stormy","promising","uncertain","severe","gloomy"],"B"),
(11,r"\textbf{HOT} is to \textbf{COLD} as \textbf{SHALLOW} is to:",["deep","wide","empty","dark","smooth"],"A"),
(12,r"Odd one out:",["rectangle","square","rhombus","triangle","parallelogram"],"D"),
(13,r"Synonym for \textbf{ALLEVIATE}:",["worsen","ease","ignore","collect","divide"],"B"),
(14,r"\textbf{PILOT} is to \textbf{COCKPIT} as \textbf{CAPTAIN} is to:",["ship","crew","harbour","map","sail"],"A"),
(15,r"Anagram of \textbf{LISTEN} that names a silent thing:",["enlist","silent","inlets","tinsel","elints"],"B"),
(16,r"Which word does not belong?",["benevolent","kind","cruel","compassionate","humane"],"C"),
(17,r"Complete analogy: \textbf{PAGE} is to \textbf{BOOK} as \textbf{STEP} is to \_\_\_\_",["door","stair","floor","wall","roof"],"B"),
(18,r"Antonym for \textbf{VERBOSE}:",["wordy","concise","loud","formal","lengthy"],"B"),
(19,r"If $A=1$, $B=2$\ldots$Z=26$, sum of \textbf{ARC}?",["22","24","26","28","30"],"A"),
(20,r"\textbf{FRAGILE} is to \textbf{HANDLE CAREFULLY} as \textbf{PERISHABLE} is to:",["refrigerate","celebrate","ignore","display","freeze"],"A"),
(21,r"Word picture: \begin{tcolorbox}[colback=lightgray,colframe=medgray,arc=1mm,boxrule=0.5pt,width=0.28\textwidth]\centering\large\textbf{TOO}\\\textbf{LITTLE}\\\textbf{TIME}\end{tcolorbox} Which phrase?",["plenty of time","not enough time","exactly on time","time to spare","wasting time"],"B"),
(22,r"Sentence: The committee \_\_\_\_ its decision after lengthy debate.",["made","maked","have made","making","makes"],"A"),
(23,r"\textbf{OPTIMIST} is to \textbf{HOPEFUL} as \textbf{PESSIMIST} is to:",["cheerful","doubtful","silent","wealthy","active"],"B"),
(24,r"Odd one out:",["ocean","river","lake","desert","stream"],"D"),
(25,r"Code: $\heartsuit\,\square\,\triangle$ = ``Cats like milk.''; $\triangle\,\heartsuit$ = ``Milk is white.'' What is $\triangle$?",["Cats","Like","Milk","Is","White"],"C"),
(26,r"Synonym for \textbf{ABRUPT}:",["sudden","gentle","lengthy","polite","steady"],"A"),
(27,r"\textbf{SCULPTOR} is to \textbf{STATUE} as \textbf{POET} is to:",["paper","verse","voice","stage","ink"],"B"),
(28,r"Which pair is closest in meaning?",["begin / commence","begin / end","begin / stall","begin / ruin","begin / hide"],"A"),
(29,r"Rearrange the letters of \textbf{RESCUE} to name a verb meaning ``make safe''.",["secure","rescue","cereus","ceruse","recuse"],"B"),
(30,r"Complete: She is \_\_\_\_ than her older brother.",["tall","taller","tallest","more tall","most tall"],"B"),
(31,r"\textbf{QUESTION} is to \textbf{ANSWER} as \textbf{PROBLEM} is to:",["solution","mystery","delay","noise","argument"],"A"),
(32,r"Odd one out:",["microphone","thermometer","barometer","speedometer","odometer"],"A"),
(33,r"Antonym for \textbf{TRANSPARENT}:",["clear","opaque","obvious","open","bright"],"B"),
(34,r"\textbf{HARVEST} is to \textbf{AUTUMN} as \textbf{PLANTING} is to:",["spring","winter","summer","evening","harvest"],"A"),
(35,r"Bridge: \textbf{CON \_ \_ \_ ION}",["VEN","TRA","CRE","DUC","STR"],"B",r"CONVENTION"),
(36,r"Most similar to \textbf{RESILIENT}:",["fragile","tough","lazy","noisy","bitter"],"B"),
(37,r"If NORTH becomes OPVUI, EAST becomes?",["FBTU","GCBU","GDTU","FBTV","GCTU"],"A",r"+1 each letter"),
(38,r"Sentence logic: All poets read. Some readers write. Which must be true?",["All writers are poets","Some who read may write","No poets write","All readers are poets","Some poets never read"],"B"),
(39,r"\textbf{MINOR} is to \textbf{MAJOR} as \textbf{INFERIOR} is to:",["superior","equal","average","junior","outer"],"A"),
(40,r"Which word completes both: \_\_\_\_ mail and \_\_\_\_ pain?",["chain","post","back","air","stamp"],"C",r"chain mail / back pain"),
(41,r"Synonym for \textbf{DILIGENT}:",["lazy","hardworking","careless","noisy","proud"],"B"),
(42,r"Ranking: Eva is faster than Finn. Finn is faster than Gia. Hal is slower than Gia. Who is fastest?",["Eva","Finn","Gia","Hal","Eva and Finn tie"],"A"),
(43,r"\textbf{CAMERA} is to \textbf{PHOTOGRAPH} as \textbf{TELESCOPE} is to:",["observation","star image","darkness","lens","orbit"],"B"),
(44,r"Odd one out:",["synonym","antonym","homonym","acronym","polygon"],"E"),
(45,r"Code puzzle: 2$\heartsuit$ = 10; 3$\heartsuit$ = 15; 5$\heartsuit$ = ?",["20","25","30","35","40"],"B"),
(46,r"Complete: Neither the coach nor the players \_\_\_\_ ready.",["was","were","is","are","be"],"B"),
(47,r"\textbf{EXPAND} is to \textbf{CONTRACT} as \textbf{ASCEND} is to:",["climb","descend","rise","float","enter"],"B"),
(48,r"Anagram of \textbf{REACT} naming a stage worker:",["trace","caret","react","cater","crate"],"B"),
(49,r"Most opposite of \textbf{BREVITY}:",["shortness","lengthiness","clarity","silence","speed"],"B"),
(50,r"\textbf{ARCHITECT} is to \textbf{BLUEPRINT} as \textbf{CHEF} is to:",["kitchen","recipe","meal","restaurant","oven"],"B"),
(51,r"Which sentence is best?",["Me and him went to the debate.","Him and I went to the debate.","He and I went to the debate.","I and he went to the debate.","He and me went to the debate."],"C"),
(52,r"Synonym for \textbf{FEASIBLE}:",["impossible","achievable","fragile","ancient","hostile"],"B"),
(53,r"Dictionary order: which comes first?",["bridge","bridle","brief","bright","bring"],"A"),
(54,r"\textbf{FILTER} is to \textbf{WATER} as \textbf{SIEVE} is to:",["flour","fire","sound","cloth","stone"],"A"),
(55,r"Alien: \textit{Tel mora} = ``I run''; \textit{Ven mora} = ``You run''; \textit{Tel sara} = ``I jump''. ``You jump''?",["Ven sara","Tel ven","Sara ven","Ven tel","Mora sara"],"A"),
(56,r"Antonym for \textbf{HASTY}:",["quick","deliberate","rapid","swift","sudden"],"B"),
(57,r"Complete analogy: \textbf{CIRCLE} is to \textbf{SPHERE} as \textbf{SQUARE} is to:",["cube","triangle","line","cone","pyramid"],"A"),
(58,r"Which does not fit?",["whisper","murmur","shout","mutter","mumble"],"C"),
(59,r"\textbf{GENEROUS} is to \textbf{STINGY} as \textbf{TRANSPARENT} is to:",["clear","secretive","open","honest","visible"],"B"),
(60,r"Make the best sentence from: \textit{innovation / drives / sustainable / modern / technology}. First letter of the \textbf{last} word?",["Y","N","G","T","E"],"A",r"``Modern technology drives sustainable innovation''"),
]
for row in vr_data:
    if len(row)==5:
        n,stem,items,letter,expl = row
    else:
        n,stem,items,letter = row
        expl = ""
    parts.append(qn(n,stem,items)); ans("VR",letter,expl)

parts.append(r"\ariseendsec{VERBAL REASONING SECTION}")

# PW + CW
parts.append(r"""
\fancyhead[L]{\small\textit{ARise Year 8 \& 9 --- SHS Practice Exam \ |\ Exam Set 5}}
\fancyhead[R]{\small\textit{Section 5: Persuasive Writing}}
\sectionbanner{SECTION 5: PERSUASIVE WRITING}
\sectioninfo{20 minutes}{1 extended task}{Pen only --- plan first}
\begin{tcolorbox}[colback=white,colframe=ariseblack,arc=2mm,boxrule=1pt]
\textbf{\large BACKGROUND INFORMATION}\\[0.2cm]
\small
Some education departments are debating a \textbf{four-day school week} for secondary students: students would attend school four days per week with \textbf{longer daily hours}, instead of five shorter days.

Supporters argue that longer blocks allow deeper focus on complex subjects, reduce daily transitions that waste learning time, and give families an extra day for appointments, sport, part-time work or rest. Some rural schools note transport savings when buses run four days instead of five.

Critics worry that longer days may reduce concentration, especially for younger adolescents, and that childcare costs could rise for families who work five days a week. Teachers' unions question whether lesson planning and marking would be squeezed, and whether sport, music and clubs would lose after-school time.

Pilot schools report mixed results: improved attendance in some cases, but also complaints about fatigue in later periods. Researchers say outcomes depend on how timetables, breaks and homework are redesigned --- not on the change alone.
\end{tcolorbox}
\vspace{0.3cm}
\begin{tcolorbox}[colback=lightgray,colframe=ariseblack,arc=2mm,boxrule=1.2pt]
\centering\textbf{\large WRITING TASK}\\[0.2cm]
\large\textit{``Secondary schools should adopt a four-day school week with longer daily hours.''}\\[0.2cm]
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
\fancyhead[R]{\small\textit{Section 6: Creative Writing}}
\sectionbanner{SECTION 6: CREATIVE WRITING}
\sectioninfo{20 minutes}{1 extended task}{Pen only --- plan first}
\begin{tcolorbox}[colback=lightgray,colframe=ariseblack,arc=2mm,boxrule=1.2pt]
\centering\textbf{\large WRITING TASK}\\[0.2cm]
\large\textit{Write a story that begins with:}\\[0.2cm]
\large\textit{``The photograph in the drawer showed a place I had never visited, but my grandmother swore I had.''}\\[0.2cm]
\normalsize Continue the story in any direction you choose.
\end{tcolorbox}
\vspace{0.3cm}
\textbf{When writing your response:}
\begin{itemize}[itemsep=1pt]
\item Begin with the exact opening sentence provided
\item Use paragraphs and varied sentence lengths
\item Aim for \textbf{200--280 words}
\end{itemize}
\planbox
\textbf{Your Response:}\\[0.15cm]
\writinglines[16]
\begin{center}
\begin{tcolorbox}[colback=arisegray,colframe=ariseblack,width=0.88\textwidth,arc=2mm,boxrule=1.5pt]
\color{white}\centering\large\textbf{END OF EXAM SET 5}\\[0.15cm]
\normalsize\textit{You have completed all six sections. Please review your work.}\\[0.1cm]
\small\textit{ARise Tutoring Practice Exam Package\ \ |\ \ \textcopyright\ ARise Tutoring 2026}
\end{tcolorbox}
\end{center}
\end{document}
""")

EXAM.write_text("\n".join(parts))

# === ANSWER KEY ===
ans_preamble = r"""\documentclass[11pt,a4paper]{article}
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
\newcommand{\anssec}[1]{\vspace{0.5cm}\begin{tcolorbox}[colback=arisegray,colframe=ariseblack,width=\textwidth,arc=0mm,boxrule=0pt,top=4pt,bottom=4pt]\color{white}\Large\textbf{#1}\end{tcolorbox}\vspace{0.25cm}}
\newcommand{\openanstable}{\begin{longtable}{|>{\raggedright\arraybackslash}p{1.5cm}|>{\centering\arraybackslash}p{1.5cm}|>{\raggedright\arraybackslash}p{12.2cm}|}\hline\textbf{Question} & \textbf{Answer} & \textbf{Explanation} \\\hline\endfirsthead\hline\textbf{Question} & \textbf{Answer} & \textbf{Explanation} \\\hline\endhead\hline\endfoot\hline\endlastfoot}
\newcommand{\closeanstable}{\end{longtable}}
\begin{document}
\thispagestyle{empty}
\vspace*{0.5cm}
\begin{center}
{\Large\textbf{ARISE TUTORING}}\\[0.2cm]
{\LARGE\textbf{ANSWER KEY --- EXAM SET 5}}\\[0.15cm]
{\large Practice Exam Set 5}
\end{center}
\vspace{0.6cm}
\begin{tcolorbox}[colback=lightgray,colframe=ariseblack,arc=2mm,boxrule=1pt]
This answer key lists the correct multiple-choice answers (A--E) for Sections 1--4, with brief explanations where helpful. Sections 5--6 include guidance for reviewing your writing responses.
\end{tcolorbox}
\newpage
\raggedright
"""

ans_lines = [ans_preamble]
sec_names = {"M":"Section 1: Mathematics","NR":"Section 2: Numerical Reasoning","RC":"Section 3: Reading Comprehension","VR":"Section 4: Verbal Reasoning"}
for sec in ["M","NR","RC","VR"]:
    ans_lines.append(f"\\anssec{{{sec_names[sec]}}}")
    ans_lines.append("\\openanstable")
    for i,(letter,expl) in enumerate(A[sec],1):
        expl_tex = f"{{\\small {expl}}}" if expl else ""
        ans_lines.append(f"Q{i} & \\textbf{{{letter}}} & {expl_tex} \\\\ \\hline")
    ans_lines.append("\\closeanstable")

ans_lines.append(r"""
\anssec{Section 5: Persuasive Writing --- Review Guide}
\textbf{Prompt:} Secondary schools should adopt a four-day school week with longer daily hours.
\textbf{A strong response should:}
\begin{itemize}
\item State a clear \textbf{for} or \textbf{against} position in the opening
\item Provide at least \textbf{two distinct reasons} with examples
\item Acknowledge and counter at least \textbf{one opposing viewpoint}
\item Use persuasive techniques and logical structure
\item Aim for 200--280 words with controlled grammar and spelling
\end{itemize}
\anssec{Section 6: Creative Writing --- Review Guide}
\textbf{Prompt:} The photograph in the drawer showed a place I had never visited, but my grandmother swore I had.
\textbf{A strong response should:}
\begin{itemize}
\item Begin with the exact opening sentence provided
\item Use descriptive language for setting and character
\item Show a clear narrative arc (even if open-ended)
\item Demonstrate originality and relevance to the prompt
\item Aim for 200--280 words with varied sentences and accurate punctuation
\end{itemize}
\end{document}
""")

ANS.write_text("\n".join(ans_lines))

print("Counts:", {k:len(v) for k,v in A.items()})
print("Exam lines:", len(parts))
print("Written:", EXAM, ANS)
