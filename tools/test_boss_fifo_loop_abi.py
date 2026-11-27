"""Actual68000 old/new FIFO-loop ABI with deterministic memory-mapped IO.
Complements actualSH2 payload/IRQ proofs; this is correctness, not timing.
"""
import hashlib,itertools,json,os,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c
 old=(R/'TEMPfolder/fifo-loop-reference.asm').read_text();new=(R/'32x/boss-fifo-native.asm').read_text()
 # Architectural policy is explicit: RV0 executes from the fixed88mirror;
 # historical low-ROM candidates require RV1. Compare both loop references
 # under that same policy without normalizing any returned data or flags.
 rv=0 if 0x880000<=f.address('BPN_FifoStep')<0x900000 else 1
 assert old.count(' clr.b ($A15107).l')==2 and old.count(' move.b #4,($A15107).l')==1
 old=old.replace(' clr.b ($A15107).l',f' move.b #{rv},($A15107).l').replace(' move.b #4,($A15107).l',f' move.b #{4|rv},($A15107).l')
 assert new.count(f' move.b #{rv},($A15107).l')==2 and new.count(f' move.b #{4|rv},($A15107).l')==1,('DREQ source policy does not match candidate CPU map',rv)
 def code(s,prefix):
  return s.replace('BPN_FifoBegin:',prefix+'Begin:').replace('BPN_FifoStep:',prefix+'Step:').replace('($A1512A).l','($FFFFB800).l').replace('($A15112).l','($FFFFB820).l').replace('($C00008).l','($FFFFB810).l').replace('($A15107).l','($FFFFB830).l')
 stem=R/f'TEMPfolder/fifo-loop-abi-{os.getpid()}'
 stem.with_suffix('.asm').write_text('\n'.join((R/'32x/boss-pipeline-native-abi.asm').read_text().splitlines()[1:-1])+'\n org $FFFFA800\n'+code(old,'Old')+'\n org $FFFFB000\n'+code(new,'New')+'''\n org $FFFFB600
 move.w ($FFFFB902).l,sr
 jsr OldStep
 rts
 org $FFFFB620
 move.w ($FFFFB902).l,sr
 jsr NewStep
 rts
''')
 r=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not r.returncode,r.stdout+r.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa800+i,b)
 lookup=f.address;f.address=lambda x:dict(OldLoop=0xffffb600,NewLoop=0xffffb620).get(x,lookup(x) if x not in('OldLoop','NewLoop')else 0)
 cases=0
 for phase,ready,hv,full,budget,words,cursor,x in itertools.product((0,1,2,3),(0,8),(0,219,220,255),(0,128),(1,2,0),(4,12,384),(0,4),(0,16)):
  if cursor>words:continue
  outputs=[]
  for label in('OldLoop','NewLoop'):
   for a in range(0x7bdc,0x7bee,2):c.word(a,0)
   n.long(0x7bdc,0 if phase==0 else 0xffff3c00);c.word(0x3c00,2|ready);c.word(0x3c02,7);c.word(0x3c04,41)
   c.word(0x7be0,cursor);c.word(0x7be2,words);c.word(0x7be6,phase);c.word(0x7be8,41);c.word(0x7bea,7);c.word(0x7bec,budget);c.word(0x7bce,0x600b);c.word(0x7bac,0)
   c.word(0xb800,0x600b if phase==1 else 0x600d);c.byte(0xb810,hv);c.byte(0xb815,full);c.word(0xb820,0xabcd);c.byte(0xb830,4|rv);c.word(0xb902,0x2700|x)
   for i in range(388):c.word(0x3c64+i*2,(i*173+19)&65535)
   regs=n.call(label);assert regs[1:]==n.last_regs[1:],('GPR',label,phase,ready,hv,full,budget,words,cursor,x)
   assert (c.byte(0xb830)&1)==rv,('RV mapping policy changed',label,phase,rv)
   outputs.append((regs[0],n.sr,bytes(c.byte(0x7bdc+i)for i in range(18)),c.word(0x7bce),c.word(0x7bac),c.word(0xb820),c.byte(0xb830)))
  assert outputs[0]==outputs[1],('old/new mismatch',phase,ready,hv,full,budget,words,cursor,x,outputs)
  cases+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual68000_cases=cases,all15GPR_except_return_D0_preserved=True,fullSR_X_and_return_parity=True,phase0_1_2_3=True,NativeReady_both=True,HV0_219_220_255=True,FIFO_full_both=True,budget1_2_default96=True,cursor_and_terminal_and_payload_exit_parity=True,deterministic_RAM_IO=True,runtime_RV=rv,RV_explicit_in_both_loop_references=True,actualSH2_required_separately=True,performance_not_established=True)
 (R/'32x/generated/test-boss-fifo-loop-abi.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
