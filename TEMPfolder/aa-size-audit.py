import sys,json,re,struct,hashlib,collections
from pathlib import Path
sys.path.insert(0,'tools')
from build_32x_ssz import rle
root=Path.cwd();ref=root.parent/'chaotix-master';out=root/'exports/Amazing Arena';source=json.loads((out/'sprites.json').read_text());asm=(ref/'src/main.asm').read_text();listing=(ref/'out/chaotix.lst').read_text();rom=(ref/'out/chaotix.32x').read_bytes()
def body(label):return asm.split('\n'+label+':',1)[1]
def pointer(label):return re.search(r'^\s*dc.l\s+(\w+)',body(label),re.M)[1]
def words(label):
 a=body(label);v=[]
 for line in a.splitlines():
  m=re.match(r'\s*dc.w\s+(.+)',line)
  if m:v.extend(int(x.strip().replace('$','0x'),0) for x in m[1].split(','))
  if len(v)>=32:return v[:32]
 raise ValueError(label)
sets=[]
for n in range(1,6):
 labels=re.findall(r'^\s*dc.l\s+(\w+)',body(f'AmazingArena{n}MarsPals'),re.M)[:4]
 for t,label in enumerate(labels):
  pal=pointer(label);sets.append(dict(level=n,time=('Morning','Day','Evening','Night')[t],indirection=label,label=pal,rgb555=words(pal)))
base=[0x8000|((b*31+127)//255)<<10|((g*31+127)//255)<<5|((r*31+127)//255) for r,g,b in source['palette']]
def signature(v):return tuple(0x8000|p['rgb555'][(v&127)-96] if 96<=v&127<128 else base[v] for p in sets)
selected={str(k):list(range(len(source['banks'][str(k)]))) for k in (41,54,60,61,72)}
selected['18']=[0];selected['17']=[0,1,2,6,7,8,9,10,11,12,13,14,24,25] # generous spring art coverage; exact type table remains source-owned
images={};banks=[];colors=set();maxshape=(0,None)
for b,indices in selected.items():
 rawbytes=packed=0
 for i in indices:
  f=source['banks'][b][i];raw=bytes.fromhex(f['pixels']);rawbytes+=len(raw);packed+=len(rle(raw));colors.update(signature(v) for v in raw if v)
  key=(f['width'],f['height'],raw)
  if key not in images:images[key]=len(rle(raw))
  if len(raw)>maxshape[0]:maxshape=(len(raw),[int(b),i,f['width'],f['height']])
 banks.append(dict(bank=int(b),frames=indices,raw_rectangle_bytes=rawbytes,lossless_rle_bytes_before_cross_bank_dedup=packed))
print('RAW',sum(b['raw_rectangle_bytes'] for b in banks),'PACKED',sum(images.values()),'COLORS',len(colors),'MAX',maxshape,'FRAMES',sum(len(b['frames']) for b in banks))
(out/'palette-sets.json').write_text(json.dumps(sets,indent=2)+'\n');(out/'bank-size-estimate.json').write_text(json.dumps(dict(banks=banks,unique_rectangles=len(images),packed_pixels=sum(images.values()),palette_signatures=len(colors),largest_raw_rectangle=maxshape),indent=2)+'\n')
