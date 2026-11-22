import sys,os,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
base=t.ROM.read_bytes();a=t.address('BBZ_StreamPackedRow');b=t.address('AA_DrawFullBackgroundRow');old=struct.pack('>HI',0x4eb9,t.address('BBZ_UploadArt'));assert base[a:b].count(old)==4
src=Path('_inc/Botanic Base.asm').read_text();src=src[src.index('BBZ_UploadArt:'):];src=src[:src.index('; Spiked botanical ball:')];src=src.replace('BBZ_UploadArt:','DMA:')
const=' org $7FF00\nvdp_control_port:equ $C00004\nv_vdp_buffer2:equ $'+format(t.address('v_vdp_buffer2'),'X')+'\n cmpi.w #8,d1\n bls.s tiny\n'
tiny=f'''tiny:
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
'''
Path('TEMPfolder/aa-short-inline.asm').write_text(const+src+tiny);r=subprocess.run(['./asm68k.exe','/p','/o','ae-','TEMPfolder/aa-short-inline.asm,TEMPfolder/aa-short-inline.bin'],capture_output=True);assert not r.returncode,r.stdout
code=Path('TEMPfolder/aa-short-inline.bin').read_bytes();rom=bytearray(base);assert len(code)<=256 and rom[0x7ff00:0x80000]==bytes([255])*256
rom[0x7ff00:0x7ff00+len(code)]=code;rom[a:b]=rom[a:b].replace(old,struct.pack('>HI',0x4eb9,0x7ff00));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
p=Path('TEMPfolder/aa-release-short-inline.32x');p.write_bytes(rom);t.ROM=p
for mode in(1,3):
 try:r=t.busy('auto',0,mode,True,30,0)
 except AssertionError as e:r=e.args[0]
 print(r,flush=True)
os._exit(0)
