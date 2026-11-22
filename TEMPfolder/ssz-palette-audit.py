import sys,json
from pathlib import Path
sys.path.insert(0,'tools')
from build_32x_hud import build_hud
from build_32x_objects import build_objects
root=Path.cwd();out=root/'TEMPfolder/ssz-palette-audit';out.mkdir(exist_ok=True)
hud=build_hud(root,out);sonic=json.loads((root/'32x/generated/sonic-frame-report.json').read_text())['palette_entries']
reserved=set(range(0,106))|set(range(128,136))|{146}|set(range(160,160+sonic))|set(range(224,240))|set(hud)
common=build_objects(root,out,[n for n in range(100,256) if n not in reserved])
assert not set(common)&set(hud) and not set(common)&set(range(160,160+sonic)) and not set(common)&set(range(224,240))
print('COMMON',sorted(common));print('HUD',sorted(hud));print('SONIC',sonic)
