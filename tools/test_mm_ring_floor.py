"""Native MM fixed-radius ring floor vs generic dual-plane solver.

Real stage data and synthetic shared collision shapes, all flips/columns,
ship translations, negative coordinates, finite BG edges, and register ABI.
"""
import os,sys,struct,subprocess,json,hashlib
from pathlib import Path
import test_mm_32x as t
ROOT=Path(__file__).resolve().parents[1]

def main():
 out=ROOT/'TEMPfolder/mm-ring-floor-proof';out.mkdir(exist_ok=True)
 fast=t.address('MM_RingFloorDist');generic=t.address('MM_FindFloorDual');idle=t.address('TTZ_Return')
 asm=f""" include \"Constants.asm\"
 include \"Variables.asm\"
 org $95000
Hook:
 movem.l d0-d7/a0-a6,-(sp)
 move.l #${idle:X},(a0)
 move.l (v_mm_motion).w,-(sp)
 clr.l ($FFFFF5D0).w
 clr.l ($FFFFF5D4).w
 clr.l ($FFFFF5D8).w
 clr.w ($FFFFF5DC).w
 movea.l #$FF0100,a5
 movea.l #$FF7FF0,a6
 moveq #0,d7
loop:
 move.w d7,d0
 lsr.w #7,d0
 andi.w #7,d0
 lsl.w #2,d0
 lea Translations(pc),a1
 move.l (a1,d0.w),(v_mm_motion).w
 tst.w ($FFFFF5EC).w
 bne.w synthetic
 move.w d7,d0
 mulu.w #73,d0
 andi.w #$1FFF,d0
 subi.w #256,d0
 move.w d0,obX(a0)
 move.w d7,d0
 mulu.w #157,d0
 andi.w #$FFF,d0
 subi.w #128,d0
 move.w d0,obY(a0)
 move.w d7,d0
 andi.w #63,d0
 cmpi.w #16,d0
 bhs.w sensor
 add.w d0,d0
 lea XEdges(pc),a1
 move.w (a1,d0.w),d3
 cmpi.w #$4000,d3
 bne.s edgeX
 move.w (v_lvllayout+2).w,d3
 lsl.w #7,d3
edgeX:
 move.w d3,obX(a0)
 lea YEdges(pc),a1
 move.w (a1,d0.w),d2
 cmpi.w #$4000,d2
 bne.s edgeY
 move.w (v_lvllayout+6).w,d2
 lsl.w #7,d2
edgeY:
 move.w d2,obY(a0)
 bra.w sensor
synthetic:
 move.w d7,d4
 lsr.w #8,d4
 andi.w #$FF,d4
 move.w d7,d0
 lsr.w #6,d0
 andi.w #3,d0
 lsl.w #8,d0
 lsl.w #2,d0
 or.w d0,d4
 ori.w #$1000,d4
 move.w d4,($FF4032).l
 move.w d4,($FF4042).l
 move.w d4,($FF4052).l
 addi.b #37,d4
 eori.w #$C00,d4
 move.w d4,($FF40B2).l
 move.w d4,($FF40C2).l
 move.w d4,($FF40D2).l
 move.w d7,d3
 lsr.w #2,d3
 andi.w #15,d3
 addi.w #16,d3
 move.w d3,obX(a0)
 move.w d7,d0
 andi.w #3,d0
 lea Phases(pc),a1
 move.b (a1,d0.w),d2
 ext.w d2
 addi.w #56,d2
 move.w d2,obY(a0)
sensor:
 move.w obX(a0),d3
 move.w obY(a0),d2
 addq.w #8,d2
 lea (v_anglebuffer).w,a4
 move.b #$AA,(a4)
 movea.w #16,a3
 moveq #0,d6
 moveq #13,d5
 move.l d7,-(sp)
 move.l a5,-(sp)
 move.l a6,-(sp)
 jsr (${generic:X}).l
 cmp.l 8(sp),d7
 bne.w abiGeneric
 cmpa.l 4(sp),a5
 bne.w abiGeneric
 cmpa.l (sp),a6
 bne.w abiGeneric
 move.w d1,-(sp)
 jsr (${fast:X}).l
 cmp.l 10(sp),d7
 bne.w abiFast
 cmpa.l 6(sp),a5
 bne.w abiFast
 cmpa.l 2(sp),a6
 bne.w abiFast
 cmp.w (sp),d1
 bne.s mismatch
 addq.l #2,sp
 lea 12(sp),sp
 move.l ($FFFFF5D0).w,d0
 rol.l #1,d0
 eor.w d1,d0
 move.l d0,($FFFFF5D0).w
 tst.w d1
 bmi.s negative
 beq.s zero
 addq.w #1,($FFFFF5D8).w
 bra.s next
negative:
 addq.w #1,($FFFFF5D4).w
 bra.s next
zero:
 addq.w #1,($FFFFF5D6).w
next:
 addq.w #1,d7
 tst.w ($FFFFF5EC).w
 bne.s syntheticLimit
 cmpi.w #8192,d7
 blo.w loop
 bra.s done
syntheticLimit:
 tst.w d7
 bne.w loop
done:
 move.w #1,($FFFFF5E0).w
 bra.s finish
mismatch:
 move.w d7,($FFFFF5E2).w
 move.w (sp),($FFFFF5E4).w
 move.w d1,($FFFFF5E6).w
 addq.l #2,sp
 lea 12(sp),sp
 move.w #$FFFF,($FFFFF5E0).w
 bra.s finish
abiFast:
 addq.l #2,sp
abiGeneric:
 move.w d7,($FFFFF5E2).w
 lea 12(sp),sp
 move.w #$FFFE,($FFFFF5E0).w
finish:
 move.l (sp)+,(v_mm_motion).w
 movem.l (sp)+,d0-d7/a0-a6
 rts
Translations: dc.w 0,0,16,0,-16,0,0,16,0,-16,128,-128,-256,256,640,32
XEdges: dc.w -129,-128,-17,-16,-1,0,1,15,16,127,128,255,256,511,512,$4000
YEdges: dc.w -129,-128,-17,-16,-1,0,1,15,16,127,128,255,256,511,512,$4000
Phases: dc.b -1,0,7,15
 even
""".replace('\"','"')
 (out/'hook.asm').write_text(asm)
 result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',f'{out}/hook.asm,{out}/hook.bin'],cwd=ROOT,capture_output=True);assert result.returncode==0,(result.stdout+result.stderr).decode(errors='replace')
 payload=(out/'hook.bin').read_bytes();assert len(payload)<0xC00,len(payload)
 rom=bytearray(t.ROM.read_bytes());assert rom[0x95000:0x96000]==bytes([255])*0x1000,'MM oracle ROM gap occupied'
 rom[0x95000:0x95000+len(payload)]=payload;rom[0x95C00:0x96000]=bytes(range(256))+bytes(768)
 struct.pack_into('>H',rom,0x18E,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 t.em.test_rom=lambda:bytes(rom);c=t.em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 results=[]
 for act in range(5):
  for synthetic in (False,True):
   c.word(0xf63a,0);c.byte(0xffe1,0);c.word(0xff8e,2);c.word(0xfe10,0x500+act);c.word(0xfe02,1);c.run(480);assert c.byte(0xf600)==12
   if 'MM_RingHeightOffsetsCached: equ 1' in (ROOT/'_inc/MM Collision Flags.asm').read_text():
    primary=c.word(0xf796)<<16|c.word(0xf798)
    assert [c.word(0x6400+i*2) for i in range(1024)]==[rom[primary+i]<<4 for i in range(1024)],('Resident ring offsets',act)
   for a in range(0xd940,0xf500,74):t.blank(c,a)
   for a in(0xd000,0xd4a0):t.long(c,a,idle)
   c.byte(0xf744,1)
   if synthetic:
    for at in range(0x4000,0x4100,2):c.word(at,0)
    for at in(0x8000,0x8002,0x8004,0x8006):c.word(at,1)
    for row in range(64):c.word(0x8008+row*4,0x8400);c.word(0x800a+row*4,0x8500)
    c.byte(0x8400,128);c.byte(0x8500,129);t.long(c,0xf796,0x95C00)
    # The synthetic test replaces the immutable primary map. Rebuild its
    # derived height offsets exactly as level loading does for real maps.
    if 'MM_RingHeightOffsetsCached: equ 1' in (ROOT/'_inc/MM Collision Flags.asm').read_text():
     for i in range(1024):c.word(0x6400+i*2,rom[0x95c00+i]<<4)
   a=0xd940;t.long(c,a,0x95000);c.byte(a+4,0x44);c.byte(a+0x1e,8);c.byte(a+0x1f,8);c.word(0xf5ec,int(synthetic));c.word(0xf5e0,0)
   c.byte(0xffe1,1);c.word(0xf63a,1);c.buttons.add(8);c.run(1);c.buttons.clear()
   for frame in range(2000):
    if c.word(0xf5e0):break
    c.run(8)
   status=c.word(0xf5e0)
   row=dict(act=act+1,synthetic=synthetic,cases=65536 if synthetic else 8192,status=status,hash=hex(c.word(0xf5d0)<<16|c.word(0xf5d2)),negative=c.word(0xf5d4),zero=c.word(0xf5d6),positive=c.word(0xf5d8),video_frames=frame*8)
   results.append(row);print(row,flush=True)
   assert status==1,('MM ring floor mismatch/ABI',row,'index',c.word(0xf5e2),'generic',hex(c.word(0xf5e4)),'fast',hex(c.word(0xf5e6)))
   assert row['negative']+row['zero']+row['positive']==row['cases'],row
 report=dict(rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),fast_address=hex(fast),generic_address=hex(generic),cases=sum(r['cases']for r in results),primary_nonplayer=True,D7_A5_A6_preserved=True,results=results)
 (ROOT/'32x/generated/test-mm-ring-floor-equivalence.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT',json.dumps(main()),flush=True)
 except BaseException:
  import traceback;traceback.print_exc();sys.stdout.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)

