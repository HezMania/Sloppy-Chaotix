"""Read-only native READY-in-credit-wait window probe; no state saves.

A disposable ROM hook samples actual COMM10 while the original waiter spins.
It never pumps, arms, uploads, changes a deadline or omits a packet. Logger
cycles/MMIO reads are included; this is not an NTSC acceptance test.
"""
import hashlib,json,os,re,struct,subprocess,sys
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_level_entry import request_stage
R=Path(__file__).resolve().parents[1]
# Diagnostic-only FF7D80..7DA7; production BBZ keys own FF7D50..7D77.
from boss_diagnostic_scratch import seed_canaries, check_canaries
WORK=0x7d84;VERSION=0x7da4

def patch(original):
 image=bytearray(original);base=0x95000
 start,end=address('BPN_WaitUpdateCredit'),address('BPN_AcceptUpdateCredit')
 needle=bytes.fromhex('11fc0008f62a');sites=[i for i in range(start,end,2)if image[i:i+6]==needle]
 assert len(sites)==1,sites
 code=f''' org ${base:X}
 move.b #8,($FFFFF62A).w
 move.w sr,-(sp)
 movem.l d0-d4/a0-a1,-(sp)
 lea ($FFFF7D84).l,a0
 move.w ($FFFFFE04).w,d0
 cmp.w (a0),d0
 beq.w checkReady
 addq.w #1,($FFFF7DA4).l
 move.w d0,(a0)
 move.w ($FFFFFE0E).w,2(a0)
 move.w ($C00008).l,4(a0)
 move.w #$FFFF,6(a0)
 clr.w 8(a0)
 clr.w 10(a0)
 clr.w 12(a0)
 clr.w 14(a0)
 clr.w 16(a0)
 move.w ($FFFF7B94).l,18(a0)
 move.w ($FFFF7BCE).l,20(a0)
 move.w ($A15128).l,22(a0)
 move.w ($A1512A).l,24(a0)
 clr.w 26(a0)
 move.w ($A1518A).l,28(a0)
 tst.w 18(a0)
 bne.s initialized
 tst.w 20(a0)
 bne.s initialized
 lea ($FFFF3C00).l,a1
 moveq #1,d4
scan:
 move.w (a1),d1
 andi.w #$80D4,d1
 cmpi.w #$14,d1
 bne.s next
 move.w 2(a1),d1
 cmp.w ($FFFF7B84).l,d1
 bne.s next
 move.w a1,8(a0)
 move.w (a1),10(a0)
 move.w 4(a1),12(a0)
 move.w 2(a1),14(a0)
 bra.s initialized
next:
 lea ($FFFF4E00).l,a1
 dbf d4,scan
initialized:
 addq.w #1,($FFFF7DA4).l
checkReady:
 tst.w 8(a0)
 beq.s done
 cmpi.w #$FFFF,6(a0)
 bne.s done
 move.w ($A1512A).l,d0
 move.w d0,d1
 andi.w #$FFF0,d1
 cmpi.w #$7000,d1
 bne.s done
 move.w 12(a0),d1
 andi.w #7,d1
 add.w d1,d1
 move.w d0,d2
 andi.w #$E,d2
 cmp.w d1,d2
 bne.s done
 addq.w #1,($FFFF7DA4).l
 move.w ($C00008).l,6(a0)
 move.w d0,16(a0)
 move.w ($FFFFFE0E).w,26(a0)
 move.w ($A1518A).l,30(a0)
 addq.w #1,($FFFF7DA4).l
done:
 movem.l (sp)+,d0-d4/a0-a1
 move.w (sp)+,ccr
 rts
'''
 stem=R/f'TEMPfolder/ready-idle-window-{os.getpid()}';stem.with_suffix('.asm').write_text(code)
 q=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
 assert q.returncode==0,q.stdout+q.stderr
 data=stem.with_suffix('.bin').read_bytes();assert len(data)<=0x800
 assert image[base:base+len(data)]==b'\xff'*len(data)
 image[base:base+len(data)]=data;image[sites[0]:sites[0]+6]=struct.pack('>HI',0x4eb9,base)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 return bytes(image),dict(rom_hook=sites[0],rom_logger=base,logger_bytes=len(data),work_start=WORK,version_address=VERSION)

def main(encounter,frames=1800,busy=False):
 original=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();image,allocation=patch(original);em.test_rom=lambda:image
 c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto')
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xff84,1);c.byte(0xffe3,0);c.byte(0xff97,0);c.word(0xfff6,0)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.word(0xff00,0);c.byte(0xffcd,0);c.word(0xf5ac,2)
 request_stage(c,{3:0x304,5:0x604}[encounter],encounter=encounter)
 live=0
 for _ in range(1800):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  live=live+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
  if live==120:break
 assert live==120
 c.byte(0x7d79,1);c.word(0x7bda,1)
 for _ in range(1200):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  if c.word(0x7b82)==2 and c.word(0x7bae) and ((c.word(0x7bb4)<<16)|c.word(0x7bb6))>=120:break
 else:raise AssertionError('Pipeline did not prime')
 for i in range(0x24):c.byte(WORK+i,0)
 seed_canaries(c)
 c.word(WORK,65535);observed={};ring=address('RingLoss');native_start=c.word(0xfe04)
 def pointer(a):return c.word(a)<<16|c.word(a+2)
 for frame in range(frames):
  if busy and frame%300==0:
   a=next(a for a in range(0xd940,0xf500,74)if not pointer(a))
   for i in range(74):c.byte(a+i,0)
   c.word(a,ring>>16);c.word(a+2,ring);c.word(a+16,c.word(0xd010));c.word(a+20,c.word(0xd014)-24);c.word(0xfe20,99)
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  assert not c.word(0x7bac),('Pipeline fault',c.word(0x7bac))
  version=c.word(VERSION)
  if version&1:continue
  words=[c.word(WORK+i*2)for i in range(16)]
  if words[0]==65535 or c.word(VERSION)!=version:continue
  observed[words[0]]=words
 check_canaries(c)
 eligible=[w for w in observed.values()if w[4]]
 hits=[w for w in eligible if w[3]!=65535]
 early=[w for w in hits if (w[3]>>8)<220 and not(w[15]&0x8000) and w[1]==w[13]]
 report=dict(diagnostic_only=True,performance_acceptance=False,state_saves=0,state_loads=0,encounter=encounter,busy=busy,video_frames=frames,
  rom_sha256=hashlib.sha256(original).hexdigest(),instrumented_rom_sha256=hashlib.sha256(image).hexdigest(),allocation=allocation,
  gameplay_updates=(c.word(0xfe04)-native_start)&65535,observed_wait_updates=len(observed),eligible_wait_updates=len(eligible),actual_ready_during_wait=len(hits),ready_before_220_same_physical_interval=len(early),
  fields=['nativeUpdate','entryPhysicalFrame','entryHV','readyHV','eligibleSlot','entrySlotState','ticket','epoch','readyCOMM10','entryArmedSlot','entryTransportCommand','entryCOMM8','entryCOMM10','readyPhysicalFrame','entryPhysicalVDP','readyPhysicalVDP'],
  observations=list(observed.values()),early_ready_examples=early[:24],
  overhead='Register/CCR preserving wait-loop instrumentation; actual MMIO reads and ROM logger cycles included. No Pump/ARM/transfer or threshold change.')
 out=R/f'TEMPfolder/boss-ready-idle-window-{encounter}-{"busy"if busy else"normal"}.json';out.write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items()if k not in('observations','early_ready_examples')}),flush=True)
if __name__=='__main__':main(int(sys.argv[1]),int(sys.argv[2])if len(sys.argv)>2 else 1800,'--busy'in sys.argv)
