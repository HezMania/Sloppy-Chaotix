"""Make an isolated renderer candidate from the pre-controller dictionary build.

This is test instrumentation only; it never replaces the published engine ROM.
It combines the current shared SH2, a selected resident boss bank and actual
native boss queue with frozen original Egg Barrier callbacks.
"""
from pathlib import Path
import re,struct,subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
def main(name):
 base=ROOT/'TEMPfolder/boss-dictionary';rom=bytearray(base.with_suffix('.32x').read_bytes());listing=base.with_suffix('.lst').read_text()
 def address(k):
  m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+k+':',listing,re.M);assert m,k
  eq=re.match(r'^[0-9A-F]{8}\s+=([0-9A-F]+)',m[0]);return int(eq[1]if eq else m[1],16)
 native=0x39f740;bank_address=0x3a1000
 assert set(rom[native:0x3bdc10])=={255},'Instrumentation gap changed'
 lines=[' org $%X'%native]
 for k in ('v_egg_encounter','v_mars_objectcount','v_mars_objectposes','v_screenposx','v_screenposy','EB_Record','EB_Dirty'):lines.append(k+': equ $%X'%address(k))
 for k,a in [('CB_GeometryIDs',0xffff9c80),('CB_PalettePending',0xffff9ca0),('CB_ResourceMode',0xffff9cb0),('CB_GeometryScratch',0xffff9e00),('CB_PaletteRAM',0xffff9d00)]:lines.append(k+': equ $%X'%a)
 for i,k in enumerate(('CB_unk_9D3696','CB_off_9D37E4','CB_word_9D3C9E')):lines.append(k+': equ $%X'%(0x20000+i*0x1000))
 lines+=[' include "32x/boss-queue68k.asm"',' include "32x/generated/boss-frame-maps.asm"',' include "32x/generated/boss-mesh-sources.asm"',' include "32x/generated/boss-source-palettes.asm"']
 stem=ROOT/'TEMPfolder/boss-render-native';stem.with_suffix('.asm').write_text('\n'.join(lines)+'\n')
 result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))+',,'+str(stem.with_suffix('.lst'))],capture_output=True)
 assert not result.returncode and b'0 error(s)'in result.stdout,result.stdout+result.stderr
 code=stem.with_suffix('.bin').read_bytes();assert native+len(code)<=bank_address;rom[native:native+len(code)]=code
 bank=(ROOT/f'32x/generated/boss-{name}-object-bank-packed.bin').read_bytes();rom[bank_address:bank_address+len(bank)]=bank
 sh2=(ROOT/'32x/generated/sh2.bin').read_bytes();rom[0xa0000:0xa0000+len(sh2)]=sh2
 # Actor transfer-list metadata moves with shared-image padding. Retarget
 # its old native immediate references when mixing this isolated fixture.
 native_bytes=bytes(rom[:0xa0000])
 for symbol,value in re.findall(r'^(\w+BankList): equ \$([0-9A-F]+)',(ROOT/'32x/generated/knuckles-bank.asm').read_text(),re.M):
  before=address(symbol);after=int(value,16)
  for tag in(0,0x02000000):native_bytes=native_bytes.replace(struct.pack('>I',before+tag),struct.pack('>I',after+tag))
 rom[:0xa0000]=native_bytes
 masks=(ROOT/'32x/generated/stage-mask-banks.bin').read_bytes();rom[0x180000:0x180000+len(masks)]=masks
 header=rom.index(b'SONIC ENGINE 32X');struct.pack_into('>I',rom,header+28,len(sh2))
 pattern=bytes.fromhex('23fc023c000000a15124');at=rom.find(pattern);assert at>=0,'Missing resident-bank bootstrap'
 struct.pack_into('>I',rom,at+2,0x02000000+bank_address)
 output=ROOT/f'TEMPfolder/boss-render-{name}'
 struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 output.with_suffix('.32x').write_bytes(rom)
 output.with_suffix('.lst').write_text(listing+'\n'+stem.with_suffix('.lst').read_text()+'\n00000000 =%08X CB_Actor:\n'%address('EggBarrierActor'))
 print(str(output.with_suffix('.32x')))
if __name__=='__main__':main(sys.argv[1])
