import sys,os,struct,subprocess,json
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
base=t.ROM.read_bytes();c=t.core('auto');rows=struct.unpack_from('>I',base,t.address('AA_RowSets'))[0];images=[]
for y in range(0,2048,16):
 cell=c.word(0x800a+((y>>5)&0xfc));assert cell>=0x8000
 top=bytearray();bottom=bytearray()
 for x in range(0,512,16):
  chunk=c.byte(cell+(x>>7));p=struct.unpack_from('>I',base,rows+chunk*4)[0]+((y&0x78)<<2)+((x&0x70)>>2)
  top+=base[p:p+4];bottom+=base[p+32:p+36]
 images.append(bytes(top+bottom))
unique=list(dict.fromkeys(images));pointers=b''.join(struct.pack('>I',0x14a200+unique.index(row)*256) for row in images);bank=pointers+b''.join(unique)
assert len(bank)<=0x8000 and base[0x14a000:0x152000]==bytes([255])*0x8000
print('FULLROWS',len(unique),len(bank),flush=True)
a=t.address('BBZ_StreamPackedRow');original=base[a:a+8];assert original[:2]==bytes.fromhex('48e7')
asm=f''' org $7FC00
 cmpi.b #4,($FFFFFE10).w
 bne.s fallback
 tst.b ($FFFFFE11).w
 bne.s fallback
 cmpa.w #$800A,a4
 bne.s fallback
 movem.l d0-d7/a0-a6,-(sp)
 add.w 4(a3),d4
 move.w d4,d0
 andi.w #$7F0,d0
 lsr.w #2,d0
 lea ($14A000).l,a0
 movea.l (a0,d0.w),a0
 andi.w #$F0,d4
 lsl.w #4,d4
 move.w #$E000,d2
 or.w d4,d2
 move.w #256,d1
 move.w #$100,($A11100).l
waitz:
 btst #0,($A11100).l
 bne.s waitz
 jsr (${t.address('BBZ_UploadArt'):X}).l
 move.w #0,($A11100).l
 movem.l (sp)+,d0-d7/a0-a6
 rts
fallback:
 dc.b {','.join('$'+format(b,'02X') for b in original)}
 jmp (${a+8:X}).l
'''
Path('TEMPfolder/aa-full-bg.asm').write_text(asm);r=subprocess.run(['./asm68k.exe','/p','/o','ae-','TEMPfolder/aa-full-bg.asm,TEMPfolder/aa-full-bg.bin'],capture_output=True);assert not r.returncode,r.stdout
code=Path('TEMPfolder/aa-full-bg.bin').read_bytes();rom=bytearray(base);assert rom[0x7fc00:0x80000]==bytes([255])*1024
rom[0x7fc00:0x7fc00+len(code)]=code;rom[0x14a000:0x14a000+len(bank)]=bank;struct.pack_into('>HI',rom,a,0x4ef9,0x7fc00)
struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
p=Path('TEMPfolder/aa16-full-bg.32x');p.write_bytes(rom);t.ROM=p
try:r=t.busy('auto',0,1,True)
except AssertionError as e:r=e.args[0]
print(r,flush=True);Path('TEMPfolder/aa16-full-bg-result.json').write_text(json.dumps(r,indent=2));os._exit(0)
