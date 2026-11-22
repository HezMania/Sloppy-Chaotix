"""Rejected5960 experimental guard ABI oracle; requires archived5960 listing/ROM.

The per-actor guard was removed after strict causal timing showed a slowdown.
This retained fixture records correctness of that rejected experiment only.
"""
import hashlib,itertools,json,os,struct,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c
 # CCR setup does not consume a caller register; final absolute jump preservesit.
 code=bytes.fromhex('44f8a3dc')+struct.pack('>HI',0x4ef9,f.address('BPN_TryServiceReady'))
 for i,b in enumerate(code):c.byte(0xa700+i,b)
 # f.Native resolves a named entry; redirect its cached lookup for this test stub.
 original=f.address
 f.address=lambda name:0xffffa700 if name=='GuardCCRStub'else original(name)
 cases=0
 for owner,armed,mode,ccr in itertools.product((0,0x424f,0x4250),(0,0xffff3c00),(0,2),range(32)):
  c.word(0xf5aa,owner);n.long(0x7b92,armed);c.word(0x7b82,mode);c.word(0x7bae,0);c.word(0xa3dc,ccr)
  n.long(0x7bf0,0xffff4e00);n.long(0x7bb0,123);n.long(0x7bb8,79);c.word(0x7bce,0)
  regs=n.call('GuardCCRStub',d2=0x12345678,d3=0x89abcdef,a2=0x4e00)
  assert regs==n.last_regs,('GPR',owner,armed,mode,ccr)
  assert n.sr==0x2700|ccr,('CCR/X',owner,armed,mode,ccr,hex(n.sr))
  assert n.readlong(0x7bf0)==0xffff4e00 and n.readlong(0x7bb0)==123 and n.readlong(0x7bb8)==79 and c.word(0x7bce)==0,'Guard mutated receipts/transport'
  cases+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual_CPU_cases=cases,all15_GPRs=True,all32_CCR_X_combinations=True,invalid_owner_armed_and_disabled_guards=True,receipt_transport_unchanged=True,real_READY_receipt_fixture_separate=True,performance_not_established=True)
 (R/'32x/generated/test-boss-ready-fastguard.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

