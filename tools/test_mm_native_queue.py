"""Compare MM tail queue against retained generic object queue natively."""
import functools,hashlib,json,os,random,struct,subprocess,sys,traceback
from pathlib import Path
import test_mm_32x as t
ROOT=t.ROOT;t.address=functools.lru_cache(None)(t.address)
def scenario():
 c=t.core('auto');c.byte(0xf744,1);c.word(0xf700,1000);c.word(0xf704,2000)
 for a in range(0xd000,0xf500,74):t.blank(c,a)
 for a in (0xd000,0xd4a0):t.long(c,a,t.address('TTZ_Return'));c.byte(a+5,2)
 c.run(3)
 for a in range(0xd940,0xf500,74):t.blank(c,a)
 o=0xd000+60*74;count=t.address('v_mars_objectcount')&65535;dirty=t.address('v_mars_objectdirty')&65535;pairs=t.address('v_mars_objectpairs')&65535;poses=t.address('v_mars_objectposes')&65535
 codes=[]
 for label in ('old','new'):
  call=f"jsr (${t.address('Mars_QueueObject' if label=='old' else 'Mars_QueueMMObject'):X}).l"
  asm=f''' org $FFC780
 move.w $FFFFF5C0.w,${count|0xff0000:X}.l
 move.w $FFFFF5C2.w,${dirty|0xff0000:X}.l
 move.l $FFFFF5C4.w,${pairs|0xff0000:X}.l
 move.l $FFFFF5C8.w,${(pairs+4)|0xff0000:X}.l
 move.l a0,$FFFFF5CC.w
 move.w d7,$FFFFF5D0.w
 movea.w $FFFFF5EC.w,a1
 move.l $FFFFF5E6.w,(a1)+
 move.w $FFFFF5EA.w,(a1)
 {call}
 lea ($FFFFF5D2).w,a1
 move.w (${count|0xff0000:X}).l,(a1)+
 move.w (${dirty|0xff0000:X}).l,(a1)+
 move.l (${pairs|0xff0000:X}).l,(a1)+
 move.l (${(pairs+4)|0xff0000:X}).l,(a1)+
 move.b 4(a0),(a1)+
 clr.b (a1)+
 move.l a0,(a1)+
 move.w d7,(a1)+
 movea.w $FFFFF5EC.w,a1
 move.l (a1)+,$FFFFF5F0.w
 move.w (a1),$FFFFF5F4.w
 move.l #${t.address('TTZ_Return'):X},(a0)
 rts
'''
  path=ROOT/f'TEMPfolder/mm-queue-{label}.asm';path.write_text(asm);p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',f'{path},{path.with_suffix(".bin")}'],capture_output=True);assert b'0 error(s)' in p.stdout,p.stdout+p.stderr
  codes.append(path.with_suffix('.bin').read_bytes());assert len(codes[-1])<=160
 rng=random.Random(0x1001);vectors=[];edgesx=(-9,-8,-7,0,327,328,329);edgesy=(-33,-32,-31,0,255,256,257)
 for i in range(512):
  n=(0,1,126,127,128)[i%5] if i<245 else rng.randrange(129);dx=edgesx[i%7] if i<245 else rng.randrange(-100,420);dy=edgesy[(i//7)%7] if i<245 else rng.randrange(-160,390)
  x=1000+dx;y=2000+dy;frame=i%77;priority=(i%8)*128;gfx=0x8000 if i&4 else 0;flags=0x44|rng.randrange(4)|(0x80 if i&1 else 0);model=0x8400|frame|((flags&3)<<8)|(priority<<4);mode=i%4
  old=struct.pack('>HHH',x,y,model if mode==0 else 0x1801) if mode<2 else struct.pack('>HHH',x+1,y,model) if mode==2 else bytes(rng.randrange(256) for _ in range(6))
  seed_dirty=rng.randrange(2);seed_pairs=bytes(rng.randrange(256) for _ in range(8));results=[]
  for code in codes:
   t.blank(c,o);c.byte(o+4,flags);c.byte(o+5,2);c.byte(o+7,(8,16,24,31,32,64,128,255)[i%8]);c.byte(o+0x22,frame);c.word(o+8,priority);c.word(o+10,gfx);c.word(o+16,x);c.word(o+20,y);t.long(c,o+12,t.address('Map_MMObjects'))
   c.word(0xf5c0,n);c.word(0xf5c2,seed_dirty)
   for off,value in enumerate(seed_pairs):c.byte(0xf5c4+off,value)
   at=poses+n*6
   for off,value in enumerate(old):c.byte(0xf5e6+off,value)
   c.word(0xf5ec,at)
   for off,value in enumerate(code):c.byte(0xc780+off,value)
   t.long(c,o,0xffc780)
   for _ in range(4):
    c.run(1)
    if (c.word(o)<<16|c.word(o+2))==t.address('TTZ_Return'):break
   assert (c.word(o)<<16|c.word(o+2))==t.address('TTZ_Return'),'Native queue probe did not execute'
   before_a0=c.word(0xf5cc)<<16|c.word(0xf5ce);before_d7=c.word(0xf5d0);output=bytes(c.byte(0xf5d2+k) for k in range(20))
   assert int.from_bytes(output[14:18],'big')==before_a0 and int.from_bytes(output[18:20],'big')==before_d7,'Queue clobbered a0/d7'
   results.append((output,bytes(c.byte(0xf5f0+k) for k in range(6))))
  assert results[0]==results[1],('MM queue mismatch',i,n,dx,dy,mode,results)
  vectors.append(dict(index=i,count=n,dx=dx,dy=dy,old_mode=mode))
 report=dict(result='PASS',cases=len(vectors),original_models=77,priorities=8,variable_widths=True,pose_count_render_flags_dirty_exact=True,a0_d7_preserved=True,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),vectors=vectors)
 (t.OUT/'test-mm-native-queue.json').write_text(json.dumps(report,indent=2)+'\n');return {k:v for k,v in report.items() if k!='vectors'}
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario()),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
