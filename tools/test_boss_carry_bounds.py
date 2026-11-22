"""Selected SSZ carry bounds: exact ADD flags/registers and both active proxies."""
import hashlib,itertools,json,os,sys,traceback
from pathlib import Path
import test_spring2 as f
ROOT=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xA600);c=n.c
 for i,v in enumerate(bytes.fromhex('D1A80008D3A8000C4E75')):c.byte(0xA680+i,v)
 def call(target,actor,dx,dy):
  regs=[0x11330000+i*0x10101 for i in range(15)];regs[0]=dx&0xffffffff;regs[1]=dy&0xffffffff;regs[8]=0xffff0000|actor;regs[13]=target
  for i,v in enumerate(regs):n.long(0xa400+i*4,v)
  token=(c.word(0xa3d0)+1)&65535;c.word(0xa3d0,token)
  for _ in range(3):
   c.run(1)
   if c.word(0xa3d2)==token:break
  assert c.word(0xa3d2)==token
  return[n.readlong(0xa500+i*4)for i in range(15)],c.word(0xa53c)&31
 total=0
 for actor,locked,inactive,encounter in itertools.product((0xa280,0xa2c0),(0,1),(0,1),(2,3,4)):
  c.byte(0xff8d,encounter);c.byte(f.address('f_lockscreen')&65535,locked);c.word(0xf728,96);c.word(0xf72a,96)
  right=(392 if locked else 456)<<16;left=112<<16
  for x,dx,dy in ((left-0x8000,-0x20000,0),(left,0x20000,0),(right,0x20000,0),(right+0x8000,-0x1000,0),(right+0x8000,0,0x20000),(right-0x8000,0x20000,-0x20000)):
   c.byte(actor+5,32 if inactive else 0);n.long(actor+8,x);n.long(actor+12,0x1500000);n.long(actor+0x18,0xfffd0000)
   original,flags=call(0xffffa680,actor,dx,dy);expected_x=n.readlong(actor+8);expected_y=n.readlong(actor+12)
   if encounter==3 and dx and not inactive:expected_x=min(right,max(left,expected_x))
   n.long(actor+8,x);n.long(actor+12,0x1500000)
   actual,actual_flags=call(f.address('CB_ShiftPlayer'),actor,dx,dy)
   assert actual[:13]+actual[14:]==original[:13]+original[14:],(actor,encounter,'register contract')
   assert actual_flags==flags,(actor,encounter,'ADD flags',flags,actual_flags)
   assert n.readlong(actor+8)==expected_x and n.readlong(actor+12)==expected_y,(actor,encounter,hex(x),hex(dx),hex(n.readlong(actor+8)),hex(expected_x))
   assert n.readlong(actor+0x18)==0xfffd0000
   total+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),cases=total,both_proxies=True,original_ADD_CCR_preserved=True,registers_preserved=True,velocity_unchanged=True,nonSSZ_and_inactive_and_vertical_only_unchanged=True,performance_not_established=True)
 (ROOT/'32x/generated/test-boss-carry-bounds.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)


