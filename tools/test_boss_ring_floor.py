"""Boss fixed-radius ring floor vs unchanged generic native solver.

Real stage data and synthetic shared collision shapes, all flips/columns,
ship translations, negative coordinates, finite BG edges, and register ABI.
"""
import os,sys,struct,subprocess,json,hashlib
from pathlib import Path
import test_mm_32x as t
ROOT=Path(__file__).resolve().parents[1]
t.ROM=Path(os.environ.get('ENGINE_TEST_ROM',str(t.ROM)))

def main():
 out=ROOT/'TEMPfolder/boss-ring-floor-proof';out.mkdir(exist_ok=True)
 dispatch=os.environ.get('BOSS_RING_FLOOR_DISPATCH')=='1'
 fast=t.address('RLoss_FloorDist' if dispatch else 'CB_RingFloorDist');generic=t.address('FindFloorNative');idle=t.address('TTZ_Return')
 original_fast=fast;prototype=os.environ.get('BOSS_RING_ZERO_PROTOTYPE')=='1'
 assert not (dispatch and prototype),'Use the compiled candidate for dispatch parity'
 prototype_code=b''
 if prototype:
  image=t.ROM.read_bytes();assert image[0x95A00:0x95C00]==b'\xff'*512
  assert image[original_fast:original_fast+8]==bytes.fromhex('3628001034280014'),'Prototype trampoline requires the immutable pre-shortcut entry'
  prefix=(ROOT/'_inc/Chaotix Boss Ring Floor.asm').read_text().split('CB_RingFloorNative:')[0]
  prefix=prefix.replace('CB_RingFloorNative','PrototypeFallback')
  source=' include "Constants.asm"\n include "Variables.asm"\n'+f'CB_Kai_Primary: equ ${t.address("CB_Kai_Primary"):X}\n org $95A00\n'+prefix+'\nPrototypeFallback:\n dc.b '+','.join('$%02X'%v for v in image[original_fast:original_fast+8])+f'\n jmp (${original_fast+8:X}).l\n'
  (out/'prototype.asm').write_text(source)
  p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',f'{out}/prototype.asm,{out}/prototype.bin'],capture_output=True);assert not p.returncode,p.stdout+p.stderr
  prototype_code=(out/'prototype.bin').read_bytes();assert len(prototype_code)<512
  fast=0x95A00
 hook_base=0x95000 if t.ROM.read_bytes()[0x95000:0x95c00]==b'\xff'*0xc00 else 0x95400
 asm=f""" include \"Constants.asm\"
 include \"Variables.asm\"
 org ${hook_base:X}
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
 move.w d4,($FF00B2).l
 move.w d4,($FF00C2).l
 move.w d4,($FF00D2).l
 addi.b #37,d4
 eori.w #$C00,d4
 move.w d4,($FF0132).l
 move.w d4,($FF0142).l
 move.w d4,($FF0152).l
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
 if prototype:assert len(payload)<=0xA00,'Parity hook overlaps the isolated shortcut prototype'
 rom=bytearray(t.ROM.read_bytes());assert hook_base+len(payload)<=0x95800 and rom[hook_base:hook_base+len(payload)]==b'\xff'*len(payload),'Floor oracle would overwrite resident code'
 assert rom[0x95c00:0x96000]==b'\xff'*0x400,'Floor oracle synthetic index gap occupied'
 helper=t.address('CB_RingFloorDist')
 compiled_zero_guard=rom[helper:helper+6]==bytes.fromhex('0c380007ff8d')
 if os.environ.get('BOSS_RING_REQUIRE_ZERO_GUARD')=='1':assert compiled_zero_guard,'Candidate omitted the guarded Kai shortcut'
 kai_primary=t.address('CB_Kai_Primary')
 assert rom[kai_primary:kai_primary+1024]==bytes(1024),'Kai primary-zero shortcut requires its exact original all-zero index'
 rom[hook_base:hook_base+len(payload)]=payload;rom[0x95C00:0x96000]=bytes(range(256))+bytes(768)
 if prototype:rom[0x95A00:0x95A00+len(prototype_code)]=prototype_code
 struct.pack_into('>H',rom,0x18E,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 t.em.test_rom=lambda:bytes(rom);c=t.em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 results=[]
 scenes=((2,0x204),(3,0x304),(4,0x404),(5,0x604),(6,0x800),(7,0x800))
 if dispatch:scenes+=((0,0),(0,0x300),(0,0x600))
 for encounter,stage in scenes:
  for synthetic in ((False,True)if encounter in (4,7) else(False,)):
   c.word(0xf63a,0);c.byte(0xffe1,0)
   for at in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(at,2)
   __import__('test_level_entry').request_stage(c,stage,encounter=encounter)
   settled=0
   for loading in range(1200):
    c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
    settled=settled+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
    if settled==4:break
   assert settled==4,('Entry',encounter,c.byte(0xf600),c.byte(0xd005))
   if encounter==7 and not synthetic:
    active_primary=c.word(0xf796)<<16|c.word(0xf798)
    assert active_primary==kai_primary,('Kai shortcut predicate is not active',hex(active_primary),hex(kai_primary))
   for a in range(0xd940,0xf500,74):t.blank(c,a)
   for a in(0xd000,0xd4a0):t.long(c,a,idle);c.byte(a+5,2)
   c.byte(0xf744,1)
   if synthetic:
    for at in range(0x80,0x180,2):c.word(at,0)
    for at in(0x8000,0x8002,0x8004,0x8006):c.word(at,1)
    for row in range(64):c.word(0x8008+row*4,0x8400);c.word(0x800a+row*4,0x8500)
    c.byte(0x8400,1);c.byte(0x8500,2);t.long(c,0xf796,0x95C00)
   a=0xd940;t.long(c,a,hook_base);c.byte(a+4,0x44);c.byte(a+0x1e,8);c.byte(a+0x1f,8);c.word(0xf5ec,int(synthetic));c.word(0xf5e0,0)
   c.byte(0xffe1,0);c.word(0xf63a,0);c.run(1)
   for frame in range(2000):
    if c.word(0xf5e0):break
    c.run(8)
   status=c.word(0xf5e0)
   row=dict(encounter=encounter,stage=hex(stage),synthetic=synthetic,cases=65536 if synthetic else 8192,status=status,hash=hex(c.word(0xf5d0)<<16|c.word(0xf5d2)),negative=c.word(0xf5d4),zero=c.word(0xf5d6),positive=c.word(0xf5d8),video_frames=frame*8)
   results.append(row);print(row,flush=True)
   if status!=1:
    import test_egg_barrier as dbg
    chunks=dbg.state_chunks(c)
    print('DEBUG',c.byte(0xf600),c.byte(0xd005),hex(c.word(0xd940)<<16|c.word(0xd942)),[hex(v)for v in struct.unpack('<24I',chunks[1])],flush=True)
   assert status==1,('Boss ring floor mismatch/ABI',row,'index',c.word(0xf5e2),'generic',hex(c.word(0xf5e4)),'fast',hex(c.word(0xf5e6)))
   assert row['negative']+row['zero']+row['positive']==row['cases'],row
 report=dict(rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),compiled_zero_index_guard=compiled_zero_guard,in_memory_zero_index_prototype=prototype,actual_dispatch=dispatch,ordinary_TTZ_SSZ_CTTZ_fallback=dispatch,fast_address=hex(fast),generic_address=hex(generic),cases=sum(r['cases']for r in results),primary_nonplayer=True,D7_A5_A6_preserved=True,Kai_all1024_primary_indices_zero=True,Kai_replacement_index_fallback=True,results=results)
 (ROOT/'32x/generated/test-boss-ring-floor-equivalence.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT',json.dumps(main()),flush=True)
 except BaseException:
  import traceback;traceback.print_exc();sys.stdout.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)

