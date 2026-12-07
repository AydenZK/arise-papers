#!/usr/bin/env bash
#
# compile.sh - cross-platform LaTeX build helper for ARise papers.
#
# Works on macOS / Linux (native latexmk) and Windows/WSL (MiKTeX via interop).
# Compiles a paper's .tex inside its own folder so build artifacts stay contained.
#
# Engine selection (first available wins):
#   1. latexmk      - native TeX Live / MacTeX (preferred; handles reruns)
#   2. pdflatex     - native, run 3x (no latexmk installed)
#   3. pdflatex.exe - WSL + Windows MiKTeX, run 3x (no Perl needed)
#
# Usage:
#   ./compile.sh <path>            Compile the paper at <path>
#   ./compile.sh <path> --clean    Remove build artifacts but keep the PDF
#   ./compile.sh --help
#
# <path> may be either a paper folder or a .tex file, e.g.
#   ./compile.sh papers/full_sets/full_set_1
#   ./compile.sh papers/full_sets/full_set_1/full_set_1.tex

set -euo pipefail

usage() {
	sed -n '3,25p' "$0" | sed 's/^# \{0,1\}//'
}

if [ "${1:-}" = "--help" ] || [ "${1:-}" = "-h" ] || [ -z "${1:-}" ]; then
	usage
	[ -z "${1:-}" ] && exit 1 || exit 0
fi

target="$1"
clean=false
if [ "${2:-}" = "--clean" ] || [ "${2:-}" = "-c" ]; then
	clean=true
fi

# Resolve the .tex file and its directory from the given path.
if [ -d "$target" ]; then
	dir="$target"
	base="$(basename "$target")"
	tex="$base.tex"
	if [ ! -f "$dir/$tex" ]; then
		found="$(find "$dir" -maxdepth 1 -name '*.tex' | head -n 1)"
		if [ -z "$found" ]; then
			echo "error: no .tex file found in '$dir'" >&2
			exit 1
		fi
		tex="$(basename "$found")"
	fi
elif [ -f "$target" ]; then
	dir="$(dirname "$target")"
	tex="$(basename "$target")"
else
	echo "error: '$target' is not a file or directory" >&2
	exit 1
fi

# Pick an engine.
ENGINE=""
for cand in latexmk pdflatex pdflatex.exe; do
	if command -v "$cand" >/dev/null 2>&1; then
		ENGINE="$cand"
		break
	fi
done
if [ -z "$ENGINE" ]; then
	echo "error: no LaTeX engine found (looked for latexmk, pdflatex, pdflatex.exe)." >&2
	echo "  - macOS:       brew install --cask mactex-no-gui" >&2
	echo "  - Linux/WSL:   sudo apt install texlive-latex-extra texlive-pictures texlive-science latexmk" >&2
	echo "  - Windows/WSL: install MiKTeX on Windows (provides pdflatex.exe via interop)" >&2
	exit 127
fi

cd "$dir"
name="${tex%.tex}"

clean_artifacts() {
	if [ "$ENGINE" = "latexmk" ]; then
		latexmk -c "$tex"
	else
		rm -f "$name".{aux,log,out,toc,lof,lot,fls,fdb_latexmk,nav,snm,synctex.gz}
	fi
}

if [ "$clean" = true ]; then
	echo ">> cleaning artifacts in $dir (keeping PDF)"
	clean_artifacts
	exit 0
fi

pdf="$name.pdf"

# Common gotcha on Windows/WSL: the output PDF is open in a viewer (Adobe, etc.),
# which locks the file so pdflatex/latexmk cannot overwrite it. Detect this up
# front with a no-op append (writes nothing, does not alter the PDF) so we can
# fail with a clear message instead of a cryptic engine error.
locked_pdf_hint() {
	echo "" >&2
	echo "error: cannot write '$dir/$pdf' — it looks locked." >&2
	echo "       It is probably open in a PDF viewer. Close the viewer, then re-run:" >&2
	echo "           ./compile.sh \"$dir\"" >&2
}
if [ -e "$pdf" ] && ! ( exec 3>>"$pdf" ) 2>/dev/null; then
	locked_pdf_hint
	exit 1
fi

echo ">> compiling $dir/$tex with $ENGINE"
set +e
if [ "$ENGINE" = "latexmk" ]; then
	latexmk -pdf -interaction=nonstopmode -halt-on-error "$tex"
	status=$?
else
	# No latexmk: run the engine 3x to settle refs/labels/tikz externalization.
	status=0
	for pass in 1 2 3; do
		echo ">> pass $pass/3"
		"$ENGINE" -interaction=nonstopmode -halt-on-error "$tex"
		status=$?
		[ $status -eq 0 ] || break
	done
fi
set -e

if [ $status -ne 0 ]; then
	# If the PDF became unwritable mid-run, surface the locked-file hint too.
	if [ -e "$pdf" ] && ! ( exec 3>>"$pdf" ) 2>/dev/null; then
		locked_pdf_hint
	fi
	echo ">> FAILED ($ENGINE exit $status). Check $dir/$name.log for the first error." >&2
	exit $status
fi
echo ">> done: $dir/$pdf"
