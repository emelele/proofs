#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c SHA256SUMS
python3 - <<'PY'
import sys
sys.path.insert(0,"verification")
from peak import distribution
observed=distribution(64)[31]
assert observed == 74434433291948972
from pathlib import Path
reference=Path("results/peak.log").read_text().splitlines()[0]
assert reference == f"jump {observed}"
assert reference != f"jump {observed+1}"
PY
bash verification/audit.sh "$@"
