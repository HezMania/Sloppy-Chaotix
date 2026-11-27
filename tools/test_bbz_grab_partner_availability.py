"""Actual source grab: dying/removed followers must not become claw prizes.

Functional CPU calls only; no timing conclusion. The real source descent,
tuple constructor and HoldPlayer adapter run unmodified from fixture inputs.
"""
import hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_spring2 as f

def main():
 n=f.Native('auto',executor_address=0xA600);c=n.c
 grab=0x9C80;root=0x9B00
 shim=bytes.fromhex('2f0e4df9ffff9c804eb9')+struct.pack('>I',f.address('CB_sub_8B36F8'))+bytes.fromhex('2c5f4e75')
 for i,b in enumerate(shim):c.byte(0xA680+i,b)
 lookup=f.address;f.address=lambda name:0xFFFFA680 if name=='TestGrab' else lookup(name)
 rows=[]
 for encounter in (2,4):
  for present,routine in ((False,2),(True,2),(True,4),(True,6),(True,8)):
   for actor in(f.P,f.Q):n.actor(actor,1000,800)
   n.long(f.Q,lookup('DisplaySprite') if present else 0);c.byte(f.Q+5,routine)
   c.byte(0xFF8D,encounter);c.word(0xA240,f.P);c.word(0xA242,f.Q)
   for a in range(0xA280,0xA300):c.byte(a,0)
   n.call('CB_SyncPlayers')
   linked=bool(c.byte(0xA245)&1)
   expected=present and (encounter!=2 or routine<6)
   held=None;phase=None
   if encounter==2:
    for a in range(grab,grab+64):c.byte(a,0)
    for a in range(root,root+64):c.byte(a,0)
    c.word(0x9E80,root)
    c.word(lookup('CB_PartnerPointer')&65535,0xA2C0)
    n.long(grab+0x10,0x01FF9E84);c.word(grab+0x18,0x50);c.word(grab+0x1A,0x38)
    c.word(grab+0xC,0x400);c.byte(grab+0x25,2)
    n.call('TestGrab')
    held=c.byte(0xA2C7)==0xE;phase=c.byte(grab+0x25)
   rows.append(dict(encounter=encounter,present=present,routine=routine,linked=linked,expected_linked=expected,held=held,phase=phase))
 failures=[r for r in rows if r['linked']!=r['expected_linked'] or
  (r['encounter']==2 and (r['held']!=r['expected_linked'] or r['phase']!=(4 if r['expected_linked'] else 8)))]
 report=dict(rom_sha256=hashlib.sha256(n.image).hexdigest(),cases=rows,failures=failures,timing_not_tested=True)
 (f.ROOT/'32x/generated/test-bbz-grab-availability.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps(report),flush=True);assert not failures,failures

if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
