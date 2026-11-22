import os,sys,struct,subprocess,json
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
from test_32x_sonic import address
r=Path.cwd();folder=r/'TEMPfolder/aa-row-gather';folder.mkdir(exist_ok=True)
base=Path('TEMPfolder/aa-resident-atlas-queue/level5-direct.32x').read_bytes();rom=bytearray(base)
entry=address('BBZ_StreamTileRow');(folder/'prefix.bin').write_bytes(rom[entry:entry+8])
source=f""" org $7F000
Hook:
 cmpi.b #4,($FFFFFE10).w
 bne.w Original
 cmpi.w #4,-8(a4)
 bne.w Original
 cmpi.w #31,d6
 bne.w Original
 movem.l d0-d7/a0-a6,-(sp)
 add.w 4(a3),d4
 andi.w #$FFF0,d4
 move.w d4,d0
 lsr.w #5,d0
 andi.w #$FC,d0
 movea.w (a4,d0.w),a4
 moveq #0,d0
 move.b ($FFFFFE11).w,d0
 lsl.w #3,d0
 lea (${address('AA_RowSets'):X}).l,a2
 movea.l (a2,d0.w),a2
 move.w d4,d5
 andi.w #$F0,d5
 lsl.w #4,d5
 ori.w #$8000,d5
 andi.w #$78,d4
 lsl.w #2,d4
 move.w #$100,($A11100).l
wait:
 btst #0,($A11100).l
 bne.s wait
 moveq #1,d7
half:
 movea.l a4,a3
 lea ($FFFFC700).w,a1
 moveq #3,d6
chunk:
 moveq #0,d0
 move.b (a3)+,d0
 lsl.w #2,d0
 movea.l (a2,d0.w),a0
 adda.w d4,a0
 rept 8
 move.l (a0)+,(a1)+
 endr
 dbf d6,chunk
 lea ($FFFFC700).w,a0
 move.w #128,d1
 move.w d5,d2
 jsr (${address('BBZ_UploadArt'):X}).l
 addi.w #32,d4
 addi.w #$80,d5
 dbf d7,half
 move.w #0,($A11100).l
 movem.l (sp)+,d0-d7/a0-a6
 rts
Original:
 incbin \"TEMPfolder/aa-row-gather/prefix.bin\"
 jmp (${entry+8:X}).l
"""
(folder/'hook.asm').write_text(source)
p=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-',f'{folder}/hook.asm,{folder}/hook.bin'],capture_output=True);assert not p.returncode,p.stdout
payload=(folder/'hook.bin').read_bytes();assert rom[0x7f000:0x7f000+len(payload)]==bytes([255])*len(payload);rom[0x7f000:0x7f000+len(payload)]=payload
struct.pack_into('>HIH',rom,entry,0x4ef9,0x7f000,0x4e71);struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
(folder/'candidate.32x').write_bytes(rom)
def core(region,mode=0,act=0,time=2):
 t.em.test_rom=lambda:bytes(rom);c=t.em.Core(r/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xff98,time);c.word(0xfe10,0x400+act);c.word(0xfe02,1);c.run(480);return c
t.core=core;t.OUT=folder
try:v=t.busy('auto',4,1,True)
except AssertionError as e:v=e.args[0]
(folder/'report.json').write_text(json.dumps(v,indent=2)+'\n');print(v)
