"""Selected artwork check only: supplied button pixels in four resident banks."""
import os,sys,json,hashlib,re,struct
from pathlib import Path
import test_sound as em
from test_spring2 import address
from test_level_entry import enter_stage
from test_32x_sonic import pixels
from build_title_art import png_pixels
R=Path(__file__).resolve().parents[1];rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes()
c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
def long(a,v):c.word(a,v>>16);c.word(a+2,v)
def blank(a):
 for k in range(74):c.byte(a+k,0)
def ids(file):return {name:int(value)for name,value in re.findall(r'^(\w+): equ (\d+)',(R/'32x/generated'/file).read_text(),re.M)}
sheets=[png_pixels(R/'artunc/Objects32X'/f,alpha=True)[2]for f in('Buttons Floor.png','Buttons Wall.png')]
def expected(kind,pressed,shift=0,extra_flip=0):
 wall=kind>=2;sheet=sheets[wall];w,h=(16,32)if wall else(32,16);out={}
 for y in range(h):
  for x in range(w):
   r,g,b,a=sheet[y][pressed*32+x]
   if not a:continue
   xx=x+(0 if wall else-16);yy=y-16+shift
   if kind==1:yy=-1-yy
   if kind==3:xx=-1-xx
   if extra_flip&1:xx=-1-xx
   if extra_flip&2:yy=-1-yy
   color=0x8000|sum(((v*31+127)//255)<<s for v,s in zip((r,g,b),(0,5,10)))
   out[xx,yy]=((color&31)<<11)|((((color>>5)&31)*2+1)<<5)|(color>>10&31)
 return out
rows=[];checked=0
for zone,stage,timeaddr,mapping in [('bbz',0x200,0xff86,'Map_BBZZoneObjects'),('aa',0x400,0xff98,'Map_AAObjects'),('cttz',0x600,0xffd6,'Map_CTTZObjects'),('isl',0x700,0xffde,'Map_IslandObjects'),('mm',0x500,0xff8e,'Map_MMObjects')]:
 if len(sys.argv)>1 and sys.argv[1]=='mm' and zone!='mm':continue
 frames=ids({'bbz':'bbz-zone-ids.asm','aa':'aa-object-ids.asm','cttz':'cttz-object-ids.asm','isl':'isl-object-ids.asm','mm':'mm-object-ids.asm'}[zone]);cases=[]
 if zone=='bbz':
  for p in(0,1):
   for flip in(0,1):cases.append((frames['BBZZ_PressureSwitch'+('Pressed'if p else'')],2,p,0,flip))
   cases.append((frames['BBZZ_FloorButton'+str(p)],1,p,0,0))
 elif zone=='isl':
  for tag in('F4','FC'):
   for p in(0,1):cases.append((frames[f'ISL_Frame_{tag}_{p}'],0,p,8,0))
 else:
  prefix=zone.upper()if zone in('aa','mm')else'CTTZ'
  for kinds in [('148','14C','150','154')]+([('23C','240','244','248')]if zone=='aa'else[]):
   for kind,tag in enumerate(kinds):
    for p in(0,1):cases.append((frames[f'{prefix}_Frame_{tag}_{p}'],kind,p,0,0))
 if zone=='mm':
  for p in(0,1):cases.append((frames[f'MM_Frame_234_{p}'],0,p,0,0))
 for time in(0,2,4,6):
  c.word(timeaddr,time);enter_stage(c,stage);c.byte(0xf744,1)
  long(0xd000,address('TTZ_Return'));c.word(0xd010,c.word(0xf700)+480);long(0xd4a0,0);c.word(0xd4b0,c.word(0xf700)+480)
  for a in range(0xd940,0xf500,74):blank(a)
  obj=0xd940;long(obj,address('DisplaySprite'));long(obj+12,address(mapping));c.byte(obj+7,64);c.word(obj+8,0x80);c.word(obj+10,0x8000);c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+112)
  for frame,kind,p,shift,flip in cases:
   c.byte(obj+4,0x44|flip);c.byte(obj+0x22,frame);c.run(8);actual=pixels(c);ref=expected(kind,p,shift,flip)
   for (x,y),color in ref.items():assert actual[112+y][160+x]==color,('Button artwork',zone,time,frame,kind,p,flip,x,y,hex(actual[112+y][160+x]),hex(color))
   checked+=len(ref);rows.append(dict(bank=zone,time=time,frame=frame,orientation=kind,pressed=bool(p),flip=flip,pixels=len(ref)))
  c.save_frame(str(R/'TEMPfolder'/f'button-art-{zone}-{time}.png'))
r=dict(rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),selected_test='Artwork only',region='NTSC',cases=rows,opaque_pixels_checked=checked,supplied_rgb555_and_alignment=True,activation_and_timing_not_run=True)
(R/'32x/generated/test-button-artwork.json').write_text(json.dumps(r,indent=2)+'\n');print('PASS',len(rows),'artwork cases;',checked,'pixels;',r['rom_sha256'])
