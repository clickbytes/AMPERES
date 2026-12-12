"""Transcribe published project forecasts. Does not fit models or access NASA files."""
import argparse
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
# Model order is the vector order used by each archived capture.
RUNS = [
    ('I-0054', 1, '6cc943f8e23430d44ae44a622b609a216aec75d4a1d194211f4d1d2c840076ae',
     ['Use RW17 time', 'Scale RW17 by charge', 'Fixed voltage map'], None),
    ('I-0055', 6, 'a4a5b2b56251edf23f4c588cd48cb59ead040ebdef00361d0aa7de8dfd21221c',
     ['Use first time', 'Scale first by charge', 'Fixed voltage map', 'Use RW17 time'], True),
    ('I-0056', 7, 'bdcabf61b36dc9f4fa4d2103a4ac8f8c6d3f1a34a166cc4ceb4245416e58208f',
     ['Refit voltage map', 'Fixed voltage map', 'Use previous time', 'Scale previous by charge'], False),
]


def read_run(run, cycle, sha, models, verdict):
    directory = PROJECT / 'experiments' / 'R03' / run
    raw = (directory / 'runs/primary.stdout').read_bytes()
    if hashlib.sha256(raw).hexdigest() != sha:
        raise ValueError(f'Unexpected log version for {run}')
    lines = [json.loads(line) for line in raw.decode().splitlines() if line.startswith('{')]
    totals, = [r for r in lines if r.get('stage') == 'aggregate']
    if totals.get('prediction_pass') is not verdict:
        raise ValueError('Unexpected trial verdict')
    cells = []
    for name in ['RW18', 'RW19', 'RW20']:
        forecast, = [r for r in lines if r.get('cell') == name and 'forecasts_s' in r]
        trial, = [r for r in lines if r.get('cell') == name and 'observed_s' in r]
        if cycle > 1 and (lines.index(forecast) >= lines.index(trial) or not trial['power_valid']):
            raise ValueError('Out-of-order forecast or invalid power')
        values = forecast['forecasts_s']
        if len(values) != len(models):
            raise ValueError('Unexpected model count')
        for value, error in zip(values, trial['signed_errors_s'], strict=True):
            if not math.isclose(value - trial['observed_s'], error, abs_tol=1e-8):
                raise ValueError('Incorrect sign or units')
        cells.append(dict(name=name, observed=trial['observed_s'], predicted=values))
    means = totals.get('mae_s', totals.get('mean_absolute_errors_s'))
    if len(means) != len(models):
        raise ValueError('Invalid summary')
    for i, target in enumerate(means):
        mean = sum(abs(c['predicted'][i] - c['observed']) for c in cells) / len(cells)
        if not math.isclose(mean, target, abs_tol=1e-8):
            raise ValueError('Summary does not match individual cells')
    return dict(id=run, cycle=cycle, forecastTestPassed=verdict, models=models,
                cells=cells, meanAbsoluteError=means)


def read_splits():
    # Git may check out Markdown with CRLF. Normalize that presentation layer only.
    raw = (PROJECT / 'experiments/R02/I-0057/RESULT.md').read_bytes().replace(b'\r\n', b'\n')
    if hashlib.sha256(raw).hexdigest() != '1d4458f0b6fb20c9bcfc0ef7184a5e7aedef3ae8a1b2d8a933058b6a3f96c00c':
        raise ValueError('Review changes to the synthetic duty table')
    table = []
    for line in raw.decode().splitlines():
        if line.startswith(('| 0', '| 1')):
            fraction, *values = map(float, line.strip('|').split('|'))
            if len(values) != 4 or any(not 0 < v < 1 for v in values):
                raise ValueError('Invalid synthetic duty vector')
            table.append(dict(fraction=fraction, values=values))
    if [r['fraction'] for r in table] != [0, .25, .50, .75, 1]:
        raise ValueError('Missing split')
    # Rounded values are for display. Only the original classifications distinguish
    # failure in some scenarios from failure even at the favorable end of the range.
    runs = PROJECT / 'experiments/R02/I-0057/runs'
    capture = (runs / 'primary.stdout').read_bytes()
    if hashlib.sha256(capture).hexdigest() != 'c606266d34f668f7e399c5ce356bbcd6b6700cc48f69bc06541a98cf321366f8':
        raise ValueError('Unexpected I-0057 log version')
    if json.loads((runs / 'exit.json').read_bytes())['exit'] != 0 or (runs / 'primary.stderr').read_bytes():
        raise ValueError('Review I-0057 execution status')
    header, *records, summary = [json.loads(line) for line in capture.splitlines()]
    target = header['target']
    if target != .41 or not all(summary['predictions'].values()):
        raise ValueError('Unexpected I-0057 assessment')
    for row, record in zip(table, records, strict=True):
        if row['fraction'] != record['fraction']:
            raise ValueError('Split order differs from the capture')
        row['decisions'] = []
        for key, value in zip(['small', 'larger', 'joint', 'box'], row['values'], strict=True):
            low, high = record['independent_box' if key == 'box' else key]
            decision = record['decisions'][key]
            if not (low <= high and low - 5e-7 <= value <= high + 5e-7):
                raise ValueError('Published value differs from bracket at six decimals')
            if decision not in {'robust', 'conditionally_feasible', 'infeasible', 'unresolved'}:
                raise ValueError('Unrecognized I-0057 classification')
            if (decision == 'robust') != (low >= target) or (
                    decision in {'conditionally_feasible', 'infeasible'} and high >= target):
                raise ValueError('Decision inconsistent with adverse bracket')
            row['decisions'].append(decision)
    return dict(target=target, table=table)


def build():
    runs = [read_run(*spec) for spec in RUNS]
    payload = json.dumps(runs, indent=2, allow_nan=False)
    split = json.dumps(read_splits(), indent=2, allow_nan=False)
    return ('// Generated from AMPERES records by build_replays.py\nwindow.REPLAYS='
            + payload + ';\nwindow.SPLITS=' + split + ';\n').encode()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    out = HERE / 'replays.js'
    data = build()
    if parser.parse_args().check:
        if out.read_bytes() != data:
            raise SystemExit('Rebuild replays.js from the archive and inspect the change.')
    else:
        out.write_bytes(data)
    print('Checked three forecast captures and 20 archived synthetic brackets and decisions.')
