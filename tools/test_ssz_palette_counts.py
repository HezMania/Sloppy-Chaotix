"""Actual 68000 retail queued-count vs inclusive-load palette API checks."""
import hashlib,json,os,subprocess
from pathlib import Path
import test_spring2 as em
R=Path(__file__).resolve().parents[1]
def main():
 n=em.Native('auto',executor_address=0xa600);c=n.c;addr=em.address
 stem=R/'TEMPfolder/palette-count-wrapper'
 stem.with_suffix('.asm').write_text(f""" org $FFFFA800
 movem.l d0-d1/a0,-(sp)
 moveq #0,d0
 move.w ($FFFFA700).w,d0
 moveq #0,d1
 move.w ($FFFFA702).w,d1
 lea ($FFFFA900).w,a0
 tst.w ($FFFFA704).w
 bne.s load
 jsr (${addr('CB_QueuePalette'):X}).l
 bra.s done
load:
 jsr (${addr('CB_LoadPalette'):X}).l
done:
 movem.l (sp)+,d0-d1/a0
 rts
""")
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',f'{stem.with_suffix(".asm")},{stem.with_suffix(".bin")}'],capture_output=True);assert p.returncode==0,p.stdout+p.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa800+i,b)
 em.address=lambda label:0xffffa800 if label=='CountWrapper' else addr(label)
 cases=[]
 def pal(i):return 0x9d00+i*2 if i<128 else 0x9cc0+(i-128)*2
 c.byte(0xff8d,3)
 for inclusive in (0,1):
  for first in (0,110,111,120,121,127,128,158):
   for count in (0,1,2,10,16):
    for i in range(160):c.word(pal(i),0x5555)
    for i in range(20):c.byte(0x9ca0+i,0)
    for i in range(18):c.word(0xa900+i*2,(i*0x421+0x12)&0x7fff)
    c.word(0xa700,first);c.word(0xa702,count);c.word(0xa704,inclusive)
    regs=n.call('CountWrapper');assert regs==n.last_regs,('registers',inclusive,first,count)
    end=min(160,first+count+inclusive)
    for i in range(160):
     expected=0x5555
     if first<=i<end:
      expected=((i-first)*0x421+0x12)&0x7fff
      if i!=121:expected|=0x8000
     assert c.word(pal(i))==expected,('palette count',inclusive,first,count,i,hex(c.word(pal(i))),hex(expected))
     dirty=bool(c.byte(0x9ca0+i//8)&(1<<(i&7)));assert dirty==(first<=i<end),('dirty',i)
    cases.append((inclusive,first,count))
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual_68000_cases=len(cases),queued_zero_noop=True,queued_exact_count=True,load_inclusive_count=True,color121_priority_preserved=True,pending_mask_exact=True,all_GPR_preserved=True)
 (R/'TEMPfolder/ssz-final-palette-count-proof.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))
if __name__=='__main__':main()
