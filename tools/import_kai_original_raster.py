"""Relocate original Kai Q8 polygon walker and Sutherland clipper verbatim."""
from pathlib import Path
import struct
R=Path(__file__).resolve().parents[1]
b=(R.parent/'chaotix-master/src/mars/sh2_program.bin').read_bytes()
lines=['; Original SH2 $4630 edge walker / $4858 clipping; only span output adapted.']
literal_longs={0x4744:0x20004100,0x4748:0,0x474c:0,0x48e8:0,0x4924:0,0x4998:0,0x49f4:0,0x4a54:0}
for start,end in [(0x4630,0x4750),(0x4858,0x4a82)]:
 for a in range(start,end,2):
  if any(a==v+2 for v in literal_longs):continue
  w=struct.unpack_from('>H',b,a)[0];op=w>>12;n=w>>8&15
  text=f'dc.w ${w:04X}'
  if a in literal_longs:text=f'dc.l ${literal_longs[a]:08X}'
  elif op in(10,11):
   dst=a+4+((w&4095)-4096 if w&2048 else w&4095)*2
   text=f'{"bra"if op==10 else "bsr"} KFO_{dst:04X}'
  elif w>>8 in(0x89,0x8b,0x8d,0x8f):
   dst=a+4+((w&255)-256 if w&128 else w&255)*2
   text=f'{ {0x89:"bt",0x8b:"bf",0x8d:"bt/s",0x8f:"bf/s"}[w>>8]} KFO_{dst:04X}'
  elif op in(9,13):
   dst=(a+4+(w&255)*2)if op==9 else (a//4*4+4+(w&255)*4)
   text=f'mov.{"w"if op==9 else "l"} KFO_{dst:04X},r{n}'
  elif w>>8==0xc7:
   dst=a//4*4+4+(w&255)*4;text=f'mova KFO_{dst:04X},r0'
  if a==0x4682:text='nop ; original GBR only served hardware fill'
  lines.append(f'KFO_{a:04X}: {text}')
(R/'32x/generated/kai-original-raster.asm').write_text('\n'.join(lines)+'\n')
(R/'32x/generated/kai-field-reciprocal.bin').write_bytes(b[0x3e48:0x3e48+450])
