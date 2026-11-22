"""Selected build/resource checks for supplied placeholder palette profiles."""
import json,struct,re,hashlib,os
from pathlib import Path
from build_title_art import png_pixels
ROOT=Path(__file__).resolve().parents[1];out=ROOT/'32x/generated'
rom=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text()
label=lambda n:int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+n+':',listing,re.M)[1],16)
report=json.loads((out/'clone-palettes.json').read_text());sources=json.loads((ROOT/'artunc/Players/PlaceholderPalettes/Palettes.json').read_text())
for name,s in sources.items():
 w,h,p=png_pixels(ROOT/'artunc/Players/PlaceholderPalettes'/(name+'.png'))
 assert(w,h)==(700,200)
 for i in range(1,14):assert list(p[(i//7)*100+30][(i%7)*100+40])==s['rgb'][i]
 expected=[0]+[0x8000|sum(((v*31+127)//255)<<shift for v,shift in zip(rgb,(0,5,10)))for rgb in s['rgb'][1:]]
 assert expected==report['rgb555'][name]
def off(ptr):return(ptr&0x7fffffff)-0x2000000
maxdepth=0
def decode(ptr,depth=0):
 global maxdepth
 maxdepth=max(maxdepth,depth);assert depth<=16
 at=off(ptr)
 if not ptr&0x80000000:return bytearray(rom[at:at+1024])
 base,patch=struct.unpack_from('>II',rom,at);data=decode(base,depth+1);at=off(patch)
 while True:
  offset=struct.unpack_from('>H',rom,at)[0];at+=2
  if offset==65535:return data
  if offset&32768:
   offset&=32767;n=struct.unpack_from('>H',rom,at)[0]*2;at+=2
  else:n=2
  assert offset+n<=1024 and offset%2==0
  data[offset:offset+n]=rom[at:at+n];at+=n
pixels=plans=0;names=['Sonic','Tails','Knuckles','Mighty','Vector','Charmy','Espio']
for profile in report['profiles']:
 index=profile['leader']*8+profile['choice'];ptr=struct.unpack_from('>I',rom,label('ClonePaletteProfileTable')+index*4)[0];assert ptr
 at=ptr;rows=[]
 while True:
  dest=struct.unpack_from('>I',rom,at)[0]
  if not dest:break
  rows.append(struct.unpack_from('>III',rom,at));at+=12
 assert len(rows)==4+3*sum(i>=3 for i in profile['ids']) and [r[2]for r in rows[:4]]==[0xffffffff,0xfffffffe,0xfffffffe,1]
 for tag in range(2):assert list(rom[off(rows[tag+1][1]):off(rows[tag+1][1])+16])==profile['pair_maps'][tag]
 water=struct.unpack_from('>I',rom,off(rows[3][1]))[0];assert water&0x80000000
 for t in range(4):
  plan=decode(struct.unpack_from('>I',rom,off(water)+t*4)[0]);assert hashlib.sha256(plan).hexdigest()==profile['water_sha256'][t]
  palette=struct.unpack_from('>256H',plan);wet=plan[768:];dry=plan[512:768]
  for species,tag in zip(profile['ids'],profile['tags']):
   if species<3:continue
   colors=report['rgb555'][names[species]]
   for i,color in enumerate(colors[1:],1):
    slot=profile['pair_maps'][tag][i];assert profile['palette_values'][slot]==color
    assert palette[dry[slot]]==color
    expected=int(profile['wet_overrides'].get(str(slot),color-((color>>2)&0x1ce7)))
    assert palette[wet[slot]]==expected
    assert wet[wet[slot]]==wet[slot];pixels+=1
  plans+=1
assert len(rom)==0x400000 and int.from_bytes(rom[0x18e:0x190],'big')==sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535
result=dict(passed=True,profiles=len(report['profiles']),water_plans=plans,palette_color_checks=pixels,max_water_patch_depth=maxdepth,rom_sha256=hashlib.sha256(rom).hexdigest(),additional_sdram_asset_bytes=128,selected_groups=[1,2])
(out/'clone-palette-resource-verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
