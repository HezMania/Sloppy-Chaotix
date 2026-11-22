import sys,json
from pathlib import Path
sys.path.insert(0,'tools');from export_sonic_sprites import png
s=json.loads(Path('exports/Amazing Arena/sprites.json').read_text());f=s['banks']['2'][62];rgba=bytes(c for v in bytes.fromhex(f['pixels']) for c in (*s['palette'][v],255 if v else 0));png(Path('exports/Amazing Arena/Source link texture.png'),f['width'],f['height'],rgba)
