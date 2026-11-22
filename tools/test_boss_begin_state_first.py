"""Actual68000 state-first BeginUpdate parity; isolated producer effects, real selectors/credits/input."""
import hashlib,itertools,json,os,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c
 src=(R/'32x/boss-pipeline-native.asm').read_text();new=src[src.index('BPN_BeginUpdate:'):src.index('BPN_EndUpdate:')]
 a=new.index(' bsr.w BPN_Pump\n');b=new.index(' bsr.w BPN_BeginNative\n',a)+len(' bsr.w BPN_BeginNative\n')
 oldblock=''' bsr.w BPN_Pump
 jsr (CBMD_MainCapture).l
 lea (BPN_Slot0).l,a0
 bsr.w BPN_MDProducerPending
 tst.w d0
 bne.s @producerBlocked
 lea (BPN_Slot1).l,a0
 bsr.w BPN_MDProducerPending
 tst.w d0
 bne.s @producerBlocked
 bsr.w BPN_BeginNative
'''
 old=new[:a]+oldblock+new[b:]
 abi='\n'.join((R/'32x/boss-pipeline-native-abi.asm').read_text().splitlines()[1:-1])
 eq='\n'.join(f'{k} equ ${v:X}'for k,v in dict(v_gamemode=0xfffff600,v_egg_encounter=0xffffff8d,v_debuguse=0xfffffe08,id_Level=12,BPN_ColdPrepare=0xffffb800,BPN_Pump=0xffffb810,BPN_BeginNative=0xffffb820,BPN_InputBegin=f.address('BPN_InputBegin'),BPN_AcceptUpdateCredit=f.address('BPN_AcceptUpdateCredit'),BPN_MDProducerPending=f.address('BPN_MDProducerPending'),CBMD_MainCapture=0xffffb840).items())
 def adapt(s,label):
  s=s.replace('BPN_BeginUpdate:',label+':')
  for target in('BPN_Pump','BPN_ColdPrepare','BPN_BeginNative','BPN_InputBegin','BPN_MDProducerPending'):s=s.replace('bsr.w '+target,'jsr ('+target+').l')
  return s
 assembly=abi+'\n'+eq+'\n org $FFFFA800\n'+adapt(old,'OldBegin')+'\n org $FFFFB000\n'+adapt(new,'NewBegin')+f'''\n org $FFFFB800
 moveq #-1,d0
 rts
 org $FFFFB810
 rts
 org $FFFFB820
 movea.l ($FFFFB930).l,a0
 rts
 org $FFFFB840
 move.w sr,-(sp)
 movem.l d0-a6,-(sp)
 addq.w #1,($FFFFB934).l
 jsr (${f.address('BPN_MainCaptureEnabled'):X}).l
 bne.s Done
 jsr (${f.address('BPN_SelectCaptureSlot'):X}).l
 movea.l ($FFFF7B8E).l,a0
 move.l a0,d0
 beq.s Done
 ori.w #$10,(a0)
 clr.l ($FFFF7B8E).l
Done:
 movem.l (sp)+,d0-a6
 move.w (sp)+,sr
 rts
'''
 stem=R/f'TEMPfolder/begin-state-abi-{os.getpid()}';stem.with_suffix('.asm').write_text(assembly);r=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not r.returncode,r.stdout+r.stderr
 for i,v in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa800+i,v)
 lookup=f.address;f.address=lambda k:0xffffa800 if k=='OldBegin' else 0xffffb000 if k=='NewBegin' else lookup(k)
 cases=noops=pending=0
 states=(0,8,0x18,0x80,0x8008,3)
 configs=[(*x,12,3,0,0,2,0x4250)for x in itertools.product(states,states,(0,1),(0,0xffff3c00,0xffff4e00,0xffff4444),(0,0xffff4e00))]
 for gm,enc,debug,pause,request,owner in((0,3,0,0,2,0x4250),(12,0,0,0,2,0x4250),(12,8,0,0,2,0x4250),(12,3,1,0,2,0x4250),(12,3,0,0,0,0x4250),(12,3,0,0,2,0),(12,3,0,1,2,0x4250)):
  for s0,s1 in((0,0),(8,0),(0,8),(8,8)):configs.append((s0,s1,1,0xffff4444,0xffff4e00,gm,enc,debug,pause,request,owner))
 for s0,s1,enable,pointer,free,gm,enc,debug,pause,request,owner in configs:
  outputs=[];calls=[]
  for label in('OldBegin','NewBegin'):
   c.byte(0xf600,gm);c.byte(0xff8d,enc);c.word(0xfe08,debug);c.word(lookup('f_pause')&65535,pause);c.word(0xf5aa,owner);c.word(0x7b82,2);c.word(0x7b80,request);c.word(0x7b84,7);c.byte(0x7d79,enable);c.word(0x7bac,0)
   for slot,state,ticket in((0x3c00,s0,0xffff),(0x4e00,s1,0)):
    c.word(slot,state);c.word(slot+2,7);c.word(slot+4,ticket)
   n.long(0x7b8e,pointer);n.long(0xb930,free);c.word(0xb934,0)
   c.word(0x7bd8,0);c.word(0x7bd2,0x1234);c.word(0x7bd4,0x5678);c.word(0x7bd6,0x5050);c.word(0xf604,0x6996);c.word(0xf606,0x9669)
   n.long(0xfe0c,10);n.long(0x7d20,9);c.word(0x7d24,1);c.word(0x7d26,7);n.long(0x7d2c,4);c.word(0x7d30,0x4352);n.long(0x7d32,9)
   regs=n.call(label);assert regs[1:]==n.last_regs[1:],('GPR',label,s0,s1,enable,pointer,free)
   outputs.append((regs[0],n.sr,c.word(0x3c00),c.word(0x4e00),n.readlong(0x7b8e),bytes(c.byte(0x7d20+i)for i in range(24)),bytes(c.byte(0x7bd2+i)for i in range(8)),c.word(0xf604),c.word(0xf606),n.readlong(0x7bbc)))
   calls.append(c.word(0xb934));n.long(0x7bbc,0)
  want_pending=(s0&0x98)==8 or(s1&0x98)==8
  # Inactive stale pointer is deliberately untouched by the skipped selector.
  # Any actual pending producer must select from both states and repair it.
  left,right=list(outputs[0][:-1]),list(outputs[1][:-1])
  reached=gm==12 and 1<=enc<=7 and not debug and request==2 and owner==0x4250
  if not want_pending and enable and reached and not pause:
   assert left[4]==0 and right[4]==pointer,('Inactivepointer',left,right)
   right[4]=left[4]
  assert left==right,('Parity',s0,s1,enable,pointer,free,outputs)
  assert calls==([0,0]if not reached else[1,1]if want_pending else[1,0]),('Capturecallguard',s0,s1,calls)
  cases+=1;pending+=want_pending;noops+=not want_pending
 # Exercise the actual ROM BeginUpdate/producer path too, with controlled
 # pending sources and no descriptor ready for transport.
 real=[]
 for pointer,s0,s1,enable in ((0x12345678,0,0,1),(0xffff4444,0,0,1),(0,8,0,1),(0x12345678,8,0,1),(0xffff4444,0,8,1),(0x12345678,8,8,1),(0x12345678,8,0,0)):
  c.byte(0xf600,12);c.byte(0xff8d,3);c.word(0xfe08,0);c.word(lookup('f_pause')&65535,0);c.word(0xf5aa,0x4250);c.word(0x7b82,2);c.word(0x7b80,2);c.word(0x7b84,7);c.word(0x7bae,1);c.byte(0x7d79,enable);c.byte(0x7d78,0);c.word(0x7bac,0);c.word(0x7bce,0);c.word(0x7be6,0);c.word(0x7b88,0)
  for off in (0x7b8a,0x7b92,0x7bf0,0x7bdc):n.long(off,0)
  n.long(0x7b8e,pointer)
  for slot,state,ticket in ((0x3c00,s0,0xffff),(0x4e00,s1,0)):
   c.word(slot,state);c.word(slot+2,7);c.word(slot+4,ticket)
  for name in ('f_endactbonus','f_sonframechg','f_dustgfx','f_tailgfx','f_wtrpal'):
   try:c.byte(lookup(name)&65535,0)
   except AssertionError:pass
  for off in (0xf75a,0xf75c,0xf75e,0xf760):c.word(off,0)
  used=n.readlong(0x7d2c);regs=n.call('BPN_BeginUpdate')
  assert regs[1:]==n.last_regs[1:] and not c.word(0x7bac),('ActualBegin',pointer,s0,s1,enable,c.word(0x7bac))
  if not(s0 or s1):assert regs[0]==0 and n.readlong(0x7b8e)==pointer and c.word(0x3c00)==1,'Inactivepointerdereferenced'
  elif enable:
   assert c.word(0x3c00)&0x10 or c.word(0x4e00)&0x10,('Actualcapturemissing',s0,s1)
   assert n.readlong(0x7b8e)==0 and n.readlong(0x7d2c)==used,'Pendingcapturelostownership/chargedblocked'
  else:assert regs[0]==0xffffffff and c.word(0x3c00)==8 and n.readlong(0x7b8e)==pointer,'IRQonlycaptureescaped'
  real.append(dict(pointer=hex(pointer),slot0=s0,slot1=s1,enabled=enable,result=regs[0]))
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual68000_cases=cases,actual_ROM_Begin_pending_capture_cases=real,nonreturnGPR_fullSR_parity=True,real_selector_input_credit_helpers=True,both_slot_states=True,stale_capture_pointer0_slot0_slot1_invalid=True,ticket_wrap=True,MainEnable0_IRQ_only_blocking=True,MainEnable1_capture_rescan=True,pending_cases=pending,no_pending_capture_avoided=noops,failed_and_presented_states=True,invalid_mode_pause_debug_cold_guards=28,performance_not_established=True)
 (R/'32x/generated/test-boss-begin-state-first.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
