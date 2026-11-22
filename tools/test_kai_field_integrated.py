"""Independent original-pixel checks for the integrated resident boss kernels.

The in-memory candidate freezes controllers after root initialization. Real
CB_Queue and SH2 bank kernels draw every source frame; no shipping ROM is patched.
"""
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_egg_barrier as t
from test_mm_32x import pixels,rgb
from test_ring_loss import RenderState
ROOT=t.ROOT;OUT=ROOT/'32x/generated'
CASES={'bbz':(2,0x204),'ssz':(3,0x304),'aa':(4,0x404),'cttz':(5,0x604),'final':(6,0x800),'kai':(7,0x800)}
def main(name="kai"):
 report=json.loads((OUT/f'boss-{name}-render-source.json').read_text())
 source=json.loads((ROOT/f'exports/Chaotix Bosses/{name}-sprites.json').read_text())
 candidate=bytearray(t.ROM.read_bytes());struct.pack_into('>HI',candidate,t.addr('CB_Actor'),0x4ef9,0xffffa300)
 # A pixel oracle must observe completed stationary poses even when a busy
 # renderer misses a deadline. Keep that failure in the separate strict
 # timing fixture; disable obsolete-frame discard only in this in-memory ROM.
 shared=Path(os.environ.get('ENGINE_TEST_SH2_LISTING',OUT/'sh2.lst')).read_text()
 discard=int(__import__('re').search(r'^([0-9A-F]+)[^\n]*\bFrameStillCurrent:',shared,__import__('re').M)[1],16)
 at=0xa0000+discard-0x06000000;candidate[at:at+6]=bytes.fromhex('e001000b0009')
 struct.pack_into('>H',candidate,0x18e,sum(struct.unpack('>'+str((len(candidate)-512)//2)+'H',candidate[512:]))&65535)
 t.em.test_rom=lambda:bytes(candidate)
 c=t.em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720)
 t.press(c,3);c.run(480);c.word(0xa300,0x4e75)
 encounter,stage=CASES[name];stage=int(os.environ.get('BOSS_RENDER_STAGE_OVERRIDE',str(stage)),0)
 c.byte(0xff8d,encounter);c.byte(0xffcd,0);c.word(0xff00,0);c.word(0xfe10,stage);c.word(0xff8e,2);c.word(0xfe02,1)
 settled=0
 for _ in range(1800):
  c.word(t.P+0x34,127);c.run(1)
  settled=settled+1 if c.byte(0xf600)==12 and c.byte(t.P+5)==2 else 0
  if settled==4:break
 assert settled==4,('Sprite fixture did not finish loading',name,c.byte(t.P+5))
 assert c.byte(0xf600)&0x7f==12 and c.word(0xfe10)==stage,('Entry',name,c.byte(0xf600),hex(c.word(0xfe10)))
 c.byte(0xf600,12)
 t.lng(c,t.P,t.addr('TTZ_Return'));t.lng(c,t.Q,0);t.lng(c,t.Q+74,0);c.byte(0xf744,1)
 for a in range(0xd940,0xf500,74):
  for off in range(74):c.byte(a+off,0)
 c.word(t.P+16,0);c.word(t.P+20,0)
 stem=ROOT/'TEMPfolder/kai-field-display-fixture'
 stem.with_suffix('.asm').write_text(f" org $FFFFA300\n movem.l d7/a6,-(sp)\n tst.b ($FFFF9CB5).w\n beq.s fixtureQueue\n clr.b ($FFFF9CB5).w\n jsr (${t.addr('CB_ResetPalette'):X}).l\nfixtureQueue: lea 8(a0),a6\n moveq #0,d3\n jsr (${t.addr('CB_QueueKaiField'):X}).l\n movem.l (sp)+,d7/a6\n rts\n")
 result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
 assert not result.returncode,result.stdout+result.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa300+i,b)
 c.byte(0x9cb5,1)
 obj=0xd940;a=obj+8;t.lng(c,obj,t.addr('CB_Actor'));c.word(a+4,0x8080)
 cx,cy=160,124;c.word(a+8,c.word(0xf700)+cx);c.word(a+12,c.word(0xf704)+cy)
 palette=report['source_initial_palette']
 from kai_field_geometry import project
 from build_title_art import png_pixels
 _,_,reference=png_pixels(ROOT/'TEMPfolder/kai-field-on.png')
 c.word(a+0x36,0);c.word(a+0x3a,(-152)&65535);c.word(a+0x3c,200);c.word(a+0x3e,256)
 c.run(180)
 cs=t.state_chunks(c);ram=t.swapped(cs[36]);(OUT/'kai-field-integrated.ram').write_bytes(ram)
 print('PACKET',c.word(0xf590),[(hex(c.word(0xc800+j*6)),hex(c.word(0xc802+j*6)),hex(c.word(0xc804+j*6)))for j in range(min(8,c.word(0xf590)))],flush=True)
 print('CPUS',*[hex(struct.unpack_from('<I',cs[k],64)[0])for k in (26,29)],flush=True)
 actual=pixels(c);pred=[[-1]*320 for _ in range(224)]
 import math
 for q in project(0,-152,200,256):
  v=q['vertices']
  for y in range(max(0,min(y for x,y in v)),min(224,max(y for x,y in v))):
   xs=[]
   for i,(x1,y1)in enumerate(v):
    x2,y2=v[(i+1)%4]
    if min(y1,y2)<=y<max(y1,y2):xs.append(x1+(y-y1)*(x2-x1)/(y2-y1))
   if len(xs)>=2:
    for x in range(max(0,math.ceil(min(xs))),min(320,math.ceil(max(xs)))):pred[y][x]=q['color']
 checked=0;bad=[];mismatch_count=0;transparent_checked=0;extra_pixels=0
 original=json.loads((ROOT/'TEMPfolder/kai-field-only-reference.json').read_text())
 reference_pixels=bytes.fromhex(original['pixels'])
 fb=t.swapped(cs[37]);base=(struct.unpack_from('<H',cs[32],0x4a)[0]&1)*131072
 native_palette=struct.unpack('<256H',cs[38])
 for y in range(224):
  row=base+struct.unpack_from('>H',fb,base+y*2)[0]*2
  for x in range(320):
   color=reference_pixels[y*320+x]
   if 0<=x<128 and (8<=y<56 or 192<=y<224):continue
   slot=fb[row+x]
   if not color:
    transparent_checked+=1
    extra_pixels+=int(slot!=0)
    continue
   checked+=1
   expected=original['palette'][color]&32767;observed=native_palette[slot]&32767
   if observed!=expected:
    mismatch_count+=1
    if len(bad)<12:bad.append(dict(x=x,y=y,color=color,actual=observed,expected=expected))
 c.save_frame(str(OUT/'kai-field-integrated.png'))
 result=dict(rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),checked_original_field_interior_pixels=checked,pixel_mismatches=mismatch_count,transparent_pixels_checked=transparent_checked,extra_opaque_pixels=extra_pixels,first_differences=bad,passed=checked>5000 and not bad and not extra_pixels,scope='Integrated resident field rendering compared to original Chaotix capture; frozen diagnostic, obsolete-frame discard disabled, no timing conclusion.')
 (OUT/'test-kai-field-integrated.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
 assert result['passed'],result
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

