"""Embed the synthetic example for browsers that restrict file URL data requests."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true')
args = parser.parse_args()
source = Path(__file__).with_name('example-trace.csv')
target = source.with_suffix('.js')
raw = source.read_bytes().decode('utf-8')
output = ('// Generated from example-trace.csv by build_example.py\n'
          'window.TRACE_EXAMPLE = ' + json.dumps(raw) + ';\n').encode()
if args.check:
    if output != target.read_bytes():
        raise ValueError('Run python atlas/data/build_example.py to refresh the synthetic example')
    print('Verified the embedded synthetic example.')
else:
    target.write_bytes(output)
