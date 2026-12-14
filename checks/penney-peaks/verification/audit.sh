#!/usr/bin/env bash
# Run from any directory. No writes in the dossier, no external requests.
set -euo pipefail
cd "$(dirname "$0")/.."
replay() {
    echo "Checking $1"
    python3 -B "verification/$1.py" | diff -u "results/$2.log" -
}
replay pen_small small
replay newton newton
replay peak peak
replay boundary boundary
replay totals totals
python3 -B verification/algebra.py
replay penney_pie pie
replay penney_limits limits
replay penney_finite_check finite
replay repair repair
replay spectrum spectrum
replay pen_secondary secondary
replay penney_gamma gamma
if [[ ${1:-} == --full ]]; then
    replay rise rise
    (cd verification && python3 -B -c 'from rise import exhaustive; exhaustive(12,5)') | diff -u results/cross.log -
    work=$(mktemp -d)
    trap 'rm -f "$work/ends"; rmdir "$work"' EXIT
    g++ -O3 -std=c++17 -Wall -Wextra -D_GLIBCXX_ASSERTIONS -fsanitize=undefined -fsanitize-undefined-trap-on-error verification/penney_spectrum_check.cpp -o "$work/ends"
    "$work/ends" | diff -u results/spectrum_independent.log -
fi
echo 'All selected checks passed.'
