"""Actual68000 LatePump predicate ownership table; no performance claim."""
import hashlib,itertools,json,os,struct,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c;cases=0
 for state,epoch in itertools.product(range(1024),(0,7,8)):
  for base in(0x3c00,0x4e00):
   c.word(base,state);c.word(base+2,epoch);c.word(0x7b84,7)
   before=bytes(c.byte(base+i)for i in range(64))
   regs=n.call('BPN_LateWorkWaiting',a0=base)
   descriptor=(state&(2|4|64|128|0x8000))==2
   ready=(state&(4|16|64|128|0x8000))==(4|16) and epoch==7
   assert regs[0]==int(descriptor or ready),(hex(state),epoch,regs[0])
   assert regs[1:]==n.last_regs[1:],('GPR',state,epoch)
   assert before==bytes(c.byte(base+i)for i in range(64)),'Predicate mutated slot'
   cases+=1
 for state in(0x8000,0x8014,0x8016,0x8034,0xffff):
  c.word(0x3c00,state);c.word(0x3c02,7)
  assert n.call('BPN_LateWorkWaiting',a0=0x3c00)[0]==0
  cases+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual_CPU_cases=cases,
  no_wait_uncaptured_MD=True,matching_epoch_required_for_captured_frame=True,
  armed_presented_failed_rejected=True,other_GPRs_and_slot_unchanged=True,
  actual_COMM_test_separate=True,performance_acceptance=False)
 p=R/'TEMPfolder/test-boss-latepump-predicate.json';p.write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();os._exit(1)
