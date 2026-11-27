"""Real native async ARM receipt and actual VBlank MD replay proof.

The original SH2 decoder/READY/ARM/FS predicates are unmodified. Only automatic
native publishing is frozen by the inherited stationary fixture. A native
callback issues ARM during blank, proving it returns before the real server's
active-period ACK; the actual VBlank consumer promotes receipt and replays an
owned VRAM marker. Correctness only: state reads and scheduling are diagnostic.
"""
import hashlib,json,os,re,struct,subprocess,sys
from pathlib import Path
import test_boss_frame_pipeline as base
from boss_md_abi import md_stream_offset
from test_32x_sonic import patch_rom,rom_bytes,diagnostic_rom_address
t=base.t;R=base.ROOT
MAILBOX_BASE=0x95800 if os.environ.get('BOSS_NATIVE_BEFORE_MAIN_READY')or os.environ.get('BOSS_NATIVE_CALLBACK_READY')else 0x95200
MAPPED=0x880000<=t.addr('Mars_VBlank')<0x900000
if MAPPED:assert not(os.environ.get('BOSS_NATIVE_BEFORE_MAIN_READY')or os.environ.get('BOSS_NATIVE_CALLBACK_READY')),'Retired controls require their original immutable ROM'
MAILBOX_BASE=diagnostic_rom_address(offset=0x800,size=0x280,legacy=MAILBOX_BASE,override_env='BOSS_NATIVE_MAILBOX_BASE')
OBSERVER_BASE=diagnostic_rom_address(offset=0xA80,size=0x180,legacy=0x95000)

def assemble(stem,source):
 stem.with_suffix('.asm').write_text(source)
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
 assert not p.returncode,p.stdout+p.stderr
 return stem.with_suffix('.bin').read_bytes()

def transform(image):
 image=bytearray(image)
 # Isolate primitive ownership calls; the real VBlank consumer stays live.
 frozen=[('BPN_BeginUpdate',bytes.fromhex('70004e75')),('BPN_EndUpdate',bytes.fromhex('4e75')),('BPN_LatePump',bytes.fromhex('4e75'))]
 if not os.environ.get('BOSS_NATIVE_TRY_READY'):frozen.append(('BPN_ServiceReady',bytes.fromhex('4e75')))
 for n,b in frozen:
  a=t.addr(n);patch_rom(image,a,b)
 target=t.addr('BP_MD_Replay');begin=t.addr('BPN_CommitPhysical');end=t.addr('BPN_CopyPoses')
 sites=[a for a in range(begin,end,2) if rom_bytes(image,a,6)==struct.pack('>HI',0x4eb9,target)]
 assert len(sites)==1,sites
 observer_allocation=0x180 if MAPPED else 0x200
 assert rom_bytes(image,OBSERVER_BASE,observer_allocation)==b'\xff'*observer_allocation
 # Only the physical consumer's call is observed; no manual replay can pass.
 source=f''' org ${OBSERVER_BASE:X}
 move.w sr,-(sp)
 movem.l d0-d2/a1,-(sp)
 lea ($FFFF7F80).l,a1
 addq.w #1,(a1)
 move.w sr,2(a1)
 move.w ($A1518A).l,4(a1)
 move.w ($A1512A).l,6(a1)
 move.w (a0),8(a1)
 move.w 2(a0),10(a1)
 move.w 4(a0),12(a1)
 move.w ($FFFF7B84).l,14(a1)
 move.w ($FFFF7BA2).l,16(a1)
 move.w ($FFFF7BA0).l,18(a1)
 move.l ($FFFF7BB8).l,20(a1)
 move.w ($FFFF7BCE).l,24(a1)
 move.l a0,26(a1)
 movem.l (sp)+,d0-d2/a1
 move.w (sp)+,ccr
 jmp (${target:X}).l
'''
 code=assemble(R/f'TEMPfolder/native-arm-observer-{os.getpid()}',source)
 assert len(code)<observer_allocation
 patch_rom(image,OBSERVER_BASE,code)
 mailbox=mailbox_code();allocation=0x280 if MAPPED else(0x400 if MAILBOX_BASE==0x95400 else 0x600)
 assert len(mailbox)<allocation,(len(mailbox),allocation)
 assert rom_bytes(image,MAILBOX_BASE,allocation)==b'\xff'*allocation
 patch_rom(image,MAILBOX_BASE,mailbox)
 if os.environ.get('BOSS_NATIVE_BEFORE_MAIN_READY'):
  entry=t.addr('CBMD_MainCapture');target=t.addr('BPN_MainCaptureEnabled')
  assert rom_bytes(image,entry,6)==struct.pack('>HI',0x4eb9,target)
  observer=assemble(R/f'TEMPfolder/before-main-inputs-{os.getpid()}',f''' org $95700
 move.w sr,-(sp)
 movem.l d0-d7/a0-a6,($FFFFA680).w
 move.w (sp),($FFFFA6BC).w
 move.w (sp)+,ccr
 jmp (${target:X}).l
''')
  assert rom_bytes(image,0x95700,len(observer))==b'\xff'*len(observer)
  patch_rom(image,0x95700,observer)
  patch_rom(image,entry,struct.pack('>HI',0x4eb9,0x95700))
 patch_rom(image,sites[0],struct.pack('>HI',0x4eb9,OBSERVER_BASE))
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 return bytes(image)

def mailbox_code():
 try_address=(0x95400 if os.environ.get('BOSS_NATIVE_BEFORE_MAIN_READY')or os.environ.get('BOSS_NATIVE_CALLBACK_READY')else t.addr('BPN_TryServiceReady')) if os.environ.get('BOSS_NATIVE_TRY_READY') else 0
 source=f''' org ${MAILBOX_BASE:X}
 move.w sr,-(sp)
 movem.l d0-d7/a0-a6,-(sp)
 move.w ($A1512A).l,($FFFFA402).w
 move.w ($A15128).l,($FFFFA404).w
 tst.w ($FFFFA400).w
 beq.s Native
 clr.w ($FFFFA400).w
 lea ($FFFFA410).w,a1
 lea ($A15120).l,a2
 move.l (a1)+,(a2)+
 move.l (a1)+,(a2)+
 addq.l #4,a1
 addq.l #4,a2
 move.l (a1)+,(a2)+
 move.w ($FFFFA406).w,($A15128).l
Native:
 move.w ($FFFFA430).w,d6
 beq.w Done
 clr.w ($FFFFA430).w
 cmpi.w #5,d6
 beq.w PartialIRQ
 cmpi.w #4,d6
 beq.w TryReady
 cmpi.w #2,d6
 bhs.s Arm
 movea.l ($FFFFA434).w,a0
 move.w ($FFFFA438).w,d0
 movea.l ($FFFFA43A).w,a1
 jsr (a1)
 bra.w Result
Arm:
 move.b ($FFFFA44E).w,d0
 cmp.b ($C00008).l,d0
 bne.s Arm
 move.b ($C00009).l,d0
 cmp.b ($FFFFA44F).w,d0
 blo.s Arm
 move.w ($C00008).l,($FFFFA450).w
 movea.l ($FFFFA434).w,a0
 move.w ($FFFFA438).w,d0
 jsr (${t.addr('BPN_ArmSlot'):X}).l
 move.w ($C00008).l,($FFFFA452).w
 move.w ($FFFF7BCE).l,($FFFFA454).w
 move.w (a0),($FFFFA456).w
 move.l ($FFFF7BB8).l,($FFFFA458).w
 lea ($A15120).l,a1
 lea ($FFFFA4B0).w,a2
 moveq #3,d0
Before:move.l (a1)+,(a2)+
 dbf d0,Before
 jsr (${t.addr('BPN_Pump'):X}).l
 jsr (${t.addr('BPN_BeginNative'):X}).l
 move.l a0,($FFFFA45C).w
 lea ($A15120).l,a1
 lea ($FFFFA4C0).w,a2
 moveq #3,d0
After:move.l (a1)+,(a2)+
 dbf d0,After
 cmpi.w #3,d6
 bne.w Result
Active:cmpi.b #16,($C00008).l
 bne.s Active
 jsr (${t.addr('BPN_PollArmACK'):X}).l
 jsr (${t.addr('BPN_PollArmACK'):X}).l
 move.l ($FFFF7BB8).l,($FFFFA4D0).w
 move.w ($FFFF3C00).l,($FFFFA4D4).w
 bra.w Result
PartialIRQ:
WaitBlank:cmpi.b #248,($C00008).l
 bne.s WaitBlank
 movea.l ($FFFFA434).w,a0
 move.w ($FFFFA438).w,d0
 jsr (${t.addr('BPN_ArmSlot'):X}).l
WaitActive:cmpi.b #16,($C00008).l
 bne.s WaitActive
 jsr (${t.addr('BPN_PollArmACK'):X}).l
 move.w #1,($FFFF7BDA).l
 move.w #1,($FFFF7BEC).l
 moveq #7,d7
StartPartial:
 lea ($FFFF4E00).l,a0
 jsr (${t.addr('BPN_UploadSlot'):X}).l
 cmpi.w #4,($FFFF7BE0).l
 beq.s PartialStarted
 dbf d7,StartPartial
 bra.w Result
PartialStarted:
 move.l ($FFFF7BDC).l,($FFFFA4D8).w
 move.w ($FFFF7BE0).l,($FFFFA4DC).w
WaitPhysical:tst.l ($FFFF7BB4).l
 beq.s WaitPhysical
 move.w ($FFFF3C00).l,($FFFFA4DE).w
 move.w #2,($FFFF3C00).l
 move.w ($FFFF4E02).l,($FFFF3C02).l
 move.w ($FFFF4E04).l,d0
 addq.w #1,d0
 move.w d0,($FFFF3C04).l
 jsr (${t.addr('BPN_Pump'):X}).l
 move.l ($FFFF7BDC).l,($FFFFA4E0).w
 move.w ($FFFF7BE0).l,($FFFFA4E4).w
 move.w ($FFFF7BAC).l,($FFFFA4E6).w
 move.w ($FFFF3C00).l,($FFFFA4E8).w
 bra.w Result
TryReady:
 cmpi.b #64,($C00008).l
 bne.s TryReady
 movem.l Canary(pc),d0-d7/a0-a6
 move.w #$1F,ccr
 movem.l d0-d7/a0-a6,($FFFFA600).w
 move.w sr,($FFFFA63C).w
 jsr (${try_address:X}).l
 movem.l d0-d7/a0-a6,($FFFFA640).w
 move.w sr,($FFFFA67C).w
 move.w ($FFFFA274).w,($FFFFA67E).w
 bra.s Result
Canary:
 dc.l $12345678,$ABCDEF01,$13572468,$FEDCBA98,$24681357,$80000001,$7FFFFFFF,$55AA55AA
 dc.l $FFFFA100,$FFFFA120,$FFFFA140,$FFFFA160,$FFFFA180,$FFFFA1A0,$FFFFA1C0
Result:
 movem.l d0-d7/a0-a6,($FFFFA460).w
 move.w sr,($FFFFA49C).w
 move.w #1,($FFFFA432).w
Done:
 movem.l (sp)+,d0-d7/a0-a6
 move.w (sp)+,ccr
 rts
'''
 code=assemble(R/f'TEMPfolder/native-arm-mailbox-{os.getpid()}',source)
 return code


def proof(ctx):
 c=ctx['c'];snap=ctx['snap'];submit=ctx['submit'];ticket=ctx['ticket'];epoch=ctx['epoch'];slot=0x3c00
 offset=md_stream_offset();assert offset==0x400
 def long(a,v=None):
  if v is None:return c.word(a)<<16|c.word(a+2)
  t.lng(c,a,v)
 # Add a generic native call mailbox without changing the raw COMM mailbox.
 c.word(0xa300,0x4ef9);long(0xa302,MAILBOX_BASE)
 def call(name,action=1,a0=slot,d0=0,line=248,h=0):
  c.byte(0xa44e,line);c.byte(0xa44f,h)
  target=0x95400 if(os.environ.get('BOSS_NATIVE_BEFORE_MAIN_READY')or os.environ.get('BOSS_NATIVE_CALLBACK_READY'))and name=='BPN_TryServiceReady'else t.addr(name)
  long(0xa434,0xffff0000|a0);c.word(0xa438,d0);long(0xa43a,target);c.word(0xa432,0);c.word(0xa430,action)
  for _ in range(12):
   c.run(1)
   if c.word(0xa432):return
  raise AssertionError(('Native call stalled',name,action,c.word(0x7bac)))
 for a in range(0x7f80,0x7fb0):c.byte(a,0)
 # Build the same already-captured frame's native receipt identity. Its real
 # READY token is consumed through the native Sent-only receipt path.
 for a in range(slot,slot+0x1200):c.byte(a,0)
 c.word(slot,0x11b);c.word(slot+2,epoch);c.word(slot+4,ticket);c.word(slot+6,0);c.word(slot+8,ctx['canonical'])
 words=ctx['words']
 for i,v in enumerate(words):c.word(slot+0x40+i*2,v)
 for i,b in enumerate(ctx['hud']):c.byte(slot+0x50+i,b)
 c.word(slot+0x58,0x4001)
 c.word(slot+0xc,offset+10);c.word(slot+0x14,c.word(0xf640))
 c.word(slot+offset,2);c.word(slot+offset+2,2);long(slot+offset+4,0x7ff00003);c.word(slot+offset+8,0xbeef)
 c.word(0xf5aa,0);c.word(0x7b82,2);c.word(0x7b80,0);c.word(0x7b84,epoch);c.word(0x7bae,1);c.word(0x7bac,0);c.word(0x7bce,0)
 long(0x7b8a,0);long(0x7b8e,0);long(0x7b92,0);long(0x7bb0,0);long(0x7bb4,0);long(0x7bb8,0)
 c.word(0x7b88,1);c.word(0x7b86,ticket+1);long(0x7bf0,0xffff0000|slot)
 prefix=bytes(c.byte(slot+i) for i in range(0x40,0x364));published=c.word(t.addr('v_mars_publishcount')&65535)
 if os.environ.get('BOSS_NATIVE_TRY_READY'):
  c.word(0xf5aa,0x4250)
  if os.environ.get('BOSS_NATIVE_BEFORE_MAIN_READY')or os.environ.get('BOSS_NATIVE_CALLBACK_READY'):c.byte(0x7d79,1)
  call('BPN_TryServiceReady',action=4)
  assert long(0x7bf0)==0,'Early READY retained AwaitCaptureSlot'
  assert bytes(c.byte(0xa600+i)for i in range(60))==bytes(c.byte(0xa640+i)for i in range(60)),'Successful READY changed caller GPRs'
  if os.environ.get('BOSS_NATIVE_BEFORE_MAIN_READY'):
   assert bytes(c.byte(0xa600+i)for i in range(60))==bytes(c.byte(0xa680+i)for i in range(60)),'Pre-main service changed MainCapture GPR inputs'
   assert c.word(0xa63c)==c.word(0xa6bc),'Pre-main service changed MainCapture full SR input'
  if not os.environ.get('BOSS_NATIVE_BEFORE_MAIN_READY'):assert c.word(0xa63c)==c.word(0xa67c),'Successful READY changed caller SR'
  if os.environ.get('BOSS_NATIVE_CALLBACK_READY'):assert c.word(0xa67e)==c.word(0xa600+7*4+2),'Callback lost its stolen highwater store'
  for _ in range(12):
   c.run(1)
   if long(0x7bb4):break
  assert long(0x7bb8)==long(0x7bb4)==long(0x7bb0)==1 and c.word(slot)==0x80 and not c.word(0x7bac),'Early READY failed physical commit'
  log=[c.word(0x7f80+i*2)for i in range(15)]
  assert log[0]==1 and log[3]==0x6027 and log[4]&0x200 and log[5:10]==[epoch,ticket,epoch,epoch,ticket],('Early READY physical receipt mismatch',log)
  for _ in range(3):call('BPN_TryServiceReady');call('BPN_PollArmACK')
  assert long(0x7bb8)==long(0x7bb4)==1 and long(0x7bf0)==0,'Early READY duplicate promotion/stale await'
  assert prefix==bytes(c.byte(slot+i)for i in range(0x40,0x364)) and c.word(t.addr('v_mars_publishcount')&65535)==published,'Early READY resent or mutated the payload'
  assert t.swapped(t.state_chunks(c)[3])[0xfff0:0xfff2]==b'\xbe\xef'
  report=dict(passed=True,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),real_READY_first_Sent_receipt=True,matching_Await_cleared_before_ARM=True,actual_VBlank_MD_replay=True,full_tuple_ACK_before_replay=True,all_GPR_preserved=True,full_SR_preserved_before_MainCapture=True,before_main_ready_control=bool(os.environ.get('BOSS_NATIVE_BEFORE_MAIN_READY')),callback_ready_control=bool(os.environ.get('BOSS_NATIVE_CALLBACK_READY')),duplicate_poll_idempotent=True,immutable_prefix=True,performance_acceptance=False)
  (R/'32x/generated/test-boss-native-try-ready.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
  return report
 call('BPN_UploadSlot');assert c.word(slot)&0x124==0x124 and long(0x7bb0)==1,'Real READY receipt was not promoted'
 for _ in range(2):call('BPN_UploadSlot')
 assert long(0x7bb0)==1 and c.word(t.addr('v_mars_publishcount')&65535)==published,'Sent poll resent the descriptor'
 assert prefix==bytes(c.byte(slot+i) for i in range(0x40,0x364)),'Sent poll mutated immutable descriptor/poses'
 assert snap()[1][5]==0 and snap()[1][4]==0,'Sent poll rebound the server'
 c.word(0xf5aa,0x4250)
 if os.environ.get('BOSS_NATIVE_PARTIAL_IRQ'):
  for i in range(0x1200):c.byte(0x4e00+i,c.byte(slot+i))
  c.word(0x4e00,0x1b);c.word(0x4e04,ticket+1);c.word(0x4e06,1)
  c.word(0x4e20,128);c.word(0x4e22,128)
  long(0x4e5c,long(t.addr('v_mars_stagesent')&65535))
  for i in range(768+4):c.byte(0x4e64+i,0)
  call('BPN_ArmSlot',action=5,d0=ctx['expected_bank'])
  assert long(0xa4d8)==long(0xa4e0)==0xffff4e00,('Partial owner changed across actual IRQ',hex(long(0xa4d8)),hex(long(0xa4e0)))
  assert c.word(0xa4dc)==4 and c.word(0xa4e4)>4,('Owned FIFO failed to resume',c.word(0xa4dc),c.word(0xa4e4))
  assert c.word(0xa4de)==0x80 and c.word(0xa4e8)==2,('Physical slot was not committed/reused',hex(c.word(0xa4de)),hex(c.word(0xa4e8)))
  assert c.word(0xa4e6)==0 and long(0x7bb4)==1 and long(0x7bb8)==1
  assert t.swapped(t.state_chunks(c)[3])[0xfff0:0xfff2]==b'\xbe\xef'
  report=dict(passed=True,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),actual_IRQ_commit_during_other_slot_partial_FIFO=True,presented_slot_reused_with_new_descriptor=True,owned_FIFO_resumed_before_new_slot_bind=True,cursor_before=4,cursor_after=c.word(0xa4e4),full_tuple_ACK_before_replay=True,performance_acceptance=False)
  (R/'32x/generated/test-boss-native-partial-irq.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
  return report
 call('BPN_ArmSlot',action=2,d0=ctx['expected_bank'])
 assert c.word(0xa450)>>8==248 and 248<=c.word(0xa452)>>8<=250,('ARM blocked until active',hex(c.word(0xa450)),hex(c.word(0xa452)))
 assert c.word(0xa454)==0x6027 and not(c.word(0xa456)&0x200) and long(0xa458)==0,('ARM was acknowledged before the real active queue',*[hex(c.word(a)) for a in(0xa450,0xa452,0xa454,0xa456)],long(0xa458))
 assert long(0xa45c)==0xffff4e00 and c.word(0x4e00)==1,'Pending ARM prevented reservation of the other free slot'
 assert bytes(c.byte(0xa4b0+i)for i in range(16))==bytes(c.byte(0xa4c0+i)for i in range(16)),'Pending ARM pump overwrote MMIO'
 for _ in range(12):
  c.run(1)
  if long(0x7bb4):break
 assert long(0x7bb8)==1 and long(0x7bb4)==1 and c.word(slot)==0x80 and not c.word(0x7bac),'Physical IRQ did not consume one acknowledged frame'
 log=[c.word(0x7f80+i*2)for i in range(15)]
 assert log[0]==1 and (log[1]>>8)&7==6,('Replay was not reached from actual VBlank',log)
 assert log[2]&1==ctx['expected_bank'] and log[3]==0x6027 and log[4]&0x200,('Physical replay outran actual ACK promotion',log)
 assert log[5:10]==[epoch,ticket,epoch,epoch,ticket],('Native full identity mismatch',log)
 assert (log[10]<<16|log[11])==1 and log[12]==0,'Receipt was not counted/cleared before replay'
 vram=t.swapped(t.state_chunks(c)[3]);assert vram[0xfff0:0xfff2]==b'\xbe\xef','Owned MD marker was not physically replayed'
 if ctx.get('HUD_pixel_probe'):ctx['HUD_pixel_probe'](locals())
 for _ in range(3):call('BPN_PollArmACK')
 assert long(0x7bb8)==1 and long(0x7bb4)==1,'Duplicate polls counted the receipt twice'
 # A second frame uses the complete real native upload, including its actual
 # Sent publication. Receipt can arrive immediately or on a later poll.
 c.word(0xf5aa,0);long(0x7b8a,0);c.word(0x4e00,0)
 c.word(slot,0x1b);c.word(slot+4,ticket+1);c.word(slot+0x20,0);c.word(slot+0x22,0)
 for i in range(8):c.byte(slot+0x28+i,0)
 stagesent=t.addr('v_mars_stagesent')&65535
 long(slot+0x5c,long(stagesent));long(slot+0x60,0)
 c.word(slot+offset+8,0xcafe);c.word(slot+0x14,c.word(0xf640))
 c.word(0x7bda,0);c.word(0x7bd0,0);long(0x7bf0,0)
 before_publish=c.word(t.addr('v_mars_publishcount')&65535)
 immutable=bytes(c.byte(slot+i) for i in range(0x40,0x364))
 call('BPN_UploadSlot')
 assert c.word(slot)&0x100,'Real native sender did not publish Sent'
 for _ in range(12):
  if c.word(slot)&4:break
  call('BPN_UploadSlot')
 assert c.word(slot)&4 and long(0x7bb0)==2,'Sent frame never received actual CAPTURED'
 for _ in range(30):
  if snap()[1][10]==1:break
  c.run(1)
 call('BPN_UploadSlot');call('BPN_UploadSlot')
 assert c.word(slot)&0x20 and long(0x7bb0)==2,'READY receipt was not idempotent'
 assert c.word(t.addr('v_mars_publishcount')&65535)==(before_publish+1)&65535,'Sent resumption resent/rebound the packet'
 assert immutable==bytes(c.byte(slot+i) for i in range(0x40,0x364)),'MD/send lifetime changed the immutable prefix'
 assert snap()[1][8]==ticket+1 and snap()[1][5]==0,'Native sender duplicated or mismatched the bound frame'
 expected2=snap()[1][23];c.word(0x7b88,1);c.word(0x7b86,ticket+2);c.word(0xf5aa,0x4250)
 call('BPN_ArmSlot',action=3,d0=expected2)
 assert long(0xa4d0)==2 and c.word(0xa4d4)&0x200,'Main-loop duplicate polls did not latch one actual receipt'
 for _ in range(12):
  c.run(1)
  if long(0x7bb4)==2:break
 assert long(0x7bb8)==2 and long(0x7bb4)==2 and not c.word(0x7bac),'Second legal ARM/flip did not complete'
 assert c.word(0x7f80)==2 and c.word(0x7f8c)==ticket+1,'Second physical IRQ consumed the wrong identity'
 vram=t.swapped(t.state_chunks(c)[3]);assert vram[0xfff0:0xfff2]==b'\xca\xfe','Second owned MD marker was not replayed'
 phases=[];final_ticket=ticket+1;total=2
 for line,h in ((0,0),(64,0),(192,0),(216,0),(223,0),(223,0x60),(248,0)):
  c.word(0xf5aa,0);long(0x7b8a,0);c.word(0x4e00,0);final_ticket+=1
  c.word(slot,0x1b);c.word(slot+4,final_ticket);marker=(0x6000+line+h)&65535;c.word(slot+offset+8,marker)
  c.word(0x7b88,1);c.word(0x7b86,final_ticket+1)
  call('BPN_UploadSlot')
  for _ in range(30):
   call('BPN_UploadSlot')
   if snap()[1][10]==1 and c.word(slot)&0x20:break
  assert c.word(slot)&0x20 and long(0x7bb0)==total+1,('Phase-grid frame receipt',line,h)
  expected=snap()[1][23];c.word(0xf5aa,0x4250)
  call('BPN_ArmSlot',action=2,d0=expected,line=line,h=h)
  for _ in range(12):
   c.run(1)
   if long(0x7bb4)==total+1 or c.word(0x7bac):break
  assert not c.word(0x7bac) and long(0x7bb4)==total+1 and long(0x7bb8)==total+1,('Legal ARM phase failed',line,h,hex(c.word(0x7bac)),long(0x7bb4),long(0x7bb8))
  assert c.word(0x7f8c)==final_ticket and c.word(0x7f88)&0x200 and c.word(0x7f86)==0x6027,('Phase IRQ replay without full receipt',line,h)
  assert t.swapped(t.state_chunks(c)[3])[0xfff0:0xfff2]==struct.pack('>H',marker)
  total+=1;phases.append([line,h])
 # Real6027 remains latched. Corrupt only native test identities: no stale
 # receipt may promote a same-token different full ticket or epoch.
 c.word(0xf5aa,0);negative=[]
 for kind in('full-ticket','slot-epoch','current-epoch'):
  c.word(slot,0x17f);c.word(slot+2,epoch+(kind=='slot-epoch'));c.word(slot+4,final_ticket+(8 if kind=='full-ticket' else 0))
  c.word(0x7ba0,final_ticket);c.word(0x7ba2,epoch);c.word(0x7b84,epoch+(kind=='current-epoch'))
  long(0x7b92,0xffff0000|slot);c.word(0x7bce,0x6027);c.word(0x7bac,0)
  call('BPN_PollArmACK')
  assert c.word(0x7bac)==0x6027 and not(c.word(slot)&0x200) and long(0x7bb8)==total,('Mismatched receipt promoted',kind)
  negative.append(kind)
  c.word(0x7bac,0);c.word(0x7bce,0);long(0x7b92,0)
 c.word(0x7b84,epoch);c.word(slot+2,epoch);c.word(slot+4,final_ticket);c.word(slot,0x80)
 report=dict(passed=True,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),encounter=ctx['name'],actual_real_server=True,actual_VBlank_replay=True,ARM_returns_in_blank_before_ACK=True,receipt_full_epoch_ticket=True,MD_replay_after_ACK_only=True,duplicate_poll_idempotent=True,pending_ARM_MMIO_exclusive=True,other_free_slot_can_reserve=True,real_native_Sent_to_CAPTURED=True,Sent_receipt_idempotent=True,immutable_prefix=True,negative_receipt_rejections=negative,legal_ARM_phases=phases,legal_schedule_faults=0,scope='Stationary native ownership/IRQ correctness; no NTSC performance acceptance')
 (R/'32x/generated/test-boss-native-arm-receipt.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
 return report

if __name__=='__main__':base.main(sys.argv[1] if len(sys.argv)>1 else 'ssz',native_hook=proof,rom_transform=transform)
