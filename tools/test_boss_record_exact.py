"""Actual68000 record writer ABI, exact pose and changed-pair tracking."""
import hashlib,json,os,re,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 old=(R/'TEMPfolder/boss-early-pump.32x').read_bytes();listing=(R/'TEMPfolder/boss-early-pump.lst').read_text()
 def oldat(n):return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+n+':',listing,re.M)[1],16)
 reference=old[oldat('EB_Record'):oldat('EB_QueueLostRing')]
 n=f.Native('auto',executor_address=0xa600);c=n.c
 for i,b in enumerate(reference):c.byte(0xa680+i,b)
 def call(target,count,enc,change):
  c.word(0x7bf4,0) # This fixture selects the exact/delta writer, not owned FIFO.
  c.byte(0xff8d,enc);c.word(0xf590,count);c.word(0xf594,0)
  for i in range(8):c.byte(0xcfd0+i,0)
  if count<128:
   at=0xc800+count*6;n.long(at,0xfff41234 if change!='xy' else 0xfff51234);c.word(at+4,0xc426 if change!='model' else 0xc427)
  regs=[0x11330000+i*0x10101 for i in range(15)];regs[2]=0xc426;regs[4]=0xfff4;regs[5]=0x1234;regs[13]=target
  for i,v in enumerate(regs):n.long(0xa400+i*4,v)
  token=(c.word(0xa3d0)+1)&65535;c.word(0xa3d0,token)
  for _ in range(3):
   c.run(1)
   if c.word(0xa3d2)==token:break
  assert c.word(0xa3d2)==token
  return [n.readlong(0xa500+i*4)for i in range(15)],c.word(0xa53c)&31,bytes(c.byte(0xcfd0+i)for i in range(8)),c.word(0xf590)
 cases=0
 for enc in range(8):
  for count in (range(129) if os.environ.get('BOSS_RECORD_ALL_SLOTS')=='1' else (0,1,2,14,15,16,17,63,64,126,127,128)):
   for change in ('same','xy','model'):
    expected,flags,_,ec=call(0xffffa680,count,enc,change)
    actual,af,mask,ac=call(f.address('EB_Record'),count,enc,change)
    assert actual[:13]+actual[14:]==expected[:13]+expected[14:],('GPR',enc,count,change,actual,expected)
    assert af==flags,('CCR',enc,count,change,af,flags)
    assert ac==ec
    if count<128:
     at=0xc800+count*6;assert n.readlong(at)==0xfff41234 and c.word(at+4)==0xc426
     if enc>=2:
      wanted=bytearray(8)
      if change!='same':wanted[(count//2)//8]|=1<<((count//2)&7)
      assert mask==wanted,('Exact pair bits',enc,count,change,mask.hex(),wanted.hex())
    cases+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),reference_rom_sha256=hashlib.sha256(old).hexdigest(),cases=cases,all128_slots=os.environ.get('BOSS_RECORD_ALL_SLOTS')=='1',original_registers_and_CCR=True,exact_pose_bytes=True,newboss_changed_pairs_only=True,Egg1_original_path=True,performance_not_established=True)
 (R/'32x/generated/test-boss-record-exact.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
