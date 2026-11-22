"""Verify reported terrain parts in the final hardware-composited picture.

Expected shapes come from original Chaotix MD VRAM through the source tile-ID
map. DAC colors come independently from original full-screen reference captures
and their native palette/plane state; those actors/cameras need not match the
engine. Animated palette words are checked separately by the scenery suite.
Native scroll/flip/priority and 32X overlays are applied before pixel comparison.
"""
import struct,json,collections,sys,os,subprocess,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];out=ROOT/'exports/Marina Madness/graphics41-scenes';tag=os.environ.get('MM_COMPOSED_CAPTURE_TAG','current')
if '--existing'not in sys.argv:subprocess.run([sys.executable,str(ROOT/'tools/capture_mm_composed_parts.py')],check=True)

def load(name):
 raw=(out/(name+'.state')).read_bytes();p=12;ch={}
 while p+5<len(raw):
  k,n=struct.unpack_from('<BI',raw,p);p+=5
  if not n:break
  ch[k]=raw[p:p+n];p+=n
 def swap(d):a=bytearray(len(d));a[::2]=d[1::2];a[1::2]=d[::2];return a
 v=swap(ch[3]);regs=ch[8];vs=struct.unpack_from('<2H',ch[6]);pal=struct.unpack('<64H',ch[5]);hsbase=(regs[13]&63)<<10;hs=struct.unpack_from('>2h',v,hsbase);fb=swap(ch[37]);pixels=struct.unpack('<71680H',(out/(name+'.rgb565')).read_bytes()[:143360]);return dict(ch=ch,v=v,regs=regs,vs=vs,pal=pal,hs=hs,fb=fb,pixels=pixels)
def planes(s,x,y,source_patterns=None):
 v=s['v'];reg=s['regs'];width={0:32,1:64,3:128}[reg[16]&3];height={0:32,1:64,3:128}[(reg[16]>>4)&3];p=[]
 for side,base in enumerate(((reg[2]&0x38)<<10,(reg[4]&7)<<13)):
  xx=(x-s['hs'][side])%(width*8);yy=(y+s['vs'][side])%(height*8);word=struct.unpack_from('>H',v,base+(yy//8*width+xx//8)*2)[0];tile=word&2047;tx=xx&7;ty=yy&7
  if word&0x800:tx=7-tx
  if word&0x1000:ty=7-ty
  pattern=(source_patterns.get(tile)if source_patterns and tile in source_patterns else v[tile*32:(tile+1)*32]);value=pattern[ty*4+tx//2];nibble=(value&15)if tx&1 else value>>4;slot=((word>>9)&48)|nibble
  p.append((bool(nibble),bool(word&0x8000),slot,tile))
 a,b=p
 if a[0]and(not b[0]or a[1]>=b[1]):return a
 return b

def fg(s,x,y,bg):
 for bank in(0,1):
  base=bank*131072;row=struct.unpack_from('>H',s['fb'],base+y*2)[0]*2;pixel=s['fb'][base+row+x]
  if pixel and pixel not in bg:return True
 return False
learn=collections.defaultdict(collections.Counter)
for n in(1,2):
 s=load(f'original-day-scene{n}')
 for y in range(60,224):
  for x in range(320):
   if fg(s,x,y,range(96,112)):continue
   opaque,prio,slot,tile=planes(s,x,y)
   if opaque and slot not in(3,29,30,31):learn[s['pal'][slot]][s['pixels'][y*320+x]]+=1
assert all(len(counter)==1 for counter in learn.values()),'ReferenceMDpaletteLUTwasnotpure'
lut={c:counter.most_common(1)[0][0]for c,counter in learn.items()};print('lut',len(lut),'purity',[(hex(c),a.most_common(2))for c,a in learn.items()if len(a)>1][:8])
# Original source VRAM supplies every static primitive's exact nibble image.
raw=(ROOT/'exports/Marina Madness/chaotix-original.state').read_bytes();p=12
while p+5<len(raw):
 k,n=struct.unpack_from('<BI',raw,p);p+=5
 if k==3:original=raw[p:p+n];v=bytearray(n);v[::2]=original[1::2];v[1::2]=original[::2];break
 p+=n
maps=json.loads((ROOT/'levels/mm-runtime-tile-remaps.json').read_text());mutable=set(maps['mutable_source_ids']);patterns={}
for src,dst in maps['variants']['MM1-MD'].items():
 if int(src)not in mutable:patterns[dst]=v[int(src)*32:(int(src)+1)*32]
rows=[]
for n in(1,2):
 after=load(f'engine{tag}-day-scene{n}');initial=struct.unpack('>64H',(ROOT/'palette/Marina Madness 1 Day.bin').read_bytes());assert all(after['pal'][i]==initial[i]for i in range(64)if i not in(3,29,30,31)),'Staticnativepalettechanged';before=load(f'engine40-day-scene{n}');checked=bad=oldbad=0;examples=[];roi={name:dict(checked=0,after_mismatches=0,before_mismatches=0)for name in('planter_bottoms','column_stripes','ramp_fill')}
 for y in range(40,224):
  for x in range(320):
   if fg(after,x,y,range(64,80))or fg(before,x,y,range(64,80)):continue
   opaque,prio,slot,tile=planes(after,x,y,patterns)
   if not opaque or tile not in patterns or slot in(3,29,30,31)or after['pal'][slot]not in lut:continue
   assert after['v'][tile*32:(tile+1)*32]==patterns[tile],('Sourceartmismatch',n,tile)
   expected=lut[after['pal'][slot]];actual=after['pixels'][y*320+x];old=before['pixels'][y*320+x];checked+=1;bad+=actual!=expected;oldbad+=old!=expected
   if actual!=expected and len(examples)<8:examples.append((x,y,slot,tile,hex(actual),hex(expected)))
   rects={'planter_bottoms':(170,45,140,35),'column_stripes':(0,85,170,139)}if n==1 else{'ramp_fill':(135,115,100,85)}
   for name,(left,top,w,h)in rects.items():
    if left<=x<left+w and top<=y<top+h:roi[name]['checked']+=1;roi[name]['after_mismatches']+=actual!=expected;roi[name]['before_mismatches']+=old!=expected
 row=dict(scene=n,source_static_composited_pixels=checked,after_mismatches=bad,before_mismatches=oldbad,parts=roi,examples=examples);assert checked>1000 and bad==0,row;rows.append(row);print(row)
(out/f'engine{tag}-source-composed-pixel-proof.json').write_text(json.dumps(dict(rom_sha256=json.loads((out/f'engine{tag}-scenes.json').read_text())['rom_sha256'],learned_reference_colors=len(lut),reference_color_purity=True,normal_palette17_unchanged=True,scenes=rows),indent=2)+'\n')
