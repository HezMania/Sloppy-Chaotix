"""Actual native AA full-row direct/captured GPR, latch and owned-byte parity."""
import hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]

def main():
 n=f.Native('auto');c=n.c
 def mem(a,z):return bytes(c.byte(a+i)for i in range(z))
 def call(regs):
  for i,v in enumerate(regs):n.long(0xa400+i*4,v)
  token=(c.word(0xa3d0)+1)&65535;c.word(0xa3d0,token)
  for _ in range(4):
   c.run(1)
   if c.word(0xa3d2)==token:break
  assert c.word(0xa3d2)==token,'AA row call stalled'
  return [n.readlong(0xa500+i*4)for i in range(15)],c.word(0xa53c)
 c.byte(0xff8d,4);c.byte(0xff9f,1);c.byte(0x7d7e,1)
 stub=n.image[f.address('AA_ROMDMAStub'):f.address('AA_ROMDMAStubEnd')]
 for i,b in enumerate(stub):c.byte((f.address('v_aa_romdma_stub')&65535)+i,b)
 layout=f.address('v_lvllayout')&65535;c.word(layout+2,4);c.word(layout+6,16)
 rows=[]
 for act in range(5):
  c.byte(0xfe11,act)
  for row in(-32768,-17,0,16,255,2032,32767):
   c.word(0x1004,0x101)
   regs=[(0x13579bdf+i*0x1020304)&0xffffffff for i in range(15)]
   regs[4]=0xabcd0000|(row&65535);regs[11]=0xffff1000;regs[12]=0xffff0000|layout+10
   regs[13]=f.address('AA_DrawFullBackgroundRow')
   c.word(0x7d00,0);direct,sr=call(regs);latch=c.word(0xf640)
   assert direct[0]==1,(act,row,'Unsupported reference')
   n.call('BP_MD_Begin',a0=0x3c00)
   captured,csr=call(regs)
   assert captured==direct,(act,row,[(i,hex(a),hex(b))for i,(a,b)in enumerate(zip(direct,captured))if a!=b])
   assert csr==sr,(act,row,'SR',hex(sr),hex(csr))
   assert c.word(0xf640)==latch and not c.word(0x7d18)
   assert c.word(0x4000)==256 and c.word(0x4002)==2
   if direct[8]>>24==255:assert mem(0x4008,256)==mem(direct[8]&65535,256)
   # ROM source payload is checked independently from the returned source A0.
   ptr=direct[8]&0xffffff
   if ptr<len(n.image):assert mem(0x4008,256)==n.image[ptr:ptr+256]
   n.call('BP_MD_End');assert c.word(0x3c0c)==0x508
   rows.append(dict(act=act,row=row,all_GPR_SR_and_latch_equal=True,owned_bytes=256))
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),cases=rows,performance_verified=False)
 (R/'32x/generated/test-boss-aa-row-capture.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)

if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
