"""A5.6. First observable divergence over repeated physical contacts in Host."""
from collections import Counter
import argparse
import json
from pathlib import Path

from choose_probe import fresh, load_host
from return_loop import trial
from verify_contact import verify


def run(m, host):
    verify(m, host)
    results = {}
    for name, mode, follow in [('feedback', 'learned', True),
                               ('open', 'learned', False), ('forced_end', 'end', True)]:
        press, height = Counter(), Counter()
        for k in range(64):
            (a, grid), (b, other) = [
                trial(host, m, seq, True, mode, warmup=k, horizon=32, follow=follow)
                for seq in [(1, -1), (-1, 1)]]
            assert a['view'] == b['view'] and grid == other
            for j, counts in enumerate((press, height)):
                index = next((i for i, (x, y) in enumerate(zip(a['path'], b['path']), 1)
                              if x[j] != y[j]), 'unresolved')
                counts[index] += 1
        results[name] = dict(press=dict(press), height=dict(height))
    assert results['feedback']['height'][1] == 9
    assert results['forced_end']['height'] == {'unresolved': 64}
    return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('host_file', type=Path)
    args = parser.parse_args()
    print(json.dumps(run(fresh(), load_host(args.host_file))))
