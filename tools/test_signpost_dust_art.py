"""Selected artwork-only checks. No level-completion or timing benchmark."""
import argparse,json,os,hashlib
from pathlib import Path
import test_sound as em
from test_32x_sonic import address,pixels
from test_level_entry import enter_stage
from build_title_art import png_pixels
R=Path(__file__).resolve().parents[1];P=0xd000;Q=P+16*74;O=P+40*74
ap=argparse.ArgumentParser();ap.add_argument('character',choices=['Sonic','Tails','Knuckles','Mighty','Vector','Espio','Charmy']);a=ap.parse_args()
mode={'Sonic':1,'Tails':3,'Knuckles':5}.get(a.character,0);clone={'Mighty':6,'Vector':7,'Espio':9,'Charmy':8}.get(a.character,0)
rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes();c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto')
c.run(720);c.word(0xff84,mode);c.byte(0xff97,clone);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.byte(0xfe30,0);enter_stage(c,0)
c.byte(0xf744,1);c.word(0xfffa,0)
def long(at,v):c.word(at,v>>16);c.word(at+2,v)
def blank(at):
 for i in range(74):c.byte(at+i,0)
long(P,address('TTZ_Return'));long(Q,address('TTZ_Return'))
for slot in range(1,128):
 if slot!=16:blank(P+slot*74)
c.run(8)
sheets={name:png_pixels(R/f'artunc/Objects32X/{name}.png',alpha=True)[2]for name in ('Signpost Spin','Signpost Characters','Spindash Dust')}
def crop(name,x,y,w,h):return [row[x:x+w]for row in sheets[name][y:y+h]]
def rgb(p):
 red,green,blue,_=p
 return ((red*31+127)//255)<<11|(((green*31+127)//255)*2+1)<<5|((blue*31+127)//255)
rows=[];checked=0

def setup(mapping,frame,flip=0):
 blank(O);long(O,address('DisplaySprite'));long(O+12,address(mapping));c.word(O+10,0x8000);c.byte(O+4,0x44|flip);c.word(O+8,0x180);c.byte(O+7,48)
 c.word(O+16,c.word(0xf700)+160);c.word(O+20,c.word(0xf704)+104);c.byte(O+0x22,frame)
def verify(source,ox,oy,flip,label):
 global checked
 c.run(8);actual=pixels(c);n=0
 for y,row in enumerate(source):
  for x,p in enumerate(row):
   if not p[3]:continue
   dx,dy=ox+x,oy+y
   if flip&1:dx=-dx-1
   if flip&2:dy=-dy-1
   expected=rgb(p)
   assert actual[104+dy][160+dx]==expected,(a.character,label,flip,dx,dy,hex(actual[104+dy][160+dx]),hex(expected))
   checked+=1;n+=1
 assert n>20
 rows.append(dict(label=label,flip=flip,pixels=n))

for frame in range(5):
 for flip in (0,1,2,3):
  setup('Map_Sign',frame,flip)
  if frame<4:source=crop('Signpost Spin',frame*48,0,48,56)
  else:source=crop('Signpost Characters',['Sonic','Knuckles','Tails','Mighty','Vector','Espio','Charmy'].index(a.character)*56,0,48,56)
  verify(source,-24,-24,flip,'signpost frame '+str(frame))
# The opposite role's face is selected from the second resident bank, no reload.
if mode&1:
 original=c.byte(P+0x2c);c.byte(P+0x2c,1-original)
 other='Tails'if a.character!='Tails'else'Sonic'
 for flip in (0,1):
  setup('Map_Sign',4,flip);verify(crop('Signpost Characters',['Sonic','Knuckles','Tails','Mighty','Vector','Espio','Charmy'].index(other)*56,0,48,56),-24,-24,flip,'opposite leader '+other)
 c.byte(P+0x2c,original)
for frame in range(7):
 for flip in (0,1):
  setup('Map_SpinDust',frame,flip);verify(crop('Spindash Dust',frame*48,0,48,48),-32,-29,flip,'dust frame '+str(frame))
# Exercise the production dust callback and its seven-frame animation/anchors.
for parent,role in ((P,0),(Q,1)) if mode&1 else ((P,0),):
 for flip in (0,1):
  blank(O);long(O,address('SpinDust'));c.byte(O+0x2c,role);c.byte(parent+0x2d,1);c.byte(parent+0x2a,flip)
  c.word(parent+16,c.word(0xf700)+160);c.word(parent+20,c.word(0xf704)+104)
  seen=set()
  for tick in range(28):
   c.run(1);seen.add(c.byte(O+0x22))
   assert c.byte(O+4)&0x40,'Dust was not queued on 32X'
   assert c.word(O+16)==c.word(parent+16),'Dust X anchor'
   assert c.word(O+20)==(c.word(parent+20)-(4 if c.byte(parent+0x2c) else 0))&65535,'Dust foot anchor'
   assert not c.byte(0xf517),'Dust requested native art DMA'
  assert seen==set(range(7)),('Missing animated dust frames',a.character,role,flip,seen)
  rows.append(dict(label='production dust animation',role=role,flip=flip,frames=sorted(seen)))
  c.byte(parent+0x2d,0)
c.save_frame(str(R/'32x/generated'/('signpost-dust-'+a.character.lower()+'.png')))
report=dict(character=a.character,mode=mode,placeholder=clone,selected_test=1,artwork_cases=rows,checked_pixels=checked,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),level_completion_and_timing_not_run=True)
(R/'32x/generated'/('test-signpost-dust-'+a.character.lower()+'.json')).write_text(json.dumps(report,indent=2)+'\n')
print('PASS',a.character,len(rows),'artwork cases',checked,'source pixels',flush=True)
