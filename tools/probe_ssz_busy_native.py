"""No-save diagnostic RingLoss/floor attribution, preserving every actor/candidate.

HV wrappers preserve full caller registers/CCR; measured ticks include wrapper
call/restore overhead and IRQ delays. This is attribution, never acceptance.
"""
import hashlib,json,os,statistics,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_level_entry import request_stage
R=Path(__file__).resolve().parents[1]
ENCOUNTER=int(os.environ.get("BOSS_PROFILE_ENCOUNTER","3"))
def patched(image,name):
 image=bytearray(image);target=address(name);base=0x95000
 if image[base:base+1024]!=b'\xff'*1024:base=0x95400
 assert image[base:base+1024]==b'\xff'*1024,'Diagnostic must not overwrite resident helpers or relocated ring floor'
 if name in ('CB_QueueCompound','EB_QueueCompound'):
  size=6 if image[target:target+6] in (bytes.fromhex('0c380002ff8d'),bytes.fromhex('0c380005ff8d'))else 10
  stolen=bytes(image[target:target+size]);assert stolen[:4]==bytes.fromhex('202e0010')or size==6
  trampoline=f" dc.b {','.join('$%02X'%b for b in stolen)}\n jmp (${target+size:X}).l\n"
 elif name=='Mars_QueueLostRing':
  assert image[target:target+4]==bytes.fromhex('4a38ff8d') and image[target+4]==0x67
  dest=target+6+struct.unpack('>b',image[target+5:target+6])[0]
  trampoline=f' tst.b ($FFFFFF8D).w\n beq.s Ordinary\n jmp (${target+6:X}).l\nOrdinary: jmp (${dest:X}).l\n'
 elif name=='RingLoss':
  assert image[target:target+6]==bytes.fromhex('4a2800286768')
  dest=target+6+struct.unpack('>b',image[target+5:target+6])[0]
  trampoline=f' tst.b $28(a0)\n bne.s Hot\n jmp (${dest:X}).l\nHot: jmp (${target+6:X}).l\n'
 elif name=='CB_RingFloorDist':
  assert image[target:target+6]==bytes.fromhex('0c380007ff8d')
  trampoline=f" dc.b {','.join('$%02X'%b for b in image[target:target+6])}\n jmp (${target+6:X}).l\n"
 elif name=='CB_Actor':
  assert image[target:target+8]==bytes.fromhex('48e701824de80008')
  trampoline=f" dc.b {','.join('$%02X'%b for b in image[target:target+8])}\n jmp (${target+8:X}).l\n"
 elif name=='CB_Hurt':
  assert image[target:target+4]==bytes.fromhex('2f096100')
  destination=target+4+struct.unpack('>h',image[target+4:target+6])[0]
  assert destination==address('CB_CommitPlayers')
  trampoline=f' move.l a1,-(sp)\n jsr (${destination:X}).l\n jmp (${target+6:X}).l\n'
 else:raise AssertionError(name)
 source=f''' org ${base:X}
 cmpi.b #{ENCOUNTER},($FFFFFF8D).w
 beq.s Measure
 jmp Trampoline
Measure:
 subq.l #4,sp
 move.w sr,-(sp)
 movem.l d0-d4/a1,-(sp)
 move.w ($FFFFFE04).w,d0
 cmp.w ($FFFF7FF0).l,d0
 beq.s SameFrame
 move.w d0,($FFFF7FF0).l
 clr.l ($FFFF7FF2).l
 clr.l ($FFFF7FF6).l
 clr.l ($FFFF7FFA).l
SameFrame:
 move.w ($FFFFFE0E).w,26(sp)
 move.w ($C00008).l,28(sp)
 movem.l (sp)+,d0-d4/a1
 move.w (sp)+,ccr
 jsr Trampoline
 move.w sr,-(sp)
 movem.l d0-d4/a1,-(sp)
 move.w ($C00008).l,d0
 addq.w #1,($FFFF7FFA).l
 move.w ($FFFFFE0E).w,d4
 cmp.w 26(sp),d4
 bne.s Skip
 move.w 28(sp),d1
 move.w d0,d2
 move.w d1,d3
 andi.w #$FF,d2
 andi.w #$FF,d3
 cmpi.w #$E4,d2
 blo.s EndH
 subi.w #$2D,d2
EndH:
 cmpi.w #$E4,d3
 blo.s StartH
 subi.w #$2D,d3
StartH:
 lsr.w #8,d0
 lsr.w #8,d1
 cmpi.w #224,d0
 bhs.s Skip
 cmpi.w #224,d1
 bhs.s Skip
 sub.w d1,d0
 bmi.s Skip
 mulu.w #211,d0
 sub.w d3,d2
 ext.l d2
 add.l d2,d0
 add.l d0,($FFFF7FF2).l
 addq.w #1,($FFFF7FF6).l
 cmp.w ($FFFF7FFC).l,d0
 bls.s Finish
 move.w d0,($FFFF7FFC).l
 bra.s Finish
Skip:
 addq.w #1,($FFFF7FF8).l
Finish:
 movem.l (sp)+,d0-d4/a1
 move.w (sp)+,ccr
 addq.l #4,sp
 rts
Trampoline:
{trampoline}
'''
 if os.environ.get('BOSS_PROFILE_DYNAMIC_ONLY')=='1':
  assert name=='CB_QueueCompound'
  source=source.replace('Measure:\n','''Measure:
 cmpi.b #$FF,$11(a6)
 bne.s NotDynamic
 cmpi.w #$9E9A,$12(a6)
 beq.s DynamicMeasure
 cmpi.w #$9EB6,$12(a6)
 beq.s DynamicMeasure
NotDynamic:
 jmp Trampoline
DynamicMeasure:
''',1)
 stem=R/f'TEMPfolder/ring-aggregate-{name}-{os.getpid()}';stem.with_suffix('.asm').write_text(source)
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert p.returncode==0,p.stdout+p.stderr
 blob=stem.with_suffix('.bin').read_bytes();assert len(blob)<768
 image[base:base+len(blob)]=blob;image[target:target+6]=struct.pack('>HI',0x4ef9,base)
 end=address('CB_EndFrame');assert image[end:end+6]==bytes.fromhex('4a38a2726718');done=end+6+24
 # Publish an inactive16-byte summary then flipits index. No torn host records.
 marker=f''' org ${base+768:X}
 move.w sr,-(sp)
 movem.l d0-d2/a1,-(sp)
 cmpi.b #{ENCOUNTER},($FFFFFF8D).w
 bne.s NoCapture
 move.w ($FFFF7C20).l,d0
 andi.w #16,d0
 eori.w #16,d0
 lea ($FFFF7C00).l,a1
 adda.w d0,a1
 move.w ($FFFFFE04).w,(a1)
 clr.l 2(a1)
 clr.l 6(a1)
 clr.l 10(a1)
 move.w ($FFFFFE04).w,d1
 cmp.w ($FFFF7FF0).l,d1
 bne.s Publish
 move.l ($FFFF7FF2).l,2(a1)
 move.l ($FFFF7FF6).l,6(a1)
 move.l ($FFFF7FFA).l,10(a1)
Publish:
 move.w d0,($FFFF7C20).l
NoCapture:
 movem.l (sp)+,d0-d2/a1
 move.w (sp)+,ccr
 tst.b ($FFFFA272).w
 bne.s Active
 jmp (${done:X}).l
Active:jmp (${end+6:X}).l
'''
 stem.with_suffix('.asm').write_text(marker);p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<=256
 assert image[base+768:base+768+len(code)]==b'\xff'*len(code)
 image[base+768:base+768+len(code)]=code;image[end:end+6]=struct.pack('>HI',0x4ef9,base+768)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);return bytes(image)
def main(name,frames=1800):
 original=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();image=patched(original,name);em.test_rom=lambda:image
 c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.word(0xf5ac,2);request_stage(c,(0x504,0x204,0x304,0x404,0x604,0x800,0x800)[ENCOUNTER-1],encounter=ENCOUNTER)
 for _ in range(600):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 c.word(0x7bd0,0);c.word(0x7bda,1)
 if os.environ.get("BOSS_MAIN_CAPTURE")=="1":c.byte(0x7d79,1)
 for _ in range(480):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 assert c.word(0x7b82)==2 and not c.word(0x7bac),(c.word(0x7b82),c.word(0x7bac),c.byte(0xff8d),c.byte(0xf600),c.word(0x7bce),c.byte(0xf5af))
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 best={};ring=address('RingLoss');bursts=peak=0;start=c.word(0xfe04)
 for video in range(frames):
  if video%300==0:
   a=next(a for a in range(0xd940,0xf500,74)if not ptr(a))
   for i in range(74):c.byte(a+i,0)
   c.word(a,ring>>16);c.word(a+2,ring);c.word(a+16,c.word(0xd010));c.word(a+20,c.word(0xd014)-24);c.word(0xfe20,99);bursts+=1
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  ix=c.word(0x7c20);assert ix in(0,16);a=0x7c00+ix
  row=dict(video=video,native=c.word(a),ticks=c.word(a+2)<<16|c.word(a+4),valid=c.word(a+6),skipped=c.word(a+8),calls=c.word(a+10),longest_ticks=c.word(a+12))
  assert row['valid']+row['skipped']==row['calls'],row
  best[row['native']]=row
  peak=max(peak,sum(ptr(a)==ring for a in range(0xd940,0xf500,74)))
 full=[r for r in best.values()if r['calls'] and r['valid']==r['calls']]
 busy=[r for r in full if r['calls']>= (24 if name=='RingLoss'else 4)]
 def stats(rows):return dict(samples=len(rows),median_calls=statistics.median(r['calls']for r in rows),median_lines=statistics.median(r['ticks']/211 for r in rows),max_lines=max(r['ticks']/211 for r in rows),median_ticks_per_call=statistics.median(r['ticks']/r['calls']for r in rows))if rows else None
 report=dict(diagnostic_only=True,encounter=ENCOUNTER,main_capture=os.environ.get('BOSS_MAIN_CAPTURE')=='1',state_saves=0,rom_sha256=hashlib.sha256(original).hexdigest(),instrumented_sha256=hashlib.sha256(image).hexdigest(),function=name,dynamic_only=os.environ.get('BOSS_PROFILE_DYNAMIC_ONLY')=='1',video_frames=frames,native_updates=(c.word(0xfe04)-start)&65535,bursts=bursts,peak_real_ring_actors=peak,all_valid=stats(full),busy_valid=stats(busy),wrapper_and_IRQ_overhead_included=True,approx_H40_ticks_per_line=211,skipped_calls=sum(r['skipped']for r in best.values()),samples=list(best.values()),performance_acceptance=False)
 suffix='-dynamic'if os.environ.get('BOSS_PROFILE_DYNAMIC_ONLY')=='1'else''
 (R/f'32x/generated/probe-native-busy-{ENCOUNTER}-{name}-{hashlib.sha256(original).hexdigest()[:8]}{suffix}.json').write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items()if k!='samples'}),flush=True)
if __name__=='__main__':
 try:main(sys.argv[1],int(sys.argv[2])if len(sys.argv)>2 else 1800);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

