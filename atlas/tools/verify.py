"""One command for the source checks, optional browser checks and private handoff."""
import argparse
import csv
import io
from hashlib import sha256
import os
import subprocess
import sys

from package import ATLAS, ROOT, OUTPUT, APPLICATION, BUILDERS, build, records


def run(*args, browser=None):
    env = os.environ.copy()
    if browser:
        env['ATLAS_BROWSER'] = browser
    print('>', *args, flush=True)
    subprocess.run(args, cwd=ROOT, env=env, check=True)


def check_docs(files):
    """Check links in Atlas-authored guides, without crawling unrelated project notes."""
    import re
    from urllib.parse import urlsplit, unquote
    local = 0
    for name, data in files.items():
        if not ((name.startswith('atlas/') and name.endswith('.md')) or name == 'docs/RESEARCH_HANDOFF.md'):
            continue
        for href in re.findall(r'\]\(([^)]+)\)', data.decode()):
            link = urlsplit(href)
            if link.scheme == 'https' or link.hostname == '127.0.0.1':
                continue
            if link.scheme:
                raise ValueError(f'Unsupported link in {name}: {href}')
            dest = (ROOT / name).parent / unquote(link.path)
            path = dest.resolve().relative_to(ROOT).as_posix()
            if dest.is_dir() and any(k.startswith(path + '/') for k in files):
                local += 1
                continue
            if not dest.is_file():
                raise ValueError(f'Broken local documentation link in {name}: {href}')
            if path not in files:
                raise ValueError(f'Documentation target absent from working copy: {href}')
            local += 1
    print(f'Checked {local} local documentation references.')


def verify_sources():
    files = records()
    check_docs(files)
    rows = list(csv.DictReader(io.StringIO(files['docs/REFERENCE_CONDITIONS.csv'].decode('utf-8-sig'))))
    if not rows or len(set(r['record'] for r in rows)) != len(rows):
        raise ValueError('Missing or duplicate reference record')
    groups = {r['evidence_group'] for r in rows if r['disposition'] != 'duplicate'}
    for r in rows:
        if None in r or not all(r.values()) or r['project_locator'] not in files:
            raise ValueError(f'Check reference fields or missing source for {r["record"]}')
        if r['evidence_group'] not in groups:
            raise ValueError('Missing primary source group for ' + r['record'])
    print(f'Checked {len(rows)} reference inventory rows and their source paths.')
    scripts = sorted(p for p in APPLICATION if p.endswith(('.js', '.cjs')))
    for name in scripts:
        subprocess.run(['node', '--check', ATLAS / name], check=True)
    print(f'Parsed {len(scripts)} JavaScript files.')
    tests = sorted(str(f.relative_to(ROOT)) for f in (ATLAS / 'tests').glob('*.test.cjs'))
    if not tests:
        raise ValueError('No Node tests found')
    run('node', '--test', *tests)
    for name in BUILDERS:
        if not (ATLAS / name).is_file():
            raise ValueError(f'Builder missing: {name}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--browser', choices=['chrome','msedge','both'], help='Run offline UI and accessibility checks')
    parser.add_argument('--package', action='store_true', help='Build and verify two reproducible ZIPs, then check a clean extraction')
    args = parser.parse_args()
    if args.package and not args.browser:
        parser.error('Choose an installed --browser for extracted-package checks.')
    print('Python', sys.version.split()[0], 'Node', subprocess.check_output(['node', '--version'], text=True).strip(), flush=True)
    verify_sources()
    if args.browser:
        browsers = ['chrome','msedge'] if args.browser == 'both' else [args.browser]
        for browser in browsers:
            print('Testing', browser, flush=True)
            run('node', 'atlas/tests/browser.cjs', browser=browser)
            run('node', 'atlas/tests/accessibility.cjs', browser=browser)
        if args.package:
            build()
            first = sha256(OUTPUT.read_bytes()).digest()
            build()
            if first != sha256(OUTPUT.read_bytes()).digest():
                raise ValueError('Archive changed between identical builds')
            for browser in browsers:
                run(sys.executable, '-X', 'utf8', 'atlas/tools/check_package.py', browser=browser)
    print('All requested software checks passed.')
