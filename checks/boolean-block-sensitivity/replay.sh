#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
python3 -B - <<'PY'
from pathlib import Path
from hashlib import sha256
for line in Path('SHA256SUMS').read_text().splitlines():
    expected, name = line.split('  ',1)
    if sha256(Path(name).read_bytes()).hexdigest() != expected:
        raise SystemExit('Checksum mismatch in '+name)
print('Input checksums passed')
PY
python3 -B -m unittest discover -s tests -v
{
  python3 -B verification/uniform.py
  python3 -B verification/bounds.py
  python3 -B verification/witness.py
  python3 -B verification/edges.py
  python3 -B verification/faces.py
} | diff -u expected.txt -
cat expected.txt
echo 'Boolean block sensitivity computations passed.'
