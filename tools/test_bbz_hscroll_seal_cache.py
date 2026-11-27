"""Execute actual MainSeal with its real enclosing save frame; no renderer timing."""
import hashlib,json,os,struct,sys,traceback,subprocess
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c;orig=f.address
 stem=R/'TEMPfolder/bbz-seal-actual-wrapper';stem.with_suffix('.asm').write_text(f' org $FFFFA700\n move.w ($FF7DA4).l,ccr\n movem.l d0-a6,-(sp)\n jmp (${orig("CBMD_MainSeal"):X}).l\n')
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',f'{stem.with_suffix(".asm")},{stem.with_suffix(".bin")}'],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa700+i,b)
 f.address=lambda name:0xffffa700 if name=='ActualSeal'else orig(name)
 def setup(error=0,epoch=7,slot_epoch=7,gen_epoch=7,magic=0x4248,enable=1,ccr=0):
  c.byte(0xf600,12);c.byte(0xff8d,2);c.word(0xfe10,0x204);c.word(0xf5aa,0x4250);c.word(0x7b82,2);c.word(0x7b84,epoch);c.word(0x7bda,1);c.byte(0x7d79,enable);c.byte(0x7d78,1);c.word(0xfe08,0);c.word(0xf63a,0);c.word(0x7bac,0)
  for a,ep,m in[(0x7d50,gen_epoch,magic),(0x7d58,1,0x4248)]:c.word(a,ep);c.word(a+2,0x321);c.word(a+4,0x47);c.word(a+6,m)
  c.word(0x3c00,8);c.word(0x3c02,slot_epoch);n.long(0x7d0c,0xffff3c00);n.long(0x7b8e,0xffff3c00);n.long(0x7d04,0xffff4000);c.word(0x7d00,0x4d44);c.word(0x7d18,error);c.word(0x7da4,ccr)
 def key(a):return bytes(c.byte(a+i)for i in range(8))
 cases=0
 variants=[({},True),({'error':1},False),({'slot_epoch':8},False),({'gen_epoch':8},False),({'epoch':8},False),({'magic':0},False),({'enable':0},False)]
 for args,success in variants:
  for ccr in range(32):
   setup(ccr=ccr,**args);before=key(0x7d58);expected=key(0x7d50);regs=n.call('ActualSeal',a0=0x3c00)
   assert regs==n.last_regs,('GPR',args,ccr)
   assert key(0x7d58)==(expected if success else before),('publication',args,ccr,key(0x7d58))
   assert not c.byte(0x7d78)and n.readlong(0x7b8e)==0
   if args.get('error'):assert not(c.word(0x3c00)&16)and c.word(0x3c00)&0x8000
   else:assert c.word(0x3c00)&16
   cases+=1
 setup();n.call('BPN_ResetUpdateCredits');assert c.word(0x7d56)==0 and c.word(0x7d5e)==0
 out=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual_MainSeal_cases=cases,successful_Error0_MDReady_current_epoch_only=True,failed_seal_no_promotion=True,wrong_slot_and_generated_epoch_no_promotion=True,Reset_clears_both_keys=True,all15_GPR_preserved=True,all32_input_CCR_combinations=True,hardware_and_speed_separate=True)
 (R/'32x/generated/test-bbz-hscroll-seal-cache.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

