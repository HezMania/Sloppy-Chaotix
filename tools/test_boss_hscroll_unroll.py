"""Actual68000 constant boss H-scroll unroll parity, including Kai camera flags."""
import hashlib,itertools,json,os,re,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 old=(R/'TEMPfolder/boss-early-pump.32x').read_bytes();listing=(R/'TEMPfolder/boss-early-pump.lst').read_text()
 def oldat(n):return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+n+':',listing,re.M)[1],16)
 blob=old[oldat('CB_DeformNativeArena'):oldat('CB_PublishTerrainCamera')]
 assert len(blob)<0x400,len(blob)
 n=f.Native('auto',executor_address=0xa600);c=n.c
 for i,b in enumerate(blob):c.byte(0xa680+i,b)
 regions=[(0xf000,896),(0xa260,0x14),(0xf700,0x20),(0xf750,0x14)]
 def call(target,enc,x,y,initialized,dx,dy):
  c.byte(0x7d7c,0);c.byte(0x7d7b,0) # full-plane/column experiments have separate oracles
  c.byte(0xff8d,enc);n.long(0xf700,x<<16|0x1234);n.long(0xf704,y<<16|0x5678)
  n.long(0xa340,x<<16|0x2345);n.long(0xa350,y<<16|0x6789)
  n.long(0xa268,((x+dx)&65535)<<16|0x3456);n.long(0xa26c,((y+dy)&65535)<<16|0x789a);c.byte(0xa270,initialized)
  n.long(0xf708,0x12345678);n.long(0xf70c,0x23456789);c.word(0xf754,0xa55a)
  for i in range(896):c.byte(0xf000+i,0x5a)
  regs=[0x11330000+i*0x10101 for i in range(15)];regs[13]=target
  for i,v in enumerate(regs):n.long(0xa400+i*4,v)
  token=(c.word(0xa3d0)+1)&65535;c.word(0xa3d0,token)
  for _ in range(3):
   c.run(1)
   if c.word(0xa3d2)==token:break
  assert c.word(0xa3d2)==token
  return [n.readlong(0xa500+i*4)for i in range(15)],c.word(0xa53c)&31,[bytes(c.byte(a+i)for i in range(z))for a,z in regions]
 cases=0
 for enc,x,y,initialized,(dx,dy) in itertools.product((3,5,7),(0,96,0x200,0x3a0,0xfff0),(0,0x100,0x230),(0,1),((0,0),(-16,16),(16,-16))):
  reference,flags,data=call(0xffffa680,enc,x,y,initialized,dx,dy)
  actual,af,out=call(f.address('CB_DeformNativeArena'),enc,x,y,initialized,dx,dy)
  assert actual[:13]+actual[14:]==reference[:13]+reference[14:],('GPR',enc,x,y,initialized,dx,dy)
  assert af==flags,('CCR',enc,x,y,af,flags)
  assert out==data,('Source state/896scroll bytes',enc,x,y,initialized,dx,dy,[i for i,(a,b)in enumerate(zip(out,data))if a!=b])
  cases+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),reference_rom_sha256=hashlib.sha256(old).hexdigest(),cases=cases,all896bytes=True,allGPR_CCR_A1_D1=True,Kai_camera_and_scrollflags=True,performance_not_established=True)
 (R/'32x/generated/test-boss-hscroll-unroll.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
