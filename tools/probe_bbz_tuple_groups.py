"""No-save BBZ tuple-constructor attribution by source group captured before helper.

Includes wrapper overhead and instrumentation/phase bias; not NTSC acceptance.
"""
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from boss_combat_entry import enter
R=Path(__file__).resolve().parents[1]
GROUPS=('CB_sub_8B280C','CB_loc_8B298C','CB_sub_8B30D6','CB_sub_8B32AA','CB_sub_8B2FAE','CB_sub_8B338E','CB_sub_8B3486','CB_sub_8B355C','CB_sub_8B366C','CB_sub_8B2804','CB_sub_8B39C6','CB_sub_8B2804','CB_sub_8B3AAA','CB_sub_8B3B9E','CB_sub_8B3C86','other_kind_or_group')
def main():
 raw=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();target=address('CB_sub_8B3968');assert raw[target:target+8]==bytes.fromhex('206e001048680019')
 base=0x95400;assert raw[base:base+1024]==b'\xff'*1024
 source=f""" org ${base:X}
 move.w sr,-(sp)
 cmpi.b #2,($FFFFFF8D).w
 beq.s Scoped
 move.w (sp)+,ccr
 jmp Trampoline
Scoped:
 move.w (sp)+,ccr
Measure:
 subq.l #8,sp
 move.w sr,-(sp)
 movem.l d0-d4/a1,-(sp)
 moveq #0,d0
 move.b $24(a6),d0
 cmpi.w #$110,6(a6)
 bne.s Other
 cmpi.w #$1C,d0
 bhi.s Other
 btst #0,d0
 bne.s Other
 lsl.w #3,d0
 bra.s Classified
Other:move.w #$F0,d0
Classified:
 move.w d0,26(sp)
 move.w ($FFFFFE0E).w,28(sp)
 move.w ($C00008).l,30(sp)
 movem.l (sp)+,d0-d4/a1
 move.w (sp)+,ccr
 jsr Trampoline
 move.w sr,-(sp)
 movem.l d0-d4/a1,-(sp)
 move.w ($C00008).l,d0
 addq.w #1,($FFFF7D80).l
 move.w 26(sp),d4
 lea ($FFFF7E00).l,a1
 adda.w d4,a1
 addq.l #1,4(a1)
 move.w ($FFFFFE0E).w,d4
 cmp.w 28(sp),d4
 bne.s Skip
 move.w 30(sp),d1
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
 add.l d0,(a1)
 addq.l #1,8(a1)
 bra.s Finish
Skip:addq.l #1,12(a1)
Finish:
 addq.w #1,($FFFF7D80).l
 movem.l (sp)+,d0-d4/a1
 move.w (sp)+,ccr
 addq.l #8,sp
 rts
Trampoline:
 dc.b $20,$6E,$00,$10,$48,$68,$00,$19
 jmp (${target+8:X}).l
"""
 stem=R/f'TEMPfolder/bbz-tuple-profile-{os.getpid()}';stem.with_suffix('.asm').write_text(source);p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 blob=stem.with_suffix('.bin').read_bytes();assert len(blob)<1024
 image=bytearray(raw);image[base:base+len(blob)]=blob;image[target:target+6]=struct.pack('>HI',0x4ef9,base);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 em.test_rom=lambda:bytes(image);c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 entry=enter(c,0x204,2)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 def sample():
  version=c.word(0x7d80)
  if version&1:return None
  values=[tuple(ptr(0x7e00+i*16+j*4)for j in range(4))for i in range(16)]
  return values if c.word(0x7d80)==version else None
 for a in range(0x7e00,0x7f00,2):c.word(a,0)
 c.word(0x7d80,0);start=c.word(0xfe04);ring=address('RingLoss');slots=range(0xd940,0xf500,74);bursts=peak=0;rows=None;skipped=0;phases=set()
 for video in range(1800):
  if video%300==0:
   a=next(a for a in slots if not ptr(a))
   for i in range(74):c.byte(a+i,0)
   c.word(a,ring>>16);c.word(a+2,ring);c.word(a+16,c.word(0xd010));c.word(a+20,c.word(0xd014)-24);c.word(0xfe20,99);bursts+=1
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1);peak=max(peak,sum(ptr(a)==ring for a in slots))
  root=c.word(0x9e80)
  if root:phases.add(c.byte(root+0x25))
  current=sample()
  if current is None:skipped+=1
  else:rows=current
 assert rows is not None
 updates=(c.word(0xfe04)-start)&65535
 groups=[]
 for i,(ticks,calls,measured,crossed)in enumerate(rows):
  if calls:groups.append(dict(group=hex(i*2)if i<15 else'other',source_callback=GROUPS[i],total_HV_ticks=ticks,total_scanlines=ticks/211,calls=calls,measured_calls=measured,excluded_blank_or_IRQ=crossed,mean_measured_scanlines=ticks/211/measured if measured else None,weighted_scanlines_per_native_update=ticks/211/updates))
 groups.sort(key=lambda x:x['total_HV_ticks'],reverse=True)
 r=dict(base_rom_sha256=hashlib.sha256(raw).hexdigest(),diagnostic_rom_sha256=hashlib.sha256(image).hexdigest(),video_frames=1800,native_updates=updates,ring_bursts=bursts,peak_ring_actors=peak,source_root_phases=sorted(phases),measured_routine="CB_sub_8B3968",group_classified_before_callback=True,invalid_or_other_kind_bucket=True,source_all_GPR_CCR_preserved=True,atomic_counter_snapshot_skips=skipped,source_fixed_window=True,no_state_save_load=True,workload_not_reduced=True,groups=groups,limitations='Wrapper call/restore overhead and phase/ring-feedback bias included; crossing blank/IRQ excluded. Cumulative counters, not timing acceptance.')
 (R/'32x/generated/probe-bbz-tuple-groups.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
