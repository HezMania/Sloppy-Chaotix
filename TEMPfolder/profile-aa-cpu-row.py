import sys,os,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
base=t.ROM.read_bytes();a=t.address('BBZ_StreamPackedRow');b=t.address('AA_DrawFullBackgroundRow');old=struct.pack('>HI',0x4eb9,t.address('BBZ_UploadArt'));assert base[a:b].count(old)==4
asm=f''' org $7FF00
 tst.b ($FFFFF5DF).w
 bne.s cpu
 jmp (${t.address('BBZ_UploadArt'):X}).l
cpu:
 move.w d2,d0
 andi.w #$3FFF,d0
 ori.w #$4000,d0
 swap d0
 rol.w #2,d2
 andi.w #3,d2
 move.w d2,d0
 move.l d0,($C00004).l
 lea ($C00000).l,a5
 lsr.w #2,d1
 subq.w #1,d1
copy:
 move.l (a0)+,(a5)
 dbf d1,copy
 rts
'''
Path('TEMPfolder/aa-cpu-row.asm').write_text(asm);r=subprocess.run(['./asm68k.exe','/p','/o','ae-','TEMPfolder/aa-cpu-row.asm,TEMPfolder/aa-cpu-row.bin'],capture_output=True);assert not r.returncode,r.stdout
code=Path('TEMPfolder/aa-cpu-row.bin').read_bytes();rom=bytearray(base);assert len(code)<=256 and rom[0x7ff00:0x80000]==bytes([255])*256
rom[0x7ff00:0x7ff00+len(code)]=code;rom[a:b]=rom[a:b].replace(old,struct.pack('>HI',0x4eb9,0x7ff00));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
p=Path('TEMPfolder/aa-release-cpu-row.32x');p.write_bytes(rom);t.ROM=p;oldcore=t.core
def core(*args,**kwargs):
 c=oldcore(*args,**kwargs);c.byte(0xf5df,1);return c
t.core=core
for mode in(1,3):
 try:r=t.busy('auto',0,mode,True,30,0)
 except AssertionError as e:r=e.args[0]
 print(r,flush=True)
os._exit(0)
