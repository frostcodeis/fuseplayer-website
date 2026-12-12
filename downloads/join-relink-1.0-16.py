import hashlib,json
from pathlib import Path
r=Path(__file__).resolve().parent
m=json.loads((r/'relink-parts-1.0-16.json').read_text())
b=b''
for p in m['parts']:
    d=(r/p['file']).read_bytes()
    assert hashlib.sha256(d).hexdigest()==p['sha256'], p['file']
    b+=d
assert hashlib.sha256(b).hexdigest()==m['sha256']
with (r/m['archive']).open('xb') as f: f.write(b)
print('Verified',m['archive'])
