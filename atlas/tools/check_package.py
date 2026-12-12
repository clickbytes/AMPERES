"""Independently exercise the shipped app after extracting it to an empty staging directory."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

from package import OUTPUT, PREFIX, ROOT, BUILDERS, records, verify


def check():
    verify(OUTPUT, records())
    with tempfile.TemporaryDirectory(prefix='atlas-review-', dir=OUTPUT.parent) as temp:
        # Only extract after validating every member against the source allowlist.
        with zipfile.ZipFile(OUTPUT) as archive:
            archive.extractall(temp)
        copy = Path(temp) / PREFIX
        for line in (copy / 'SHA256SUMS.txt').read_text().splitlines():
            sha, name = line.split('  ',1)
            if hashlib.sha256((copy / name).read_bytes()).hexdigest() != sha:
                raise ValueError(f'Checksum failed for {name}')
        env = dict(os.environ, ATLAS_CHECK_DIR=str(copy / 'atlas'))
        subprocess.run(['node', 'atlas/tests/browser.cjs'], cwd=ROOT, env=env, check=True)
        subprocess.run(['node', 'atlas/tools/report.cjs', '--check'], cwd=copy, check=True)
        subprocess.run([sys.executable, '-X', 'utf8', 'atlas/tools/research_review.py', '--check'], cwd=copy, check=True)
        for builder in BUILDERS:
            subprocess.run([sys.executable,'-X','utf8','atlas/'+builder,'--check'],cwd=copy,check=True)
    print('Extracted copy verified against its manifest, app behavior and bundled sources.')


if __name__ == '__main__':
    check()
