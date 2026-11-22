import sys,os,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
base=t.ROM.read_bytes();start=t.address('BBZ_StreamPackedRow');stolen=base[start:start+10]
s=Path('_inc/BBZ Stream Tile Row.asm').read_text();s=s[s.index('        movem.l d0-d7/a0-a6,-(sp)'):s.index('        include ')];s='PrototypeCPUFG:\n'+s.replace('jsr (SSZ_UploadTerrainRow).l','bsr.w CPUCopy')
refs=('v_zone','v_act','BBZ_TileRows','SSZ_RowSets','AA_RowSets','AA_VariantOffset','SSZ_VariantOffset','vdp_control_port','v_vdp_buffer2');const=' org $7FC00\nid_AA:equ 4\nid_SSZ:equ 3\n'+''.join(n+':equ $'+format(t.address(n),'X')+'\n' for n in refs)
const+='stopZ80:macro\n move.w #$100,($A11100).l\n endm\nwaitZ80:macro\n.w:\n btst #0,($A11100).l\n bne.s .w\n endm\nstartZ80:macro\n move.w #0,($A11100).l\n endm\n'
wrap=f''' tst.b ($FFFFF5DF).w
 beq.s fallback
 cmpa.w #$8008,a4
 bne.s fallback
 cmpi.b #4,($FFFFFE10).w
 beq.w PrototypeCPUFG
fallback:
 dc.b {','.join('$'+format(b,'02X') for b in stolen)}
 jmp (${start+10:X}).l
'''
copy='''CPUCopy:
 move.w d2,d0
 andi.w #$3FFF,d0
 ori.w #$4000,d0
 swap d0
 rol.w #2,d2
 andi.w #3,d2
 move.w d2,d0
 ori.w #$80,d2
 move.w d2,(v_vdp_buffer2).w
 move.l d0,($C00004).l
 lea ($C00000).l,a5
 lsr.w #2,d1
 subq.w #1,d1
.copy:
 move.l (a0)+,(a5)
 dbf d1,.copy
 rts
'''
Path('TEMPfolder/aa-cpu-direct.asm').write_text(const+wrap+s+copy);r=subprocess.run(['./asm68k.exe','/p','/o','ae-','TEMPfolder/aa-cpu-direct.asm,TEMPfolder/aa-cpu-direct.bin'],capture_output=True);assert not r.returncode,r.stdout
code=Path('TEMPfolder/aa-cpu-direct.bin').read_bytes();rom=bytearray(base);assert len(code)<=1024 and rom[0x7fc00:0x80000]==bytes([255])*1024
rom[0x7fc00:0x7fc00+len(code)]=code;struct.pack_into('>HI',rom,start,0x4ef9,0x7fc00);struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
p=Path('TEMPfolder/aa-release-cpu-direct.32x');p.write_bytes(rom);t.ROM=p;orig=t.core
def core(*args,**kwargs):
 c=orig(*args,**kwargs);c.byte(0xf5df,1);return c
t.core=core
for mode in(1,3):
 try:r=t.busy('auto',0,mode,True,30,0)
 except AssertionError as e:r=e.args[0]
 print(r,flush=True)
os._exit(0)
