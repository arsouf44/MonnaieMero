"""Validation hors connexion des fiches, liens locaux et photographies."""
import json,hashlib,re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
inventory=json.loads((root/'inventaire.json').read_text(encoding='utf8'))
assert len(inventory)==375
assert len({r['id'] for r in inventory})==375
assert sum(r['n'] is not None for r in inventory)==364
for r in inventory:
 folder=root/r['path'];assert (folder/'README.md').is_file();assert (folder/'fiche.json').is_file()
 assert all((root/f).is_file() for f in r.get('gravures',[])+r['photographic_specimens'])
for path in root.rglob('README.md'):
 for url in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',path.read_text(encoding='utf8')):
  if url.startswith(('https://','http://','#')):continue
  target=url.split('#')[0]
  assert (path.parent/target).exists(),(path,url)
photos=json.loads((root/'sources/empreintes_photographies.json').read_text(encoding='utf8'))
assert len(photos)==169
for r in photos:
 p=root/r['path'];assert p.stat().st_size==r['bytes']<=1000000;assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
print(f'OK : {len(inventory)} fiches, {len(photos)} photos ; références, liens et empreintes vérifiés.')
