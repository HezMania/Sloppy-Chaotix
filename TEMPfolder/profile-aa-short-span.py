import sys,os,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
base=t.ROM.read_bytes();a=t.address('BBZ_StreamPackedRow');b=t.address('AA_DrawFullBackgroundRow');old=struct.pack('>HI',0x4eb9,t.address('BBZ_UploadArt'));assert base[a:b].count(old)==4
asm=f''' org $7FF00
 tst.b ($FFFFF5DF).w
 beq.s large
 cmpi.w #8,d1
 bhi.s large
 move.l a0,d3
 move.w d2,d0
 andi.w #$3FFF,d0
 ori.w #$4000,d0
 swap d0
 rol.w #2,d2
 andi.w #3,d2
 move.w d2,d0
 ori.w #$80,d2
 move.w d2,(${t.address('v_vdp_buffer2'):X}).l
 move.l d0,($C00004).l
 lea ($C00000).l,a5
 move.l (a0)+,(a5)
 cmpi.w #8,d1
 blo.s done
 move.l (a0)+,(a5)
done:
 movea.l d3,a0
 rts
large:
 jmp (${t.address('BBZ_UploadArt'):X}).l
'''
Path('TEMPfolder/aa-short-span.asm').write_text(asm);r=subprocess.run(['./asm68k.exe','/p','/o','ae-','TEMPfolder/aa-short-span.asm,TEMPfolder/aa-short-span.bin'],capture_output=True);assert not r.returncode,r.stdout
code=Path('TEMPfolder/aa-short-span.bin').read_bytes();rom=bytearray(base);assert len(code)<=256 and rom[0x7ff00:0x80000]==bytes([255])*256
rom[0x7ff00:0x7ff00+len(code)]=code;rom[a:b]=rom[a:b].replace(old,struct.pack('>HI',0x4eb9,0x7ff00));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
p=Path('TEMPfolder/aa-release-short-span.32x');p.write_bytes(rom);t.ROM=p;orig=t.core
def core(*args,**kwargs):
 c=orig(*args,**kwargs);c.byte(0xf5df,1);return c
t.core=core
for mode in(1,3):
 try:r=t.busy('auto',0,mode,True,30,0)
 except AssertionError as e:r=e.args[0]
 print(r,flush=True)
os._exit(0)
