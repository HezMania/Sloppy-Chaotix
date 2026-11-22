"""Actual68000 BBZ redraw-only DrawBlock adapter ABI and packet oracle."""
import hashlib,itertools,json,os,struct,subprocess,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c
 stem=R/'TEMPfolder/bbz-drawblock-abi';base=0xffffa700
 def stub(target):return f''' move.l ($FFFFA3E0).w,d0
 move.l ($FFFFA3E4).w,d2
 move.l ($FFFFA3E8).w,d7
 lea ($FFFFA240).w,a5
 lea ($FFFFA244).w,a6
 move.w ($FFFFA3DC).w,ccr
 jmp (${f.address(target):X}).l
'''
 stem.with_suffix('.asm').write_text(f' org ${base:X}\nRefStub:\n'+stub('DrawBlock')+'CapStub:\n'+stub('CBMD_BBZDrawBlock'))
 q=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))+',,'+str(stem.with_suffix('.lst'))],capture_output=True);assert not q.returncode,q.stdout+q.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa700+i,b)
 import re
 listing=stem.with_suffix('.lst').read_text();labels={x:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+x+':',listing,re.M)[1],16)for x in('RefStub','CapStub')}
 original=f.address;f.address=lambda name:labels[name]if name in labels else original(name)
 c.byte(0xff8d,2);c.byte(0x7d7e,1);c.word(0x7d1e,0);cases=fallback=0
 for flip,cmd,delta,stride,ccr in itertools.product(range(4),(0,0x007f03ff,0xffff3fff,0x00008000),(0x800000,0xffffffff,0x80000000),(2,0x80),range(32)):
  words=((0,0,0,0),(0x8000,1,0x7ff,0xffff),(0x123,0x4567,0x89ab,0xcdef),(0xffff,0xffff,0,0))[ccr&3]
  c.byte(0xa200,flip<<2)
  for i,w in enumerate(words):c.word(0xa210+i*2,w)
  n.long(0xa3e0,cmd);n.long(0xa3e4,0x4000 if cmd&1 else 0x6000);n.long(0xa3e8,delta);c.word(0xa3dc,ccr)
  ref=n.call('RefStub',a0=0xa200,a1=0xa210);sr=n.sr
  n.call('BP_MD_Begin',a0=0x3c00);c.word(0x7d10,stride)
  cap=n.call('CapStub',a0=0xa200,a1=0xa210)
  assert cap==ref and n.sr==sr,('GPR/SR',flip,hex(cmd),hex(delta),stride,ccr,ref,cap,hex(sr),hex(n.sr))
  combined=(cmd&0xffff0000)|((cmd|(0x4000 if cmd&1 else 0x6000))&65535)
  top=((combined&65535)<<16)|(combined>>16)
  tiles=[words[((1-y if flip&2 else y)*2)+(1-x if flip&1 else x)]^((0x800 if flip&1 else 0)|(0x1000 if flip&2 else 0))for y in range(2)for x in range(2)]
  expected=struct.pack('>HHI2HHHI2H',4,stride,top,*tiles[:2],4,stride,(top+delta)&0xffffffff,*tiles[2:])
  actual=bytes(c.byte(0x4000+i)for i in range(24))
  assert actual==expected,('Owned rows',flip,expected.hex(),actual.hex())
  assert n.readlong(0x7d04)&0xffffff==0xff4018
  cases+=1
  if cmd==0 and delta==0x800000 and stride==2:
   n.long(0x7d00,0);got=n.call('CapStub',a0=0xa200,a1=0xa210)
   assert got==ref and n.sr==sr,('Inactive fallback',flip,ccr);fallback+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual_CPU_capture_cases=cases,inactive_fallback_cases=fallback,
  all_four_flips=True,all32_CCR_X_values=True,command_wrap_and_add_carry=True,strides=[2,128],all15_GPRs_and_full_SR_exact=True,
  both_owned_four_byte_rows_exact=True,scratch='FF7D38..FF7D3F',physical_hardware_proof_separate=True,performance_acceptance=False)
 (R/'TEMPfolder/test-bbz-redraw-block-capture.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();os._exit(1)
