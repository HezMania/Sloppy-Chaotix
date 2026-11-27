"""Actual68000 copy16 capture ABI/record parity against immutable B9E6."""
import hashlib,itertools,json,os,re,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
# Diagnostic-only FF7D80..7DA7; production BBZ keys own FF7D50..7D77.
from boss_diagnostic_scratch import seed_canaries, check_canaries
def main():
 old=(R/'TEMPfolder/boss-early-ready.32x').read_bytes();lst=(R/'TEMPfolder/boss-early-ready.lst').read_text()
 def at(n):return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+n+':',lst,re.M)[1],16)
 blob=old[at('CBMD_Capture'):at('CBMD_Register')];assert len(blob)<0x80
 n=f.Native('auto',executor_address=0xa600);c=n.c;seed_canaries(c)
 for i,b in enumerate(blob):c.byte(0xa680+i,b)
 stem=R/f'TEMPfolder/capture-ccr-{os.getpid()}';stem.with_suffix('.asm').write_text(' org $FFFFA700\n move.w ($FF7DA4).l,ccr\n jmp (a6)\n')
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',f'{stem.with_suffix(".asm")},{stem.with_suffix(".bin")}'],capture_output=True);assert not p.returncode
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa700+i,b)
 for i in range(4538):c.byte(0x1000+i,(i*73+19)&255)
 def call(target,length,offset,ccr):
  for i in range(0x1204):c.byte(0x3bfe+i,0xa5)
  n.long(0x7d04,0xff3c40+offset);n.long(0x7d08,0xff4e00);c.word(0x7d18,0);c.word(0x7da4,ccr)
  regs=[0x11330000+i*0x10101 for i in range(15)];regs[1]=length;regs[2]=0x7c000003;regs[3]=2;regs[8]=0xff1000;regs[13]=0xffffa700;regs[14]=target
  for i,v in enumerate(regs):n.long(0xa400+i*4,v)
  token=(c.word(0xa3d0)+1)&65535;c.word(0xa3d0,token)
  for _ in range(3):
   c.run(1)
   if c.word(0xa3d2)==token:break
  assert c.word(0xa3d2)==token
  assert n.readlong(0xa538)==target, 'A6 preservation'
  return [n.readlong(0xa500+i*4)for i in range(14)],c.word(0xa53c)&31,n.readlong(0x7d04),c.word(0x7d18),bytes(c.byte(0x3bfe+i)for i in range(0x1204))
 cases=0
 for length,offset,ccr in itertools.product((0,1,2,4,6,8,14,15,16,17,18,30,32,80,128,640,4536,4538),(0,16),(0,0x10,0xf,0x1f)):
  ref=call(0xffffa680,length,offset,ccr);actual=call(f.address('CBMD_Capture'),length,offset,ccr)
  assert actual==ref,('Capture ABI/record mismatch',length,offset,ccr,[i for i,(a,b)in enumerate(zip(ref,actual))if a!=b])
  cases+=1
 check_canaries(c)
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),reference_sha256=hashlib.sha256(old).hexdigest(),actual_cpu_cases=cases,all_GPR_CCR=True,all_owned_bytes_and_canaries=True,atomic_overflow=True,odd_lengths_preserve_legacy_contract=True,performance_verified=False)
 (R/'32x/generated/test-boss-capture-copy.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
