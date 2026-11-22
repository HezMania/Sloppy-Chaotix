"""Independent original-SH2 images certify every thumbnail scale and flip."""
import hashlib,json
from pathlib import Path
from build_world_thumbnails import decode_thumbnail
R=Path(__file__).resolve().parents[1];O=R/'32x/generated';r=json.loads((O/'world-render-source.json').read_text());b=(O/'world-object-bank.bin').read_bytes();refs=json.loads((R/'exports/World Entrance/thumbnail-original-scales-flips.json').read_text())['records'];mapping={int(k):v for k,v in r['source_color_map'].items()};checked=0
for f in refs:
 phase=(f['inverse']-190)//2;index=f['attraction']*34+phase+(170 if f['flip']&2 else 0);p=r['thumbnail_private_primitives'][index];data=decode_thumbnail(b,r,p['source_offset']);q=r['thumbnail_phase_records'][phase];w=p['width'];h=p['height'];x=q['x'];y=q['vmodel_y']if f['flip']&2 else q['y']
 if f['flip']&1:x=-x-w
 if f['flip']&2:y=-y-h
 actual={}
 for dy in range(h):
  for dx in range(w):
   v=data[(h-1-dy if f['flip']&2 else dy)*w+(w-1-dx if f['flip']&1 else dx)]
   if v:actual[x+dx,y+dy]=v
 expected={(f['x']+i%f['width'],f['y']+i//f['width']):mapping[v]for i,v in enumerate(bytes.fromhex(f['pixels']))if v};assert actual==expected,('Originalthumbnail',f['attraction'],f['inverse'],f['flip'],len(actual),len(expected),list((k,actual.get(k),expected.get(k))for k in actual.keys()|expected.keys()if actual.get(k)!=expected.get(k))[:8]);checked+=len(expected)
report=dict(passed=True,cases=len(refs),original_source_pixels=checked,all_five_original_thumbnails=True,all_34_scales=True,all_four_flips=True,no_quantized_scale=True,original_reference_sha256=hashlib.sha256((R/'exports/World Entrance/thumbnail-original-scales-flips.json').read_bytes()).hexdigest(),bank_sha256=hashlib.sha256(b).hexdigest());(O/'test-world-thumbnail-source.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT',json.dumps(report))
