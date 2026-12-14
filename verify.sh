#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
python3 - <<'PY'
import json, pathlib, subprocess
entries=json.loads(pathlib.Path("catalogue.json").read_text())
assert entries and len({e["id"] for e in entries})==len(entries)
for entry in entries:
    for field in ("proof","review","checks"):
        assert pathlib.Path(entry[field]).is_file(), entry[field]
    print("Checking",entry["id"],flush=True)
    subprocess.run(["bash",entry["checks"]],check=True)
print("All computational checks passed.")
PY
