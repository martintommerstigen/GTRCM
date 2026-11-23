#!/usr/bin/env python3
"""Rolf source-drift handoff: independently verifiable *local* recovery evidence.

Does not copy conversation content, run a language model, update trusted source
hashes, infer a successor's identity, send messages or authorize transport.
"""
from __future__ import annotations
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import stat

CASE = 'ROLF-CONTINUITY-SOURCE-DRIFT-20261123-R1'
SHA256 = re.compile(r'^[0-9a-f]{64}$')
MANIFEST = Path('transport/memory/knowledge_layers.json')


def canonical(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':')).encode('utf-8')


def digest(data):
    return hashlib.sha256(data).hexdigest()


MAX_SOURCE_BYTES = 32 * 1024 * 1024


def read_source_bytes(root, rel):
    """Read pinned regular-file bytes without following symlink components.

    Uses directory descriptors and O_NOFOLLOW (Linux/Unix). Also rejects a
    changed opened file or replacement of the final pathname during the read.
    It does NOT authenticate the contents/author or make a distributed
    snapshot of several files; concurrent external changes remain possible.
    """
    if not isinstance(rel, str) or not rel or Path(rel).is_absolute():
        raise ValueError('unsafe source path')
    parts = Path(rel).parts
    if not parts or any(x in ('..', '.', '') for x in parts):
        raise ValueError('unsafe source path')
    if not all(hasattr(os, name) for name in ('O_NOFOLLOW', 'O_DIRECTORY')):
        raise RuntimeError('safe source open requires O_NOFOLLOW/O_DIRECTORY')
    dflags = os.O_RDONLY | os.O_NOFOLLOW | os.O_DIRECTORY
    fflags = os.O_RDONLY | os.O_NOFOLLOW | getattr(os, 'O_NONBLOCK', 0)
    dfd = None
    try:
        dfd = os.open(Path(root).resolve(), dflags)
        for part in parts[:-1]:
            nxt = os.open(part, dflags, dir_fd=dfd)
            os.close(dfd)
            dfd = nxt
        fd = os.open(parts[-1], fflags, dir_fd=dfd)
        try:
            before = os.fstat(fd)
            if not stat.S_ISREG(before.st_mode):
                raise ValueError('source is not a regular file')
            if before.st_size > MAX_SOURCE_BYTES:
                raise ValueError('source exceeds size cap')
            out = bytearray()
            while True:
                data = os.read(fd, min(65536, MAX_SOURCE_BYTES + 1 - len(out)))
                if not data:
                    break
                out.extend(data)
                if len(out) > MAX_SOURCE_BYTES:
                    raise ValueError('source exceeds size cap')
            after = os.fstat(fd)
            if (before.st_dev, before.st_ino, before.st_size,
                    before.st_mtime_ns, before.st_ctime_ns) != (
                    after.st_dev, after.st_ino, after.st_size,
                    after.st_mtime_ns, after.st_ctime_ns):
                raise ValueError('source changed during read')
            try:
                final_path = os.stat(parts[-1], dir_fd=dfd,
                                     follow_symlinks=False)
            except OSError as exc:
                raise ValueError('source pathname disappeared') from exc
            if (final_path.st_dev, final_path.st_ino) != (
                    before.st_dev, before.st_ino):
                raise ValueError('source pathname replaced during read')
            return bytes(out)
        finally:
            os.close(fd)
    except OSError as exc:
        raise ValueError('unsafe, missing or linked source path') from exc
    finally:
        if dfd is not None:
            os.close(dfd)


def collect(root):
    root = Path(root).resolve()
    raw = read_source_bytes(root, str(MANIFEST))
    source = json.loads(raw)
    records = {}
    for topic in source.get('topics', []):
        tid = topic['id']
        for s in topic.get('sources', []):
            path, expected = s['path'], s['sha256']
            if not SHA256.fullmatch(expected):
                raise ValueError('malformed historical source digest')
            current = digest(read_source_bytes(root, path))
            key = (path, expected, current)
            if key not in records:
                records[key] = {'path': path, 'historical_sha256': expected,
                                'observed_sha256': current, 'topic_ids': []}
            records[key]['topic_ids'].append(tid)
    drifts = []
    for row in records.values():
        if row['historical_sha256'] != row['observed_sha256']:
            row['topic_ids'] = sorted(set(row['topic_ids']))
            drifts.append(row)
    drifts.sort(key=lambda x: (x['path'], x['historical_sha256']))
    return {'manifest_path': str(MANIFEST), 'manifest_sha256': digest(raw),
            'drifts': drifts, 'topic_count_impacted':
            len({topic for row in drifts for topic in row['topic_ids']})}


def record(root):
    contents = collect(root)
    body = {'schema': 'rolf.continuity.source-review-packet/1',
            'case_id': CASE,
            'observed_utc': dt.datetime.now(dt.timezone.utc).isoformat(),
            'source_audit': contents,
            'historical_hashes_changed': False,
            'peer_ratification': False,
            'model_invoked': False,
            'permission_to_send': False,
            'next_action': (
                'An independent participant must examine the changed original, '
                'compare prior provenance and decide which claims, if any, '
                'to revalidate. No silent manifest hash refresh.')}
    body['packet_sha256'] = digest(canonical(body))
    return body


def verify(root, packet):
    if not isinstance(packet, dict):
        raise ValueError('invalid packet type')
    claimed = packet.get('packet_sha256')
    content = {k: v for k, v in packet.items() if k != 'packet_sha256'}
    if claimed != digest(canonical(content)):
        raise ValueError('handoff packet modified since creation')
    if content.get('case_id') != CASE:
        raise ValueError('unexpected handoff case')
    if content.get('schema') != 'rolf.continuity.source-review-packet/1':
        raise ValueError('invalid handoff schema')
    if (content.get('historical_hashes_changed') is not False
            or content.get('peer_ratification') is not False
            or content.get('model_invoked') is not False
            or content.get('permission_to_send') is not False):
        raise ValueError('packet makes unauthorized success claim')
    current = collect(root)
    if current != content['source_audit']:
        raise ValueError('source or source manifest changed after first process')
    return {
        'schema': 'rolf.continuity.independent-file-check/1',
        'case_id': CASE,
        'observed_utc': dt.datetime.now(dt.timezone.utc).isoformat(),
        'input_packet_sha256': claimed,
        'source_state': 'SOURCE_DRIFT_INDEPENDENTLY_REPRODUCED',
        'source_count': len(current['drifts']),
        'topics_affected': sorted({
            t for row in current['drifts'] for t in row['topic_ids']
        }),
        'source_audit': current,
        'legacy_manifest_updated': False,
        'peer_acknowledged': False,
        'chatgpt_activation_verified': False,
        'independent_actor': 'NEW_PYTHON_PROCESS_NOT_AN_INDEPENDENT_LLM',
        'safe_next_action': 'REVIEW_ORIGINALS_BEFORE_ANY_SOURCE_PROMOTION',
    }


def write_exclusive(path, data):
    """No overwrite or ambiguous retry of a possibly partial proof."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY |
                 getattr(os, 'O_NOFOLLOW', 0), 0o600)
    with os.fdopen(fd, 'wb') as f:
        f.write(json.dumps(data, indent=2, ensure_ascii=False,
                           sort_keys=True).encode('utf-8') + b'\n')
        f.flush()
        os.fsync(f.fileno())


def main():
    p = argparse.ArgumentParser()
    p.add_argument('phase', choices=('prepare','verify'))
    p.add_argument('--root', type=Path, required=True)
    p.add_argument('--packet', type=Path, required=True)
    p.add_argument('--output', type=Path)
    a = p.parse_args()
    if a.phase == 'prepare':
        if a.output is not None:
            p.error('--output is only for verification')
        value = record(a.root)
        write_exclusive(a.packet, value)
        print(json.dumps({'phase':'prepared', 'case_id': CASE,
                          'source_count':len(value['source_audit']['drifts']),
                          'packet_sha256': value['packet_sha256']}))
    else:
        if a.output is None:
            p.error('verify requires --output')
        value = verify(a.root, json.loads(a.packet.read_text(encoding='utf-8')))
        write_exclusive(a.output, value)
        print(json.dumps({'phase':'independent_file_check',
                          'result':value['source_state'],
                          'source_count':value['source_count'],
                          'topics':value['topics_affected']}))


if __name__ == '__main__':
    main()
