import hashlib
import json
import re
from pathlib import Path

rows = json.loads(Path('catalog.json').read_text(encoding='utf8'))
assert len({r['url'] for r in rows}) == len(rows) == 15
assert sum(r['count'] for r in rows) == 82
readme = Path("README.md").read_text(encoding='utf8')
for r in rows:
    assert r['url'] in readme and r['ci'] in readme
    assert r['url'].startswith('https://github.com/Karanaldo-07/')
    assert r['qa'] >= 20 and len(r['sha']) == 40
    image = Path('screens') / r['name'] / 'dashboard.png'
    assert hashlib.sha256(image.read_bytes()).hexdigest() == r['image']
for doc in Path('.').glob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)', doc.read_text(encoding='utf8')):
        if not link.startswith(('https://', '#')):
            assert Path(link).exists(), (doc, link)
print('Verified project identities, screenshot digests and local links.')
