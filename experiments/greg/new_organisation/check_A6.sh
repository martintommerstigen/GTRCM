#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B -W error::ResourceWarning -m unittest test_artifact test_a6 test_revisit test_field test_recruit_v11 test_renew2 test_packed_checkpoint
# Optional local artifact integrity and equivalence, not raw histories.
if [[ -f A6_motion_weights.local.json ]]; then
python3 -B - <<'PY'
import json, hashlib
from pathlib import Path
from motion_validate import verify
from shadow6 import canonical
p=Path('A6_motion_weights.local.json')
s=json.loads(p.read_bytes())
print('motion weights sha256',hashlib.sha256(canonical(s)).hexdigest())
print('pure vs numpy',verify(s))
PY
fi
