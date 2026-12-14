import json, re
from pathlib import Path
root = Path(__file__).resolve().parents[1]
skill = root / 'skills' / 'promptlikeabstrd'
s = (skill / 'SKILL.md').read_text()
assert s.startswith('---\n')
front, body = s.split('---\n', 2)[1:]
name = re.search(r'^name: (.+)$', front, re.M).group(1)
assert name == skill.name and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) and len(name) <= 64
assert 0 < len(re.search(r'^description: (.+)$', front, re.M).group(1)) <= 1024
assert 'license: MIT' in front and 'version: "0.1.0"' in front
assert 'allowed-tools:' not in front
assert len(body.splitlines()) < 500
assert {p.name for p in skill.iterdir()} == {'SKILL.md', 'LICENSE'}
assert (root/'LICENSE').read_bytes() == (skill/'LICENSE').read_bytes()
cases = json.loads((root/'tests/cases.json').read_text())
assert len(cases) == len({c['id'] for c in cases}) == 12
for c in cases:
    assert c['mode'] in {'quick','expert','deep','audit'}
    assert c['input'] and c['must'] and c['must_not']
print('PASS: structure, metadata, license consistency, runtime file allowlist, 12 fixture records. No model evaluation performed.')
