#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
g++ -std=c++17 -O3 -ftrapv boxes.cpp -o "$work/boxes"
{
  "$work/boxes"
  python3 verify.py
  python3 families.py
  python3 barrier.py
} > "$work/checks.txt"
diff -u checks.txt "$work/checks.txt"
cat "$work/checks.txt"
python3 enumerate_graphs.py | diff -u graphs.txt -
g++ -std=c++17 -O3 -ftrapv large.cpp -o "$work/large"
"$work/large" | diff -u large.txt -
python3 check_large.py
