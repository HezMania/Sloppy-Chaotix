"""Actual68000 Hscroll sealed-cache ABI/owned-record proof; no speed claim."""
import os,sys,json,struct,traceback,hashlib
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c;orig=f.address
 code=bytes.fromhex('44f900ff7da4')+struct.pack('>HI',0x4ef9,orig('CBMD_HScroll'))
 for i,b in enumerate(code):c.byte(0xa700+i,b)
 f.address=lambda name:0xffffa700 if name=='ScrollStub'else orig(name)
 def setup(hit,ccr,epoch=7,sealed_epoch=7,magic=0x4248,enable=1,fifo=1,owner=0x4250):
  c.byte(0xf600,12);c.byte(0xff8d,2);c.word(0xfe10,0x204);c.word(0xf5aa,owner);c.word(0x7b82,2);c.word(0x7b84,epoch);c.word(0x7bda,fifo);c.byte(0x7d79,enable);c.byte(0x7d78,hit);c.word(0xfe08,0);c.word(0xf63a,0)
  for a,ep in[(0x7d50,7),(0x7d58,sealed_epoch)]:
   c.word(a,ep);c.word(a+2,0x321);c.word(a+4,0x47);c.word(a+6,magic)
  n.long(0x7d0c,0xffff3c00);n.long(0x7d04,0xffff4000);n.long(0x7d08,0xffff4e00);c.word(0x7d00,0x4d44);c.word(0x7d10,2);c.word(0x7d18,0);c.word(0x7d7e,0);c.word(0xa3dc,ccr);c.word(0x7da4,ccr)
  for i in range(896):c.byte(0xcc00+i,(i*53+11)&255)
  for i in range(904):c.byte(0x4000+i,0xa5)
  c.word(0xf640,0xbeef)
 def call():
  regs=n.call('ScrollStub');return regs,n.sr,n.readlong(0x7d04),bytes(c.byte(0x3c0e+i)for i in range(8)),c.word(0xf640),bytes(c.byte(0x4000+i)for i in range(904))
 cases=0
 for ccr in range(32):
  setup(0,ccr);full=call();setup(1,ccr);reuse=call()
  assert full[0]==reuse[0]and full[1]==reuse[1]and full[3:5]==reuse[3:5],(ccr,'ABIorDMA/latch',full[:5],reuse[:5])
  assert full[2]==0xffff4388 and reuse[2]==0xffff4000 and reuse[5]==bytes([0xa5])*904
  assert full[5][:8]==bytes.fromhex('038000027c000003')
  cases+=1
 for args in[{'epoch':8},{'sealed_epoch':8},{'magic':0},{'enable':0},{'fifo':0}]:
  setup(1,0,**args);got=call();assert got[2]==0xffff4388,args;cases+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual_CPU_cases=cases,all32_CCR_X=True,all15_GPR=True,retained_DMA_literals_and_software_latch=True,unchanged_record_bytes_on_hit=True,wrong_epoch_invalid_key_disabled_and_nonFIFO_force_capture=True,hardware_and_speed_separate=True)
 (R/'32x/generated/test-bbz-hscroll-capture-cache.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
