"""Verify and reproduce the selected state source packet with external I/O blocked."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import socket
import ssl
import subprocess
import sys
import unittest
import unittest.mock
import urllib.request


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--package', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    root = args.package.resolve()
    manifest = json.loads((root / 'checksums.json').read_text())
    for name, expected in manifest.items():
        if Path(name).is_absolute() or '..' in Path(name).parts:
            raise ValueError('Unsafe packet member')
        body = (root / name).read_bytes()
        if {'bytes': len(body), 'sha256': hashlib.sha256(body).hexdigest()} != expected:
            raise ValueError('Changed packet member: ' + name)
    attempts = []

    def forbidden(*unused_args, **unused_kwargs):
        attempts.append('external operation')
        raise AssertionError('The selected-source replay cannot use external operations')

    for name in ('create_connection', 'getaddrinfo', 'gethostbyname', 'gethostbyaddr'):
        setattr(socket, name, forbidden)
    socket.socket.connect = socket.socket.connect_ex = forbidden
    subprocess.Popen = forbidden
    urllib.request.urlopen = forbidden
    for name in ('system', 'posix_spawn', 'posix_spawnp', 'fork', 'spawnv', 'spawnve', 'spawnvp', 'spawnvpe'):
        if hasattr(os, name):
            setattr(os, name, forbidden)
    sys.path.insert(0, str(root / 'code'))
    sys.path.insert(0, str(root / 'code/tests'))
    from scripts.build_state_demographic_sources import build
    suite = unittest.defaultTestLoader.loadTestsFromName('test_state_demographic_participation')
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    if not result.wasSuccessful() or result.testsRun != 4:
        raise ValueError('Focused selected-source tests failed or were not collected')
    build(root / 'inputs', args.output)
    names = {path.name for path in (root / 'results').iterdir()}
    if names != {path.name for path in args.output.iterdir()}:
        raise ValueError('Incomplete selected-source output inventory')
    for name in names:
        if (root / 'results' / name).read_bytes() != (args.output / name).read_bytes():
            raise ValueError('Reproduction differs: ' + name)
    if attempts:
        raise ValueError('Unexpected external replay operations')
    print(json.dumps(dict(passed=True, tests=result.testsRun, complete_outputs=len(names),
                          external_operations=0)))


if __name__ == '__main__':
    main()
