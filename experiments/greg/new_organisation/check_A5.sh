#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B -W error::ResourceWarning -m unittest test_revisit test_field test_recruit_v11 test_renew2 test_packed_checkpoint >/dev/null
if [[ $# -eq 0 ]]; then exit 0; fi
host=$1
if [[ -d /dev/shm && -w /dev/shm ]]; then export TMPDIR=/dev/shm; fi
check() {
    local output=$1 script=$2
    shift 2
    python3 -B "$script" "$@" | cmp - "$output"
    printf '%s identical\n' "$output"
}
# Optional local regression against the original rolling segment only.
check A5_results.jsonl history_choice.py
check A5_motor.json return_loop.py "$host"
check A5_probe.json choose_probe.py "$host"
check A5_verify.json verify_contact.py "$host"
check A5_transfer.json transfer_probe.py "$host"
check A5_delay.json delayed_action.py "$host"
