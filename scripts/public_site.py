"""Audit the public review distribution. Python standard library, read-only."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import zipfile
from html.parser import HTMLParser

REPO = 'GeoffMillerAZ/joes-arcade-review'
BUNDLES = {
    '03-quality-controls-demo': {'index.html', 'controls-option.json',
        'controls-option-review-mm.dxf', 'README.md', 'SHOPPING.md'},
    '01-joes-control-panel': {'index.html', 'panel-review-drawings.pdf',
        'panel-pdf-reconstruction.step', 'panel-pdf-reconstruction-inch.dxf',
        'panel-source-parameters.json', 'README.md', 'CAM-review.md'},
    '02-compatible-cabinet-proposal': {'index.html', 'cabinet-review-drawings.pdf',
        'editable-cabinet-proposal.step', 'proposal-sheet-1-inch.dxf',
        'proposal-sheet-2-inch.dxf', 'panel-parameters.json',
        'cabinet-parameters.json', 'README.md', 'CAM-review.md'},
}
PAYLOAD = {'index.html'} | {f'{b}.zip' for b in BUNDLES} | {
    f'{b}/{name}' for b, names in BUNDLES.items() for name in names}
SUPPORT = {'.nojekyll', 'README.md', 'Taskfile.yml', 'scripts/public_site.py', 'release.json'}
PRIVATE = re.compile(rb'/[U]sers/|/[V]olumes/|machine[-]photos|[.]codex/|[a-f0-9]{8}-(?:[a-f0-9]{4}-){3}[a-f0-9]{12}|[a-z0-9-]+[.]int\b|agent[_]session|rollout[_]summaries|evidence/root[-]review')

def require(condition, message):
    if not condition:
        raise ValueError(message)

class Links(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.downloads = set()
        self.feed(text)

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == 'a' and 'download' in attrs:
            self.downloads.add(attrs.get('href', ''))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def inventory(root):
    return {p.relative_to(root).as_posix() for p in root.rglob('*')
            if p.is_file() and '.git' not in p.relative_to(root).parts}

def audit(root, distribution=True):
    root = Path(root)
    files = inventory(root)
    expected = PAYLOAD | (SUPPORT if distribution else set())
    require(files == expected, f'Unexpected/missing publication paths: {files ^ expected}')
    require(not any(p.is_symlink() for p in root.rglob('*') if '.git' not in p.parts), 'Symlink refused')
    for name in sorted(files):
        blob = (root/name).read_bytes()
        require(not PRIVATE.search(blob), f'Private content in {name}')
        if name.endswith('.zip'):
            bundle = name[:-4]
            with zipfile.ZipFile(io.BytesIO(blob)) as archive:
                require(len(archive.namelist()) == len(set(archive.namelist())), 'Duplicate ZIP entries')
                require(set(archive.namelist()) == {f'{bundle}/{f}' for f in BUNDLES[bundle]}, name)
                for entry in archive.infolist():
                    require((entry.external_attr >> 16) & 0o170000 != 0o120000, 'ZIP symlink refused')
                    data = archive.read(entry)
                    require(not PRIVATE.search(data), f'Private ZIP content {entry.filename}')
                    require(data == (root/entry.filename).read_bytes(), f'Stale ZIP {entry.filename}')
        if name.endswith('.html'):
            # Self-contained runtime. Download links may be relative or data URLs.
            text = blob.decode()
            require(not re.search(r'<(?:script|link|img)[^>]+(?:src|href)=["\']https?://', text, re.I), name)
            downloads = Links(text).downloads
            wanted = ({f'{b}/index.html' for b in BUNDLES} | {f'{b}.zip' for b in BUNDLES}
                      if name == 'index.html' else {'', f'../{name.split("/")[0]}.zip'})
            require(wanted <= downloads, f'Missing exact offline downloads: {name}: {wanted - downloads}')
    if distribution:
        release = json.loads((root/'release.json').read_text())
        expected_hashes = {name: digest(root/name) for name in sorted(expected - {'release.json'})}
        require(release['sha256'] == expected_hashes, 'Release manifest mismatch')
    return {name: digest(root/name) for name in sorted(files)}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['check'])
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    print(json.dumps({'audited_files': len(audit(args.root)), 'result': 'pass'}))
