"""Independent MM raw dual-sensor equivalence against the original algorithms."""
import os,sys,re,struct,subprocess,json,hashlib
from pathlib import Path
import test_mm_32x as t
ROOT=Path(__file__).resolve().parents[1]

def main():
 out=ROOT/'TEMPfolder/mm-dual-sensor-proof';out.mkdir(exist_ok=True)
 def reference(kind):
  try:return t.address('MM_Find'+kind+'DualReference')
  except (TypeError,IndexError,AssertionError):return t.address('MM_Find'+kind+'Dual')
 config=(ROOT/'_inc/MM Config.asm').read_text();wrappers=config[config.index('MM_FindFloorDual:'):config.index('MM_FindFloorDualReference:')]
 asm=' include "Constants.asm"\n include "Variables.asm"\n'
 for name in ('AngleMap','CollArray1','CollArray2'):asm+=f'{name}: equ ${t.address(name):X}\n'
 asm+=' org $7F000\n'+wrappers+' include "_inc/MM Fast Sensors.asm"\n'
 asm+=f'''
Hook:
 movem.l d0-d7/a0-a6,-(sp)
 move.l #${t.address('TTZ_Return'):X},(a0)
 move.l (v_mm_motion).w,-(sp)
 clr.l ($FFFFF5C0).w
 clr.w ($FFFFF5E0).w
 moveq #0,d7
Loop:
 move.w d7,d0
 lsr.w #7,d0
 andi.w #7,d0
 lsl.w #2,d0
 lea Translations(pc),a1
 move.l (a1,d0.w),(v_mm_motion).w
 tst.w ($FFFFF5EC).w
 bne.w Synthetic
 move.w d7,d2
 mulu.w #157,d2
 andi.w #$FFF,d2
 subi.w #128,d2
 move.w d7,d3
 mulu.w #73,d3
 andi.w #$1FFF,d3
 subi.w #256,d3
 bra.w Sensor
Synthetic:
 clr.l (v_mm_motion).w
 move.w d7,d4
 lsr.w #8,d4
 andi.w #$FF,d4
 move.w d7,d0
 lsr.w #6,d0
 andi.w #3,d0
 lsl.w #8,d0
 lsl.w #2,d0
 or.w d0,d4
 btst #3,($FFFFF5EF).w
 beq.s AllSolid
 move.w d7,d0
 lsr.w #8,d0
 andi.w #15,d0
 ror.w #4,d0
 or.w d0,d4
 bra.s SolidReady
AllSolid:
 ori.w #$F000,d4
SolidReady:
 lea ($FF4000).l,a1
 moveq #63,d0
FillFG:
 move.w d4,(a1)+
 dbf d0,FillFG
 addi.b #37,d4
 eori.w #$C00,d4
 moveq #63,d0
FillBG:
 move.w d4,(a1)+
 dbf d0,FillBG
 move.w d7,d3
 lsr.w #2,d3
 andi.w #15,d3
 addi.w #16,d3
 move.w d7,d0
 andi.w #3,d0
 lea Phases(pc),a1
 move.b (a1,d0.w),d2
 ext.w d2
 addi.w #32,d2
Sensor:
 movea.l #$FFFFD000,a0
 move.b #4,obRender(a0)
 btst #2,($FFFFF5EF).w
 beq.s Primary
 bset #6,obRender(a0)
Primary:
 moveq #13,d5
 btst #0,($FFFFF5EF).w
 beq.s TopSolid
 moveq #14,d5
TopSolid:
 moveq #0,d6
 movea.w #16,a3
 btst #1,($FFFFF5EF).w
 beq.s Forward
 move.w #$1800,d6
 movea.w #-16,a3
Forward:
 lea (v_anglebuffer).w,a4
 movea.l #$FF0100,a5
 movea.l #$FF7FF0,a6
 move.b #$AA,(a4)
 movem.l d0-d7/a0-a6,-(sp)
 btst #0,($FFFFF5EF).w
 bne.s RefWall
 jsr (${reference('Floor'):X}).l
 bra.s RefDone
RefWall:
 jsr (${reference('Wall'):X}).l
RefDone:
 move.w d1,($FFFFF5D0).w
 move.l a1,($FFFFF5D4).w
 move.b (a4),($FFFFF5D8).w
 movem.l (sp),d0-d7/a0-a6
 btst #0,($FFFFF5EF).w
 bne.s FastWall
 bsr.w MM_FindFloorDual
 bra.s FastDone
FastWall:
 bsr.w MM_FindWallDual
FastDone:
 cmp.w ($FFFFF5D0).w,d1
 bne.w FailDistance
 cmpa.l ($FFFFF5D4).w,a1
 bne.w FailPointer
 move.b (a4),d0
 cmp.b ($FFFFF5D8).w,d0
 bne.w FailAngle
 cmp.l 8(sp),d2
 bne.w FailABI
 cmp.l 12(sp),d3
 bne.w FailABI
 cmp.l 20(sp),d5
 bne.w FailABI
 cmp.l 24(sp),d6
 bne.w FailABI
 cmp.l 28(sp),d7
 bne.w FailABI
 cmpa.l 44(sp),a3
 bne.w FailABI
 cmpa.l 48(sp),a4
 bne.w FailABI
 cmpa.l 52(sp),a5
 bne.w FailABI
 cmpa.l 56(sp),a6
 bne.w FailABI
 lea 60(sp),sp
 move.l ($FFFFF5C0).w,d0
 rol.l #1,d0
 eor.w d1,d0
 move.l d0,($FFFFF5C0).w
 addq.w #1,d7
 tst.w ($FFFFF5EC).w
 bne.s SyntheticLimit
 cmpi.w #4096,d7
 blo.w Loop
 bra.s Done
SyntheticLimit:
 tst.w d7
 bne.w Loop
Done:
 move.w #1,($FFFFF5E0).w
 bra.s Finish
FailDistance:
 moveq #-1,d0
 bra.s Failed
FailPointer:
 moveq #-2,d0
 bra.s Failed
FailAngle:
 moveq #-3,d0
 bra.s Failed
FailABI:
 moveq #-4,d0
Failed:
 move.w d0,($FFFFF5E0).w
 move.w d7,($FFFFF5E2).w
 move.w d1,($FFFFF5E4).w
 move.l a1,($FFFFF5E8).w
 lea 60(sp),sp
Finish:
 move.l (sp)+,(v_mm_motion).w
 movem.l (sp)+,d0-d7/a0-a6
 rts
Translations: dc.w 0,0,16,0,-16,0,0,16,0,-16,128,-128,-256,256,640,32
Phases: dc.b -1,0,7,15
 even
'''
 (out/'hook.asm').write_text(asm)
 r=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',f'{out}/hook.asm,{out}/hook.bin,,{out}/hook.lst'],cwd=ROOT,capture_output=True);assert r.returncode==0,(r.stdout+r.stderr).decode(errors='replace')
 binary=(out/'hook.bin').read_bytes();assert len(binary)<0xC00,len(binary)
 listing=(out/'hook.lst').read_text();hook=int(re.search(r'^([0-9A-F]+)[^\n]*\bHook:',listing,re.M)[1],16)
 rom=bytearray(t.ROM.read_bytes());assert rom[0x7F000:0x80000]==b'\xff'*4096
 rom[0x7F000:0x7F000+len(binary)]=binary;rom[0x7FC00:0x80000]=bytes(range(256))+bytes(reversed(range(256)))+bytes(512)
 struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 t.em.test_rom=lambda:bytes(rom);c=t.em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 rows=[]
 for act in range(5):
  for synthetic in (False,True)if act==0 else (False,):
   for mode in range(16 if synthetic else 8):
    c.word(0xf63a,0);c.byte(0xffe1,0);c.word(0xff8e,2);c.word(0xfe10,0x500+act);c.word(0xfe02,1);c.run(480)
    assert c.byte(0xf600)==12
    for a in range(0xd940,0xf500,74):t.blank(c,a)
    for a in(0xd000,0xd4a0):t.long(c,a,t.address('TTZ_Return'))
    c.byte(0xf744,1)
    if synthetic:
     for at in(0x8000,0x8002,0x8004,0x8006):c.word(at,1)
     for row in range(64):c.word(0x8008+row*4,0x8400);c.word(0x800a+row*4,0x8500)
     c.byte(0x8400,128);c.byte(0x8500,129);t.long(c,0xf796,0x7FC00);t.long(c,0xf5a0,0x7FD00)
    t.long(c,0xd940,hook);c.word(0xf5ec,int(synthetic));c.byte(0xf5ef,mode);c.word(0xf5e0,0)
    c.byte(0xffe1,1);c.word(0xf63a,1);c.buttons.add(8);c.run(1);c.buttons.clear()
    for frame in range(4000):
     if c.word(0xf5e0):break
     c.run(8)
    result=dict(act=act+1,synthetic=synthetic,mode=mode,status=c.word(0xf5e0),cases=65536 if synthetic else 4096,hash=hex(c.word(0xf5c0)<<16|c.word(0xf5c2)))
    print(result,flush=True);rows.append(result)
    assert result['status']==1,('Raw sensor mismatch',result,'index',c.word(0xf5e2),'expected distance',hex(c.word(0xf5d0)),'actual',hex(c.word(0xf5e4)),'expected A1',hex(c.word(0xf5d4)<<16|c.word(0xf5d6)),'actual A1',hex(c.word(0xf5e8)<<16|c.word(0xf5ea)))
 report=dict(rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),candidate_code_sha256=hashlib.sha256(binary).hexdigest(),cases=sum(r['cases']for r in rows),D1_angle_A1_equal=True,preserved_registers='D2/D3/D5/D6/D7/A3/A4/A5/A6',results=rows)
 (ROOT/'32x/generated/test-mm-dual-sensor-equivalence.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT',json.dumps(main()),flush=True)
 except BaseException:
  import traceback;traceback.print_exc();sys.stdout.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)

