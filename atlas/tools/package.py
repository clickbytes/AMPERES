"""Build a deterministic, private offline handoff from only the reviewed Atlas files."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import zipfile
from html.parser import HTMLParser
from urllib.parse import urlsplit

ATLAS = Path(__file__).resolve().parents[1]
ROOT = ATLAS.parent
OUTPUT = ROOT / 'outputs/local/amperes-atlas.zip'
PREFIX = 'AMPERES-Atlas/'
BUILDERS = ['data/quinones/build.py', 'data/rest/build.py', 'data/build_replays.py', 'data/build_example.py']
APPLICATION = """
README.md INTEGRATIONS.md VERIFICATION.md index.html atlas.css startup.js icon.svg
.gitattributes review.html tools/report.cjs tools/report.css research.html tools/research_review.py tools/research.css
data/example-trace.js
coverage.js design-model.js design.js evidence.js explore.js geometry.js
glossary.js model.js navigation.js profiles.js replay.js rest.js
data/README.md data/evidence.js data/comparison.js data/replays.js data/.gitattributes
data/quinones/.gitattributes data/quinones/DatasetQuinonesFiltered.csv data/quinones/LICENSE
data/quinones/catalog.js data/quinones/xyz.json
data/rest/.gitattributes data/rest/LICENSE data/rest/README.md data/rest/sha256.json data/rest/curves.js
tests/browser.cjs tests/design.test.cjs tests/library.test.cjs tests/evidence.test.cjs tests/accessibility.cjs
tools/package.py tools/check_package.py tools/verify.py TRACE.md data/example-trace.csv trace.js trace-model.js tests/trace.test.cjs
""".split()
NOTES = """
docs/RESEARCH_HANDOFF.md
docs/ATLAS_RESEARCH_REVIEW.md HYPOTHESIS.md ROADMAP.md iterations/I-0059.md decisions/D-0009.md
docs/REFERENCE_CONDITIONS.csv experiments/R03/I-0004/RESULT.md experiments/R03/I-0004/REF-01/sources.md
experiments/R03/I-0009/RESULT.md experiments/R03/I-0012/RESULT.md experiments/R03/I-0021/RESULT.md
experiments/R03/I-0029/CATALOGUE_FOLLOWUP.md experiments/R03/I-0050/RESULT.md
questions/Q-0006.md questions/Q-0007.md tasks/T-0004.md tasks/T-0005.md claims/C-0007.md
sources/S-0222.md sources/S-0223.md experiments/R00/I-0001/primary-check.md
experiments/R01/I-0002/RESULT.md experiments/R02/I-0016/RESULT.md experiments/R02/I-0019/RESULT.md
experiments/R02/I-0043/RESULT.md experiments/R02/I-0058/PROTOCOL.md experiments/R03/I-0013/RESULT.md
experiments/R03/I-0023/RESULT.md experiments/R03/I-0026/RESULT.md experiments/R03/I-0038/RESULT.md
experiments/R03/I-0040/RESULT.md
STATUS.md submodules.lock.json data/reference.json docs/BENCHMARK.md docs/CANDIDATE_EVIDENCE.md
docs/TRACE_VALIDATION_DRAFT.md
docs/CANDIDATE_REVIEW.md docs/HYBRID_PRIOR_ART.md docs/DEPENDENCIES.md
docs/REFERENCE_METHOD_LEADS.md docs/REFERENCE_EVIDENCE_HANDOFF.md
docs/DHFL_SUPPLEMENT_LEAD.md docs/PHYSICS.md sources/S-0001.md
experiments/R02/I-0057/PROTOCOL.md experiments/R02/I-0057/RESULT.md
experiments/R02/I-0057/runs/primary.stdout experiments/R02/I-0057/runs/primary.stderr experiments/R02/I-0057/runs/exit.json
""".split()
START = """AMPERES Atlas · Local research copy

Extract the entire archive, then open atlas/index.html in Chrome or Edge.
The browser works offline. Start with Guide for a quick tour.
Read atlas/README.md for the model assumptions, limitations and tests.
Open atlas/review.html for the printable comparison of the four research directions.
Open atlas/research.html for the full review and recommendations.
Read docs/RESEARCH_HANDOFF.md for the documentation index, test scope and next decisions.

The full repository is not included. Research notes refer to other project
records and external publications. All direct in-app local links and source
datasets ship with the application. This is a private working copy.
The reference benchmark is still open. No design is validated here.

Data credits
Kichev et al., Materials 16, 6687 (2023), doi:10.3390/ma16206687.
Source, transformed data and GPL v3 license in atlas/data/quinones.
Voicila, Enache, Vilciu and Seritan, IEEE DataPort (2026), doi:10.21227/651q-8v82.
Original CSVs, transformed data, attribution and CC BY 4.0 in atlas/data/rest.
See atlas/data/README.md for changes and project-derived material.
"""


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.files = set()
        self.anchors = set()
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrib = dict(attrs)
        if 'id' in attrib:
            if attrib['id'] in self.ids:
                raise ValueError(f"Duplicate element ID {attrib['id']}")
            self.ids.add(attrib['id'])
        for key in ('href','src'):
            if key not in attrib:
                continue
            url = urlsplit(attrib[key])
            if url.scheme == 'https' and tag == 'a':
                continue
            if url.scheme or url.netloc:
                raise ValueError(f'Unexpected runtime dependency {attrib[key]}')
            if url.path:
                self.files.add((ATLAS / url.path).resolve().relative_to(ROOT).as_posix())
            elif url.fragment:
                self.anchors.add(url.fragment)


def records():
    subprocess.run([sys.executable, '-X', 'utf8', ATLAS / 'tools/research_review.py', '--check'], check=True)
    subprocess.run(['node', ATLAS / 'tools/report.cjs', '--check'], check=True)
    for builder in BUILDERS:
        subprocess.run([sys.executable, '-X', 'utf8', str(ATLAS / builder), '--check'], check=True)
    names = list(NOTES)
    for n in (54, 55, 56):
        names.extend(f'experiments/R03/I-{n:04d}/{leaf}' for leaf in
                     ('PROTOCOL.md', 'RESULT.md', 'runs/primary.stdout'))
    names.extend('atlas/'+f for f in APPLICATION + BUILDERS)
    for filename in json.loads((ATLAS / 'data/rest/sha256.json').read_text()):
        if filename == 'LICENSE':
            continue
        if not re.fullmatch(r'ocv_relaxation_24h__24h_(charge|discharge)_[a-z]+\.csv', filename):
            raise ValueError('Unexpected rest file')
        names.append('atlas/data/rest/'+filename)
    files = {'START.txt': START.encode()}
    for name in sorted(names):
        source = ROOT / name
        if source.resolve() != source or name in files:
            raise ValueError(f'Review package path: {name}')
        files[name] = source.read_bytes()
    for page in ['atlas/index.html', 'atlas/review.html', 'atlas/research.html']:
        links = Links()
        links.feed(files[page].decode())
        if not (links.files <= files.keys() and links.anchors <= links.ids):
            raise ValueError((links.files - files.keys(), links.anchors - links.ids))
    files['SHA256SUMS.txt'] = ''.join(hashlib.sha256(data).hexdigest()+'  '+name+'\n'
                                      for name, data in files.items()).encode()
    return files


def verify(archive, files):
    with zipfile.ZipFile(archive) as z:
        if z.namelist() != [PREFIX+name for name in files]:
            raise ValueError('Archive file list mismatch')
        for name, data in files.items():
            if z.read(PREFIX+name) != data:
                raise ValueError(f'Archive bytes differ for {name}')


def build():
    files = records()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    temp = OUTPUT.with_suffix('.partial')
    with zipfile.ZipFile(temp,'w') as archive:
        for name, data in files.items():
            info = zipfile.ZipInfo(PREFIX+name, date_time=(2026,12,12,0,0,0))
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    verify(temp, files)
    temp.replace(OUTPUT)
    print(f'{len(files)} verified files in {OUTPUT}')
    print('SHA-256', hashlib.sha256(OUTPUT.read_bytes()).hexdigest())


if __name__ == '__main__':
    build()
