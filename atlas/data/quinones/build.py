"""Rebuild or verify the local Atlas view of the Kichev et al. dataset."""
import argparse
from collections import Counter
import csv
import hashlib
import io
import json
import math
import re
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = {
    'xyz.json': '71f4eedbd13fc9ff0060eb2bdb17530bb5d19960864f0c40fd873aee3fb7aeaa',
    'DatasetQuinonesFiltered.csv': '05c00a40c746a973be8dc47541f589fc2d97ff7804ef57e27675dcda3bc7fda0',
    'LICENSE': '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986',
}
FIELDS = [
    ('MW', 'Molecular mass', 'Da'),
    ('deltaE_V', 'Redox potential', 'V'),
    ('nAtom', 'Atoms', 'count'),
    ('nHeavyAtom', 'Heavy atoms', 'count'),
    ('nC', 'Carbon atoms', 'count'),
    ('nH', 'Hydrogen atoms', 'count'),
    ('nN', 'Nitrogen atoms', 'count'),
    ('naAromAtom', 'Aromatic atoms', 'count'),
    ('nAromBond', 'Aromatic bonds', 'count'),
    ('nBonds', 'Bonds excluding H', 'count'),
    ('nBonds2', 'Bonds including H', 'count'),
    ('nBondsS', 'Single bonds', 'count'),
    ('nBondsD', 'Double bonds', 'count'),
    ('nRing', 'Rings', 'count'),
    ('nRotBt', 'Rotatable bonds', 'count'),
    ('RotBtFrac', 'Rotatable bond fraction', 'ratio'),
    ('nHBAcc_Lipinski', 'Lipinski H-bond acceptors', 'count'),
    ('topoRadius', 'Graph radius', 'bonds'),
    ('topoDiameter', 'Graph diameter', 'bonds'),
    ('Kier1', 'Kier shape index 1', 'index'),
    ('Kier2', 'Kier shape index 2', 'index'),
    ('Kier3', 'Kier shape index 3', 'index'),
]


def checked(name):
    data = (HERE / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != FILES[name]:
        raise ValueError(f'Unexpected bytes in {name}. Review the revision before importing.')
    return data.decode('utf-8')


def extract(text):
    reader = csv.DictReader(io.StringIO(text))
    if len(set(reader.fieldnames)) != len(reader.fieldnames):
        raise ValueError('Duplicate column names')
    names = set()
    points = []
    for row in reader:
        name = row['Name']
        if not re.fullmatch(r'[0-9]+_b3lyp(?:_prop)?(?:_[0-9]+)?', name) or name in names:
            raise ValueError(f'Unexpected or duplicate name {name}')
        names.add(name)
        values = []
        for key, _, unit in FIELDS:
            value = float(row[key])
            if not math.isfinite(value):
                raise ValueError(f'Non-finite {key} in {name}')
            if unit in ('count', 'bonds') and (value < 0 or not value.is_integer()):
                raise ValueError(f'Invalid count {key} in {name}')
            values.append(int(value) if value.is_integer() else value)
        points.append([name, *values])
    if len(points) != 494:
        raise ValueError('Expected all 494 source rows')
    return {'fields': FIELDS, 'points': points}


def import_xyz(archive):
    """Repack only original XYZ text, with the original relative paths as keys."""
    with zipfile.ZipFile(archive) as upstream:
        files = {f.split('/molecule_geometries/')[1]: upstream.read(f).decode('ascii')
                 for f in upstream.namelist() if f.endswith('.xyz')}
    data = (json.dumps(files, indent=1, sort_keys=True) + '\n').encode()
    if hashlib.sha256(data).hexdigest() != FILES['xyz.json']:
        raise ValueError('Geometry archive contents differ from the pinned revision')
    (HERE / 'xyz.json').write_bytes(data)


def parse_xyz(text):
    length, _, *lines = text.splitlines()
    atoms = []
    for line in lines:
        if not line.strip():
            continue
        atom, x, y, z = line.split()
        coords = [float(x), float(y), float(z)]
        if atom not in ('C', 'H', 'N', 'O', 'S', 'Li') or not all(map(math.isfinite, coords)):
            raise ValueError('Invalid XYZ atom')
        atoms.append([atom, *coords])
    if len(atoms) != int(length):
        raise ValueError('XYZ atom count mismatch')
    return atoms


def pair_geometries(catalog):
    originals = json.loads(checked('xyz.json'))
    reduced = {}
    for path in originals:
        if path.startswith('Li_reduced_molecules_geom/'):
            key = Path(path).stem.replace('_Li', '').removeprefix('Li_')
            if key in reduced:
                raise ValueError(f'Ambiguous geometry for {key}')
            reduced[key] = path
    result = {}
    for name, *values in catalog['points']:
        before = 'reducible_molecules_geom/' + name + '.xyz'
        after = reduced.pop(name)
        first, second = [parse_xyz(originals[path]) for path in (before, after)]
        counts = Counter(a[0] for a in first)
        if counts != Counter(a[0] for a in second if a[0] != 'Li'):
            raise ValueError(f'Inconsistent non-lithium composition for {name}')
        props = dict(zip((key for key, _, _ in FIELDS), values))
        discrepancy = len(first) != props['nAtom'] or any(counts[a] != props['n' + a] for a in 'CHN')
        if discrepancy != (name == '68487052_b3lyp'):
            raise ValueError(f'Unexpected CSV/XYZ comparison for {name}')
        result[name] = dict(start=first, reduced=second, file=after, mismatch=discrepancy)
    if set(reduced) != {'10688_b3lyp'}:
        raise ValueError('Unexpected unmatched XYZ inventory')
    return result


def build():
    checked('LICENSE')
    text = checked('DatasetQuinonesFiltered.csv')
    catalog = extract(text)
    catalog['geometry'] = pair_geometries(catalog)
    content = json.dumps(catalog, allow_nan=False, separators=(',', ':'))
    header, *rows = csv.reader(io.StringIO(text))
    by_id = {row[0]: row for row in rows}
    for name, *values in json.loads(content)['points']:
        if values != [float(by_id[name][header.index(key)]) for key, _, _ in FIELDS]:
            raise ValueError(f'Round trip failed for {name}')
    return ('// Generated 2026-12-12 from Kichev et al., DOI 10.3390/ma16206687.\n'
            '// Modified selection and JSON encoding by AMPERES. GPL-3.0, see LICENSE and build.py.\n'
            'window.QUINONES=' + content + ';\n').encode()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--import-xyz', type=Path, help='Recreate xyz.json from upstream ZIP')
    target = HERE / 'catalog.js'
    args = parser.parse_args()
    if args.import_xyz:
        import_xyz(args.import_xyz)
    expected = build()
    if args.check:
        if target.read_bytes() != expected:
            raise SystemExit('Stale catalog.js. Run build.py and review the diff.')
    else:
        target.write_bytes(expected)
    print(f'Verified 494 source records × {len(FIELDS)} fields, license and data hashes.')
