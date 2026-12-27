"""Does the distinction recruited by a selected experiment change the next world?"""
import argparse
import json
from pathlib import Path

from choose_probe import fresh, load_host
from return_loop import trial
from verify_contact import verify


def compare(host, m, warmup):
    (a, grid), (b, other) = [trial(host, m, seq, True, 'learned', warmup=warmup)
                             for seq in [(1, -1), (-1, 1)]]
    assert grid == other and a['view'] == b['view']
    return a['motor'] != b['motor'], a['after'] != b['after']


def transfer(host, m):
    before = compare(host, m, 0)
    assert before == (False, False)
    report = verify(m, host)
    assert report['margin'] == 1 and m.distinct == 1
    effects = [compare(host, m, k) for k in range(64)]
    assert effects[0] == (True, True)
    return dict(before=before, after=effects[0], trials=len(effects),
                pulse=sum(a for a, b in effects), world=sum(b for a, b in effects),
                changed_at=[i for i, (a, b) in enumerate(effects) if b])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('host_file', type=Path)
    args = parser.parse_args()
    print(json.dumps(transfer(load_host(args.host_file), fresh())))
