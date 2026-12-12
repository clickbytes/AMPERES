"""Render the review Markdown text without running models or fetching data."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import posixpath
import re

ATLAS = Path(__file__).resolve().parents[1]
SOURCE = ATLAS.parent / 'docs/ATLAS_RESEARCH_REVIEW.md'
OUTPUT = ATLAS / 'research.html'
CSS = Path(__file__).with_name('research.css')


def fingerprint():
    digest = sha256()
    for path in (SOURCE, CSS, Path(__file__)):
        digest.update(path.read_text(encoding='utf-8').encode() + b'\x00')
    return digest.hexdigest()


def render():
    from markdown_it import MarkdownIt

    md = MarkdownIt('commonmark', {'html': False}).enable('table')
    body = md.render(SOURCE.read_text(encoding='utf-8'))

    def relocate(match):
        url = match[1]
        if url.startswith(('https://', '#')):
            return match[0]
        dest = posixpath.normpath(posixpath.join('../docs', url))
        return f'href="{dest}"'

    body = re.sub(r'href="([^"]+)"', relocate, body)
    heads = re.findall(r'<h2>(.*?)</h2>', body)
    nav = []
    for i, heading in enumerate(heads, 1):
        anchor = f'part-{i}'
        nav.append(f'<a href="#{anchor}">{heading}</a>')
        body = body.replace(f'<h2>{heading}</h2>', f'<h2 id="{anchor}">{heading}</h2>', 1)
    body = body.replace('<h2 id="part-1">', '<nav aria-label="Contents">' + ''.join(nav) + '</nav><h2 id="part-1">')
    for n, title in enumerate(['Findings', 'Reference controls', 'Hybrid', 'Model checks', 'Work order'], 1):
        body = body.replace('<table>', f'<div class="scroll" tabindex="0" role="region" aria-label="{title}"><table data-index="{n}">', 1)
    if body.count('<table') != 5 or len(heads) != 6:
        raise ValueError('Review section labels and table count')
    body = body.replace('</table>', '</table></div>')
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Research decisions · AMPERES Atlas</title>
<style>{CSS.read_text(encoding="utf-8")}</style></head>
<body><main id="top">
<header><a href="index.html">AMPERES / Atlas</a><a href="review.html">Four research paths →</a></header>
{body}
<footer><a href="#top">Back to top ↑</a><a href="../docs/ATLAS_RESEARCH_REVIEW.md">Markdown source</a></footer>
</main></body></html>
"""


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.check:
        marker, page = OUTPUT.read_text(encoding='utf-8').split('\n', 1)
    else:
        page = render()
    stamp = f'<!-- Sources {fingerprint()} · Page {sha256(page.encode()).hexdigest()} -->'
    if args.check:
        if stamp != marker:
            raise ValueError('Regenerate with python atlas/tools/research_review.py')
        print('Verified review source and page fingerprints.')
    else:
        OUTPUT.write_bytes((stamp + '\n' + page).encode())
