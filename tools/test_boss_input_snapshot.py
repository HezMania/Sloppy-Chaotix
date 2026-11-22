"""Actual 68000 input-shadow and immutable update-snapshot checks."""
import hashlib,itertools,json,os,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c;cases=0
 c.word(0xf5aa,0x4250);c.word(0x7b82,2)
 for p in range(256):
  held1=(p*73+11)&255;held2=(p*37+17)&255;q=p^0xa5
  c.word(0x7bd2,held1<<8|0x55);c.word(0x7bd4,held2<<8|0xaa)
  c.byte(0x7bd6,p);c.byte(0x7bd7,q);c.word(0x7bd8,0)
  result=n.call('BPN_InputBegin');assert result==n.last_regs,('Begin GPR',p)
  assert c.word(0xf604)==held1<<8|p and c.word(0xf606)==held2<<8|q
  assert c.byte(0x7bd6)==p&0x80 and c.byte(0x7bd7)==0 and c.word(0x7bd8)==1
  snapshot=(c.word(0xf604),c.word(0xf606))
  # Pending hardware edges may arrive while simulation owns the prior sample.
  c.word(0x7bd2,(held1^255)<<8|0x10);c.word(0x7bd4,(held2^255)<<8|0x20)
  c.byte(0x7bd6,(p&0x80)|0x10);c.byte(0x7bd7,0x20)
  assert snapshot==(c.word(0xf604),c.word(0xf606))
  result=n.call('BPN_InputEnd');assert result==n.last_regs,('End GPR',p)
  assert c.word(0xf604)==(held1^255)<<8|((p&0x80)|0x10)
  assert c.word(0xf606)==(held2^255)<<8|0x20 and not c.word(0x7bd8)
  n.call('BPN_InputBegin');assert c.byte(0xf605)==(p&0x80)|0x10 and c.byte(0xf607)==0x20
  n.call('BPN_InputEnd');n.call('BPN_InputBegin')
  assert c.byte(0xf605)==p&0x80 and c.byte(0xf607)==0,'Action edge replayed'
  cases+=1
 patterns=(set(),{0},{1},{8},{3},{4},{5},{6},{7},{0,1,8,3},{4,6},{5,7})
 hardware=0
 for buttons,buttons2,active in itertools.product(patterns,patterns,(0,1)):
  c.buttons=set(buttons);c.buttons2=set(buttons2);c.run(2)
  c.word(0xf604,0x5a00);c.word(0xf606,0xa500);n.call('ReadJoypads')
  expected=(c.word(0xf604),c.word(0xf606))
  c.word(0x7bd2,0x5a00);c.word(0x7bd4,0xa500)
  c.byte(0x7bd6,4);c.byte(0x7bd7,8);c.word(0x7bd8,active)
  c.word(0xf604,0x1234);c.word(0xf606,0x5678)
  n.call('BPN_ReadJoypads')
  assert (c.word(0x7bd2),c.word(0x7bd4))==expected,('Physical hardware parity',buttons,buttons2,active,expected,(c.word(0x7bd2),c.word(0x7bd4)))
  assert c.byte(0x7bd6)==(expected[0]&255)|4 and c.byte(0x7bd7)==(expected[1]&255)|8
  if active:assert (c.word(0xf604),c.word(0xf606))==(0x1234,0x5678),'IRQ changed update-owned sample'
  else:assert (c.word(0xf604),c.word(0xf606))==((expected[0]&0xff00)|((expected[0]&255)|4),(expected[1]&0xff00)|((expected[1]&255)|8))
  hardware+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),snapshot_cases=cases,actual_controller_hardware_cases=hardware,both_ports=True,begin_end_all_GPRs=True,action_edges_consumed_once=True,start_retained_for_pause=True,active_snapshot_unchanged_during_irq_reader=True,NTSC_speed_not_established=True)
 (R/'32x/generated/test-boss-input-snapshot.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)


