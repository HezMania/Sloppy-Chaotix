"""Actual native ROM-DMA mapping and video-memory bytes; correctness only.

PicoDrive does not enforce RV cartridge visibility. This fixture proves source
normalization, RAM trigger execution and output bytes, not hardware bus timing.
"""
import ctypes as C,hashlib,json,os,struct,subprocess
from pathlib import Path
import test_spring2 as f
from test_boss_md_capture import chunks
R=Path(__file__).resolve().parents[1]

def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c
 assert 0x880000<=f.address('Mars_ROMDMATrigger')<0x900000
 stem=R/f'TEMPfolder/rv0-rom-dma-{os.getpid()}'
 stem.with_suffix('.asm').write_text(f''' org $FFFFA800
Normalize:
 move.w ($FFFFA704).w,($A15104).l
 move.l ($FFFFA700).w,d0
 move.w ($FFFFA706).w,sr
 jsr (${f.address('Mars_DMAPhysicalD0'):X}).l
 move.w sr,($FFFFA708).w
 rts
MapPointer:
 move.w ($FFFFA704).w,($A15104).l
 movea.l ($FFFFA700).w,a0
 move.w ($FFFFA706).w,sr
 jsr (${f.address('Mars_MapA0'):X}).l
 move.w sr,($FFFFA708).w
 move.w ($A15104).l,($FFFFA70C).w
 rts
UnmapPointer:
 move.w ($FFFFA704).w,($A15104).l
 movea.l ($FFFFA700).w,a0
 move.w ($FFFFA706).w,sr
 jsr (${f.address('Mars_UnmapA0'):X}).l
 move.w sr,($FFFFA708).w
 move.w ($A15104).l,($FFFFA70C).w
 rts
Upload:
 move.w #$2700,sr
 move.w ($FFFFA704).w,($A15104).l
 move.w #$100,($A11100).l
WaitZ80:btst #0,($A11100).l
 bne.s WaitZ80
 movea.l ($FFFFA700).w,a0
 move.w #256,d1
 move.w #$6000,d2
 jsr (${f.address('BBZ_UploadArt'):X}).l
 move.w sr,($FFFFA708).w
 move.b ($A15107).l,($FFFFA70A).w
 move.w ($A15104).l,($FFFFA70C).w
 move.w #0,($A11100).l
 rts
''')
 r=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',f'{stem.with_suffix(".asm")},{stem.with_suffix(".bin")},,{stem.with_suffix(".lst")}'],capture_output=True)
 assert not r.returncode,r.stdout+r.stderr
 import re
 listing=stem.with_suffix('.lst').read_text()
 def label(k):return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+k+':',listing,re.M)[1],16)
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa800+i,b)
 lookup=f.address;f.address=lambda k:label(k)if k in('Normalize','MapPointer','UnmapPointer','Upload')else lookup(k)
 mapping=[]
 for bank in range(4):
  for ptr in(0,0x7fffe,0x80000,0xffffe,0x100000,0x1ffffe,0x200000,0x2ffffe,0x300000,0x3ffffe,
             0x1a080000,0x880200,0x900200,0xffffb000):
   for sr in(0x2700,0x271f):
    bus=ptr&0xffffff
    physical=bus<0x400000
    expected=(0x880000+bus if bus<0x80000 else 0x900000+(bus&0xfffff))if physical else ptr
    expected_bank=(bus>>20)if physical and bus>=0x80000 else bank
    n.long(0xa700,ptr);c.word(0xa704,bank);c.word(0xa706,sr)
    out=n.call('MapPointer');want=n.last_regs.copy();want[8]=expected
    assert out==want,('Mapper GPR',hex(ptr),bank,out,want)
    assert c.word(0xa708)==sr and c.word(0xa70c)==expected_bank,('Mapper SR/bank',hex(ptr),bank)
    mapping.append((ptr,bank,sr))
  for ptr in(0x880200,0xffffb000,0x900000,0x9ffffe,0xa00000):
   expected=(bank<<20)+(ptr-0x900000)if 0x900000<=ptr<=0xa00000 else ptr
   n.long(0xa700,ptr);c.word(0xa704,bank);c.word(0xa706,0x271f)
   out=n.call('UnmapPointer');want=n.last_regs.copy();want[8]=expected
   assert out==want and c.word(0xa708)==0x271f and c.word(0xa70c)==bank,('Unmapper',hex(ptr),bank,out,want)
   mapping.append((ptr,bank,'unmap'))
 normalized=[]
 for bank in range(4):
  for ptr in(0,0x7fffe,0x123456,0x3ffffe,0x880000,0x8ffffe,0x900000,0x9ffffe,0xffffb000,
             0x1a880200,0x1a900200,0x1a123456,0x1affb000,0xffffffff):
   for sr in(0x2700,0x271f):
    bus=ptr&0xffffff
    expected=bus-0x880000 if 0x880000<=bus<0x900000 else ((bank<<20)|(bus&0xfffff))if 0x900000<=bus<0xa00000 else bus
    n.long(0xa700,ptr);c.word(0xa704,bank);c.word(0xa706,sr)
    out=n.call('Normalize');assert out[0]==expected,(hex(ptr),bank,hex(out[0]),hex(expected))
    assert out[1:]==n.last_regs[1:],'Normalizer GPR preservation'
    assert c.word(0xa708)==sr,'Normalizer SR preservation'
    normalized.append((ptr,bank,sr))
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def hardware():
  assert c.dll.retro_serialize(buf,size)
  return chunks(buf.raw)
 # Disable stream capture so actual VDP DMA is mandatory. Each source stays
 # wholly inside one physical128KiB DMA page and one1MiB CPU bank window.
 c.word(0x7d00,0);uploads=[]
 for physical in(0x4000,0x110000,0x210000,0x310000):
  expected=n.image[physical:physical+256];assert len(expected)==256
  pointers=[physical,0x900000+(physical&0xfffff)]
  if physical<0x80000:pointers.append(0x880000+physical)
  for ptr in pointers:
   bank=physical>>20;n.long(0xa700,ptr);c.word(0xa704,bank)
   before=hardware();c.word(0xfc00,0x5a5a);c.word(0xfc02,0xa5a5)
   n.call('Upload');after=hardware()
   # Serialized native VRAM stores each hardware word little endian.
   wanted=bytearray(before[3]);wanted[0x6000:0x6100:2]=expected[1::2];wanted[0x6001:0x6100:2]=expected[::2]
   assert after[3]==wanted,('Full VRAM mismatch',hex(ptr),physical)
   assert after[5]==before[5] and after[6]==before[6],'Unexpected CRAM/VSRAM write'
   assert c.byte(0xa70a)&1==0,'ROM trigger did not restore RV0'
   assert c.word(0xa70c)==bank,'DMA changed CPU bank selector'
   assert(c.word(0xfc00),c.word(0xfc02))==(0x5a5a,0xa5a5),'DMA stack crossed error buffer'
   uploads.append(dict(pointer=ptr,physical=physical,bytes=256))
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),mapping_cases=len(mapping),normalization_cases=len(normalized),full_vram_uploads=uploads,scope='PicoDrive CPU/output correctness; RV bus visibility and physical DMA timing unverified.')
 (R/'32x/generated/test-rv0-rom-dma.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))
if __name__=='__main__':main()
