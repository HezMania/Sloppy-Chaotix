"""Discover original flat foreground surfaces near CTTZ object clusters."""
import hashlib,json,os,struct,subprocess,sys
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address
from import_cttz_objects import source
address=lru_cache(None)(address);ROOT=Path(__file__).resolve().parents[1];P=0xd000;Q=P+16*74;O=P+60*74

def main():
 image=Path(os.environ['CTTZ_TEST_ROM']).read_bytes();em.test_rom=lambda:image;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 sourcecode=f''' org $FFFFA300
 move.l d7,-(sp)
 move.w $14(a0),d2
 addi.w #19,d2
 move.w $10(a0),d3
 lea ($FFFFF768).w,a4
 clr.b (a4)
 movea.w #16,a3
 moveq #0,d6
 moveq #13,d5
 jsr (${address('FindFloorNative'):X}).l
 move.w d1,($FFFFA3F0).w
 move.b ($FFFFF768).w,($FFFFA3F2).w
 move.l #${address('TTZ_Return'):X},(a0)
 move.b #1,($FFFFF5C3).w
 move.l (sp)+,d7
 rts
'''
 stem=ROOT/'TEMPfolder/cttz-ground-probe';stem.with_suffix('.asm').write_text(sourcecode)
 r=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not r.returncode,r.stdout+r.stderr
 code=stem.with_suffix('.bin').read_bytes();results={}
 stationary={0x008:6,0x084:5,0x08c:4,0x090:4,0x0d8:4,0x120:4,0x130:4,0x138:4,0x140:3,0x144:3,0x1cc:4};visible={**stationary,0x0e8:3,0x0ec:3,0x298:3,0x2a8:4,0x2b0:4}
 for act in(1,2,3,4,5):
  c.word(0xff84,1);c.word(0xffd6,2);c.word(0xfe10,0x600+act-1);c.byte(0xfe30,0);c.word(0xfe02,1);c.run(480);c.byte(0xf744,1);c.byte(0xfe1e,0)
  for a in range(P+32*74,P+128*74,74):
   for i in range(74):c.byte(a+i,0)
  for a in(P,Q):long(a,address('TTZ_Return'))
  c.run(4)
  for i,b in enumerate(code):c.byte(0xa300+i,b)
  placements=source(act,1);xs=sorted({x+delta for x,y,k,s in placements if k in stationary for delta in(-48,0,48) if 128<x+delta<4000})
  candidates=[]
  for x in xs:
   for y in range(64,3984,16):
    c.word(O+16,x);c.word(O+20,y);c.byte(O+5,2);c.byte(0xf5c3,0);long(O,0xffffa300)
    for _ in range(4):
     c.run(1)
     if c.byte(0xf5c3):break
    assert c.byte(0xf5c3)
    distance=(c.word(0xa3f0)+32768)%65536-32768;angle=c.byte(0xa3f2)
    if not(0<=distance<16 and angle in(0,255)):continue
    stand=y+distance;cx=x-160;cy=stand-80
    near=[(ox,oy,k,s)for ox,oy,k,s in placements if k in visible and cx-24<=ox<=cx+344 and stand-112<=oy<=stand+144]
    score=sum(visible[k]for ox,oy,k,s in near)
    if score:candidates.append(dict(x=x,y=stand,camera=[cx,cy],score=score,parents=near,ground='original flat solid foreground'))
  candidates.sort(key=lambda r:r['score'],reverse=True)
  wide=[]
  for candidate in candidates:
   if len(wide)>=20:break
   x,y=candidate['x'],candidate['y'];valid=True
   for delta in(-64,-32,32,64):
    c.word(O+16,x+delta);c.word(O+20,y);c.byte(O+5,2);c.byte(0xf5c3,0);long(O,0xffffa300)
    for _ in range(4):
     c.run(1)
     if c.byte(0xf5c3):break
    assert c.byte(0xf5c3)
    distance=(c.word(0xa3f0)+32768)%65536-32768
    if distance or c.byte(0xa3f2)not in(0,255):valid=False;break
   if valid:candidate['flat_foreground_half_width']=64;wide.append(candidate)
  results[str(act)]=wide;print('ACT',act,json.dumps(wide[:5]),flush=True)
 out=ROOT/'exports/Chaotix Techno Tower/source-grounded-busy-sites.json';out.write_text(json.dumps(dict(rom_sha256=hashlib.sha256(image).hexdigest(),sites=results),indent=2)+'\n')
if __name__=='__main__':main()
