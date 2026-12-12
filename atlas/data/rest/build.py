"""Build a static, traceable display dataset from the original CSV mirror."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Values are transcribed metadata from the versioned source README.
CELLS = [
    ('APR', 'Lithium Werks', 'LiFePO4', '18650', 1100, 3.3),
    ('BSE', 'BSE', 'LiFePO4', '18650', 1500, 3.2),
    ('SG', 'Samsung', 'NMC', '18650', 2500, 3.6),
    ('LG', 'LG', 'LiCoO2', '18650', 1500, 3.65),
    ('OEM', 'Shenzhen', 'LiCoO2', '18650', 1200, 3.7),
    ('LI', 'Liter Energy', 'LiPo', '10450', 2500, 3.7),
    ('AR', 'ARTS Energy', 'NiCd', 'AA', 800, 1.2),
    ('AU', 'Auchan', 'NiMH', 'AA', 1500, 1.2),
]
PINS = json.loads((HERE / 'sha256.json').read_text())


def verified(name):
    raw = (HERE / name).read_bytes()
    if hashlib.sha256(raw).hexdigest() != PINS[name]:
        raise ValueError(f'Unexpected file version for {name}')
    return raw.decode('utf-8-sig')


def extract(index, code, direction):
    name = f'ocv_relaxation_24h__24h_{direction}_{code.lower()}.csv'
    header, *rows = csv.reader(io.StringIO(verified(name)))
    levels = {1: [20, 40, 50, 60, 80], 2: [50, 60]}.get(index, [])
    levels = levels + [100] if direction == 'charge' else [0] + levels
    columns = [f'BATT_{index:03d}_OCV_V_{level:02d}-SOC' for level in levels]
    if header != ['Timestamp [h]', *columns] or len(rows) != 1441:
        raise ValueError(f'Unexpected layout: {name}, {header}, {len(rows)}')
    series = []
    for minute, row in enumerate(rows):
        if len(row) != len(header) or not abs(float(row[0])*60 - minute) < 1e-6:
            raise ValueError(f'Time or column mismatch at {name}, minute {minute}')
    for col, level in enumerate(levels, 1):
        readings = [float(row[col]) for row in rows]
        if not all(map(math.isfinite, readings)):
            raise ValueError(f'Non-finite voltage in {name}')
        series.append(dict(target=level, source=name, column=header[col], volts=readings))
    return series


def generate():
    verified('LICENSE')
    cells = []
    for index, (code, maker, chemistry, size, capacity, voltage) in enumerate(CELLS, 1):
        cells.append(dict(id=f'BATT_{index:03d}', code=code, maker=maker, chemistry=chemistry,
                          format=size, capacity=capacity, nominal=voltage,
                          charge=extract(index, code, 'charge'), discharge=extract(index, code, 'discharge')))
    traces = [t for cell in cells for k in ('charge', 'discharge') for t in cell[k]]
    if len(traces) != 30 or len({(t['source'],t['column']) for t in traces}) != 30:
        raise ValueError('Unexpected series count or duplicate trace')
    content = json.dumps(cells, separators=(',', ':'), allow_nan=False)
    return ('// Derived from Voicila et al., DOI 10.21227/651q-8v82. CC BY 4.0, see LICENSE.\n'
            '// Changes by AMPERES on 2026-12-12: numeric arrays and minute indexes.\n'
            'window.REST_DATA=' + content + ';\n').encode()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    file = HERE / 'curves.js'
    data = generate()
    if parser.parse_args().check:
        if data != file.read_bytes():
            raise SystemExit('Regenerate curves.js and inspect the change.')
    else:
        file.write_bytes(data)
    print('Verified 16 CSV files, 30 time series and 43,230 readings.')
