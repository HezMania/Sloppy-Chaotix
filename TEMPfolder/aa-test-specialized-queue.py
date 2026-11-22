import sys,os,struct,subprocess,random,json
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
import functools
t.address=functools.lru_cache(None)(t.address)
root=Path.cwd();c=t.core('auto');c.byte(0xf744,1)
for a in range(0xd940,0xf500,74):t.blank(c,a)
t.long(c,0xd000,t.address('TTZ_Return'));o=0xd940
count=t.address('v_mars_objectcount');dirty=t.address('v_mars_objectdirty');pairs=t.address('v_mars_objectpairs');poses=t.address('v_mars_objectposes')
result=[];rand=random.Random(387);basecode=[]
for ring in(False,True):
 asm=f''' org $FFC780
 move.w $FFFFF5DE.w,${count:X}.l
 jsr (${t.address(os.environ['AA_QUEUE_LABEL']):X}).l
 lea ($FFFFF5E0).w,a1
 move.w (${count:X}).l,(a1)+
 move.w (${dirty:X}).l,(a1)+
 move.l (${pairs:X}).l,(a1)+
 move.l (${pairs+4:X}).l,(a1)+
 move.b 4(a0),(a1)+
 move.l #${t.address('TTZ_Return'):X},(a0)
 rts
'''
 (root/'TEMPfolder/queue-hook.asm').write_text(asm);r=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-','TEMPfolder/queue-hook.asm,TEMPfolder/queue-hook.bin'],capture_output=True);assert not r.returncode,r.stdout
 code=(root/'TEMPfolder/queue-hook.bin').read_bytes();assert len(code)<=128
 for i,v in enumerate(code):c.byte(0xc780+i,v)
 for case in range(1024):
  n=rand.randrange(129);dx=rand.randrange(-100,420);dy=rand.randrange(-160,390);frame=rand.randrange(4 if ring else 82);flags=rand.randrange(4);priority=rand.randrange(8)*128
  t.blank(c,o);t.long(c,o+12,t.address('Map_AAMesh' if ring else 'Map_AAObjects'));c.byte(o+4,0x44|flags);c.byte(o+7,rand.randrange(1,129));c.byte(o+0x26,rand.randrange(256));c.word(o+10,rand.choice([0,8,0x8000,0x8008]));c.byte(o+0x22,frame);c.word(o+8,priority)
  x=(c.word(0xf700)+dx)&65535;y=(c.word(0xf704)+dy)&65535;c.word(o+16,x);c.word(o+20,y)
  c.word(0xf5de,n);old=bytes(rand.randrange(256) for _ in range(6));old=(struct.pack('>HHH',x,y,0x1801 if case%4==0 else 0x8400|frame) if case%4<2 else old);at=(poses&65535)+n*6
  for i,v in enumerate(old):c.byte(at+i,v)
  t.long(c,o,0xffc780);c.run(1)
  result.append([ring,n,dx,dy,frame,flags,priority,old.hex(),[c.byte(0xf5e0+i) for i in range(13)],[c.byte(at+i) for i in range(6)]])
(root/'TEMPfolder'/('queue-vectors-'+os.environ.get('QUEUE_LABEL','test')+'.json')).write_text(json.dumps(result));print('VECTORS',len(result),flush=True);os._exit(0)

