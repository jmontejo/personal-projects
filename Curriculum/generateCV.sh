#!/usr/bin/env bash
# Build CV PDFs into build/.
#   ./generateCV.sh                          all versions in versions/
#   ./generateCV.sh PMFinance LeadPharma     selected versions
#   ./generateCV.sh -c caterpillar PMPharma  one version + custom/caterpillar.tex overrides
set -euo pipefail
cd "$(dirname "$0")"

custom=""
while getopts "c:" opt; do
  case $opt in c) custom="$OPTARG" ;; *) echo "usage: $0 [-c custom] [Version ...]"; exit 1 ;; esac
done
shift $((OPTIND - 1))

# moderncv*.cls / *.sty live in style/, the photo in assets/
export TEXINPUTS="./style//:./assets//:${TEXINPUTS:-}"
mkdir -p build

if [ "$#" -gt 0 ]; then versions=("$@"); else
  versions=(); for f in versions/*.tex; do versions+=("$(basename "$f" .tex)"); done
fi

for v in "${versions[@]}"; do
  [ -f "versions/$v.tex" ] || { echo "no such version: versions/$v.tex"; exit 1; }
  job="cv_jmontejo_${v}${custom:+_$custom}"
  defs="\\def\\version{$v}"
  if [ -n "$custom" ]; then
    [ -f "custom/$custom.tex" ] || { echo "no such custom file: custom/$custom.tex"; exit 1; }
    defs="$defs\\def\\custom{$custom}"
  fi
  if pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname="$job" "$defs\\input{cv_jmontejo}" >/dev/null; then
    pages=$(pdfinfo "build/$job.pdf" 2>/dev/null | awk '/^Pages:/{print $2}')
    echo "ok   build/$job.pdf  (${pages:-?} pages)"
  else
    echo "FAIL $v  -> see build/$job.log"; tail -n 20 build/$job.log; exit 1
  fi
done
