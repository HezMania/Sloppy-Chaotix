"""Actual68000 FIFO-latched writer ABI and owned-lifecycle proof; no timing claim."""
import hashlib,itertools,json,os,re,struct,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]

def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c
 old=(R/'TEMPfolder/boss-ssz-panels-only.32x').read_bytes();listing=(R/'TEMPfolder/boss-ssz-panels-only.lst').read_text()
 def oldat(label):return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+label+':',listing,re.M)[1],16)
 ref=old[oldat('BPN_RecordExact'):oldat('BPN_ColdEntry')]
 for i,b in enumerate(ref):c.byte(0xa800+i,b)
 stem=R/f'TEMPfolder/full-record-executor-{os.getpid()}'
 stem.with_suffix('.asm').write_text(''' org $FFFFA600
 move.w #$2700,sr
Wait:move.w ($FFFFA3D0).w,d0
 cmp.w ($FFFFA3D2).w,d0
 beq.s Wait
 move.w d0,($FFFFA3DA).w
 movem.l ($FFFFA400).w,d0-d7/a0-a6
 move.w ($FFFFA3DE).w,ccr
 jsr (a5)
 movem.l d0-d7/a0-a6,($FFFFA500).w
 move.w sr,($FFFFA53C).w
 move.w ($FFFFA3DA).w,($FFFFA3D2).w
 bra.s Wait
''')
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa600+i,b)
 def call(target,regs=None,ccr=0):
  regs=regs or [0x11330000+i*0x10101 for i in range(15)];regs=list(regs);regs[13]=target
  for i,v in enumerate(regs):n.long(0xa400+i*4,v)
  c.word(0xa3de,ccr);token=(c.word(0xa3d0)+1)&65535;c.word(0xa3d0,token)
  for _ in range(3):
   c.run(1)
   if c.word(0xa3d2)==token:break
  assert c.word(0xa3d2)==token,('native stalled',hex(target))
  return [n.readlong(0xa500+i*4)for i in range(15)],c.word(0xa53c)
 pattern=bytes((i*37+11)&255 for i in range(768))
 def writer(target,index,change,flag,ccr):
  for i,b in enumerate(pattern):c.byte(0xc800+i,b)
  at=0xc800+index*6;n.long(at,0xfff41234 if change!='xy' else 0xfff51234);c.word(at+4,0xc426 if change!='model' else 0xc427)
  for i in range(8):c.byte(0xcfd0+i,255 if flag else 0)
  c.word(0xf590,index+1);c.word(0xf594,flag);c.word(0x7bf4,flag)
  regs=[0x11330000+i*0x10101 for i in range(15)];regs[0]=0xfff41234;regs[1]=index;regs[2]=0xc426;regs[10]=0xffff0000|at
  result,sr=call(target,regs,ccr)
  return result[:13]+result[14:],sr,bytes(c.byte(0xc800+i)for i in range(768)),bytes(c.byte(0xcfd0+i)for i in range(8)),c.word(0xf594)
 cases=0
 vectors={(idx,change,flag,ccr)for idx in range(128)for change in ('same','xy','model')for flag in (0,1)for ccr in (0,16)}
 vectors|={(idx,change,flag,ccr)for idx in (0,1,14,15,16,127)for change in ('same','xy','model')for flag in (0,1)for ccr in range(32)}
 for args in sorted(vectors):
  expected=writer(0xffffa800,*args);actual=writer(f.address('BPN_RecordExact'),*args)
  assert actual==expected,('writer ABI/payload/mask',args,actual[:2],expected[:2]);cases+=1
 ownership=0;enabled=0
 for enc,owner,mode,cfg,fifo,fault,blocked in itertools.product(range(9),(0,0x4250),(0,1,2),(0,1),(0,1),(0,1),(0,1)):
  c.byte(0xff8d,enc);c.word(0xf5aa,owner);c.word(0x7b82,mode);c.word(0x7bae,cfg);c.word(0x7bda,fifo);c.word(0x7bac,fault)
  n.long(0x7b8a,0xffff3c00 if blocked else 0);c.word(0x7b88,0);c.word(0x3c00,0);c.word(0x7b84,0x4567);c.word(0x7b86,0x1234)
  c.word(0x7bf4,1);c.word(0xf594,0)
  for i in range(8):c.byte(0xcfd0+i,0x5a)
  call(f.address('BPN_BeginNative'))
  valid=2<=enc<=7 and owner==0x4250 and mode==2 and cfg and fifo and not fault and not blocked
  assert c.word(0x7bf4)==int(bool(valid)),('latch ownership',enc,owner,mode,cfg,fifo,fault,blocked)
  assert bytes(c.byte(0xcfd0+i)for i in range(8))==bytes([255 if valid else 0x5a]*8)
  assert c.word(0xf594)==int(bool(valid))
  ownership+=1;enabled+=bool(valid)
 copies=0
 for count in (0,1,2,127,128):
  c.word(0x7bf4,1);c.word(0xf596,0);c.word(0xf590,count);c.word(0xf592,128)
  for i,b in enumerate(pattern):c.byte(0xc800+i,b)
  for i in range(8):c.byte(0xcfd0+i,255)
  regs=[0x11330000+i*0x10101 for i in range(15)];regs[8]=0xffff3c00
  call(f.address('BPN_CopyPoses'),regs)
  assert c.word(0x7bf4)==0 and c.word(0x3c20)==count
  assert bytes(c.byte(0x3c28+i)for i in range(8))==b'\xff'*8
  assert bytes(c.byte(0x3c64+i)for i in range(count*6))==pattern[:count*6]
  padded=(count+(count&1))*6
  if count:assert bytes(c.byte(0x3c64+count*6+i)for i in range(padded-count*6+4))==b'\0'*(padded-count*6+4)
  assert c.word(0xf594)==0 and bytes(c.byte(0xcfd0+i)for i in range(8))==b'\0'*8
  copies+=1
 lifecycle=[]
 for label in ('BPN_EndNative','BPN_SetDescriptor','BPN_Drain','BPN_ColdEntry'):
  c.word(0x7bf4,1);n.long(0x7b8a,0);c.word(0x7be6,0);n.long(0x7b92,0xffff3c00);c.byte(0xff8d,3);c.word(0xf5ac,0)
  regs=[0x11330000+i*0x10101 for i in range(15)];regs[8]=0xffff3c00;regs[9]=0xffffa900
  call(f.address(label),regs);assert c.word(0x7bf4)==0,('lifecycle clear',label);lifecycle.append(label)
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),writer_ABI_cases=cases,all128_records=True,all32_CCR_values=True,whole768_pose_bytes=True,exact_fallback=True,full_FIFO_conservative_masks=True,ownership_cases=ownership,valid_latches=enabled,sealed_payload_cases=copies,lifecycle_clears=lifecycle,performance_acceptance=False)
 (R/'32x/generated/test-boss-full-record-writer.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
