"""Selected visual checks for palette activation at live catcher delivery and swaps."""
import os,sys,json,struct,ctypes as C,re,traceback
from pathlib import Path
import test_sound as em
from test_level_entry import enter_stage
from test_mm_32x import address,rgb,pixels
from mm_busy_fixture import seed_grounded_spawn
ROOT=Path(__file__).resolve().parents[1]
def main(choice,leader=0):
 em.test_rom=lambda:Path(os.environ['ENGINE_TEST_ROM']).read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.byte(0xffe3,leader+1);c.byte(0xfff6,1);c.word(0xff84,1);enter_stage(c,0x800)
 c.word(0xf700,1552);seed_grounded_spawn(c,1712,169);c.run(40)
 ptr=lambda a:c.word(a)<<16|c.word(a+2)
 root=next(a for a in range(0xd940,0xf500,74)if ptr(a)==address('World_Obj274')and c.byte(a+0x2c)==0x48)
 c.buttons={5};c.run(1);c.buttons.clear();c.run(170)
 assert c.word(root+0x30)==1,'Could not reach visual catcher selection fixture'
 order=[c.byte(0x9fb4+i)for i in range(6)];target=1592+48*order.index(choice)
 for _ in range(320):
  x=c.word(root+16);velocity=c.word(0x9fba);velocity=velocity-65536 if velocity&32768 else velocity
  if x+2*velocity==target:break
  c.run(1)
 else:raise AssertionError('Could not prepare requested prize preview')
 c.buttons={8};c.run(2);c.buttons.clear();c.run(650)
 # Separate overlapping party sprites for the visual palette comparison.
 c.word(0xd4b0,c.word(0xd010)+64);c.run(4)
 names=['Sonic','Tails','Knuckles','Mighty','Vector','Charmy','Espio'];report=json.loads((ROOT/'32x/generated/clone-palettes.json').read_text())
 profile=next(p for p in report['profiles']if p['leader']==leader and p['choice']==choice)
 c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n);assert c.dll.retro_serialize(buf,n)
 raw=buf.raw;at=12;l=(ROOT/'32x/generated/sh2.lst').read_text();lab=lambda name:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',l,re.M)[1],16)&0x3ffff
 while at+5<n:
  kind,size=struct.unpack_from('<BI',raw,at);at+=5
  if kind==36:
   b=raw[at:at+size];ram=bytearray(size);ram[::2]=b[1::2];ram[1::2]=b[::2];break
  at+=size
 pal=struct.unpack_from('>256H',ram,lab('BGPalette'));pairs=ram[lab('SpritePairTables'):lab('SpritePairTables')+1024]
 counts=[]
 for species,tag in zip(profile['ids'],profile['tags']):
  if species<3:continue
  colors=report['rgb555'][names[species]]
  for i in range(1,14):assert pal[pairs[tag*512+i*34]]==colors[i],('Delivered palette',leader,choice,species,i)
  expected={rgb(color)for color in colors[2:6]};im=pixels(c);count=sum(v in expected for row in im[112:210]for v in row)
  assert count>=20,('Delivered body shades missing on screen',leader,choice,species,count);counts.append(count)
 c.save_frame(str(ROOT/f'TEMPfolder/clone-catcher-{leader}-{choice}.png'))
 c.buttons={1};c.run(2);c.buttons.clear();c.run(6)
 im=pixels(c)
 for species in profile['ids']:
  if species>=3:
   expected={rgb(color)for color in report['rgb555'][names[species]][2:6]}
   assert sum(v in expected for row in im[112:210]for v in row)>=20,'Character colors disappeared after role swap'
 c.save_frame(str(ROOT/f'TEMPfolder/clone-catcher-{leader}-{choice}-swapped.png'))
 result=dict(leader=leader,choice=choice,delivered_visible_pixels=counts,passed=True,scope='visual colors only; gameplay and timing suites not run')
 (ROOT/f'32x/generated/clone-catcher-visual-{leader}-{choice}.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':
 try:main(int(sys.argv[1]),int(sys.argv[2])if len(sys.argv)>2 else 0)
 except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
 os._exit(0)
