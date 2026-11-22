"""Compare fixed-radius lost-ring floor sensors with the unchanged legacy solver."""
import os,sys,re,struct,subprocess,json,hashlib
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
root=Path.cwd();label=os.environ['RING_FLOOR_LABEL'];f=root/'TEMPfolder'/('ring-floor-'+label);f.mkdir(exist_ok=True);rom=bytearray(Path(os.environ['RING_TEST_ROM']).read_bytes());listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text();target=t.address('RLoss_FloorDist' if label=='16' else 'ObjFloorDist');count=6912
asm=f""" org $7F000
Hook:
 movem.l d0-d7/a0-a6,-(sp)
 move.l #${t.address('TTZ_Return'):X},(a0)
 lea ($FF0100).l,a5
 lea Shapes(pc),a6
 moveq #0,d7
loop:
 moveq #0,d0
 move.w d7,d0
 divu.w #768,d0
 moveq #0,d4
 move.b (a6,d0.w),d4
 swap d0
 move.w d0,d3
 andi.w #15,d3
 addi.w #16,d3
 move.w d3,16(a0)
 move.w d0,d2
 lsr.w #6,d2
 andi.w #3,d2
 lea Phases(pc),a1
 move.b (a1,d2.w),d2
 ext.w d2
 addi.w #56,d2
 move.w d2,20(a0)
 move.w d0,d1
 lsr.w #4,d1
 andi.w #3,d1
 lsl.w #8,d1
 lsl.w #2,d1
 or.w d1,d4
 ori.w #$3000,d4
 lsr.w #8,d0
 cmpi.w #1,d0
 beq.s isolated
 cmpi.w #2,d0
 beq.s nexttile
 move.w d4,($FF00B2).l
 move.w d4,($FF00C2).l
 move.w d4,($FF00D2).l
 bra.s sensor
isolated:
 clr.w ($FF00B2).l
 move.w d4,($FF00C2).l
 clr.w ($FF00D2).l
 bra.s sensor
nexttile:
 clr.w ($FF00B2).l
 clr.w ($FF00C2).l
 move.w d4,($FF00D2).l
sensor:
 move.b #$AA,($FFFFF768).w
 jsr (${target:X}).l
 move.w d1,(a5)+
 move.b ($FFFFF768).w,(a5)+
 clr.b (a5)+
 addq.w #1,d7
 cmpi.w #{count},d7
 blo.w loop
 move.w #{count},($FFFFF5E0).w
 movem.l (sp)+,d0-d7/a0-a6
 rts
Shapes: dc.b 1,2,3,4,5,6,7,12,16
Phases: dc.b -1,0,7,15
 even
"""
(f/'hook.asm').write_text(asm);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',f'{f}/hook.asm,{f}/hook.bin'],capture_output=True);assert not p.returncode,p.stdout
payload=(f/'hook.bin').read_bytes();assert len(payload)<0x800;assert rom[0x7f000:0x7f000+len(payload)]==bytes([255])*len(payload);rom[0x7f000:0x7f000+len(payload)]=payload;index=bytes(range(256))+bytes(768);assert rom[0x7f800:0x7fc00]==bytes([255])*1024;rom[0x7f800:0x7fc00]=index;struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);t.em.test_rom=lambda:bytes(rom);c=t.em.Core(root/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);result={}
for zone in range(5):
 c.word(0xfe30,0);c.word(0xfe10,zone*256);c.word(0xfe02,1);c.run(480);assert c.byte(0xf600)==12,zone
 for a in range(0xd000,0xf500,74):t.blank(c,a)
 c.byte(0xf744,1);c.byte(0xffe1,1);c.word(0xf63a,1);c.run(4)
 # Synthetic one-chunk FG, testing the same actual shared slope/angle tables.
 c.word(0x8000,1)
 for row in range(64):c.word(0x8008+row*4,0x8400)
 c.byte(0x8400,1)
 for at in range(0x80,0x100,2):c.word(at,0)
 t.long(c,0xf796,0x7f800);t.long(c,0xf5a0,0x7f800)
 o=0xd940;t.long(c,o,0x7f000);c.byte(o+4,0x44);c.byte(o+0x1e,8);c.byte(o+0x1f,8);c.word(0xf5e0,0)
 c.buttons.add(8);c.run(1);c.buttons.clear()
 for frame in range(600):
  if c.word(0xf5e0)==count:break
  c.run(1)
 assert c.word(0xf5e0)==count,('Floor batch incomplete',zone,c.word(0xf5e0))
 data=bytes(c.byte(0x100+i) for i in range(count*4));(f/f'zone{zone}.bin').write_bytes(data)
 distances=[struct.unpack_from('>h',data,i)[0] for i in range(0,len(data),4)]
 result[zone]=dict(cases=count,sha256=hashlib.sha256(data).hexdigest(),negative=sum(v<0 for v in distances),zero=sum(v==0 for v in distances),positive=sum(v>0 for v in distances),raw_angles=len(set(data[2::4])))
 print(zone,result[zone],flush=True)
 c.word(0xf63a,0);c.byte(0xffe1,0)
(f/'report.json').write_text(json.dumps(result,indent=2));os._exit(0)
