import sys,os,struct,subprocess,ctypes as C,json,functools,hashlib
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
from build_aa_full_background import rows_for
t.address=functools.lru_cache(None)(t.address);rom=t.ROM.read_bytes();c=t.core('auto');root=Path.cwd()
asm=f''' org $FF9D00
 move.w sr,-(sp)
 ori.w #$700,sr
 move.b ($A15107).l,($FFFFF5D4).w
 move.b ($FFFFF5D0).w,($A15107).l
 move.b ($A15107).l,($FFFFF5D2).w
 move.w ($FFFFF5C0).w,d4
 moveq #0,d5
 moveq #21,d6
 move.w #$6000,d2
 lea ($FFFFF5C8).w,a3
 lea ($FFFF800A).w,a4
 jsr (${t.address('BBZ_StreamTileRow'):X}).l
 move.b ($A15107).l,($FFFFF5D3).w
 move.b ($FFFFF5D4).w,($A15107).l
 move.l #${t.address('TTZ_Return'):X},(a0)
 move.w (sp)+,sr
 rts
'''
Path('TEMPfolder/rv-proof.asm').write_text(asm);r=subprocess.run(['./asm68k.exe','/p','/o','ae-','TEMPfolder/rv-proof.asm,TEMPfolder/rv-proof.bin'],capture_output=True);assert not r.returncode,r.stdout
code=Path('TEMPfolder/rv-proof.bin').read_bytes();assert len(code)<=128
c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
def vram():
 assert c.dll.retro_serialize(buffer,size);raw=buffer.raw;p=12
 while p+5<size:
  k,n=struct.unpack_from('<BI',raw,p);p+=5
  if k==3:
   b=raw[p:p+n];out=bytearray(n);out[::2]=b[1::2];out[1::2]=b[::2];return out
  p+=n
 raise AssertionError('Native VRAM missing')
checks=cases=0;stub=t.address('AA_ROMDMAStub');end=t.address('AA_ROMDMAStubEnd');assert end-stub<=128
for act in range(5):
 c.word(0xfe10,0x400+act);c.word(0xfe02,1);c.run(480);c.byte(0xf744,1)
 assert bytes(c.byte(0x9c00+i) for i in range(end-stub))==rom[stub:end],('RAM DMA code not coherent',act)
 for a in range(0xd000,0xf500,74):t.long(c,a,t.address('TTZ_Return') if a==0xd000 else 0)
 for i,v in enumerate(code):c.byte(0x9d00+i,v)
 c.word(0xf5c8,0);c.word(0xf5cc,0);rows=rows_for(root,act+1)
 for ctrl in(0,1,4,5):
  for y in(0,15,16,255,256,2032,2047,2048,4095,4096,8191,65520):
   c.word(0xf5c0,y);c.byte(0xf5d0,ctrl);t.long(c,0xd940,0xff9d00)
   for _ in range(6):
    c.run(1)
    if (c.word(0xd940)<<16|c.word(0xd942))==t.address('TTZ_Return'):break
   else:raise AssertionError('DMA callback did not return')
   before,after=c.byte(0xf5d2)&7,c.byte(0xf5d3)&7;assert before==after==ctrl,('DREQ control changed',act,y,ctrl,before,after)
   dest=0xe000+((y&0xf0)<<4);actual=vram();expected=rows[(y&0x7f0)//16]
   assert actual[dest:dest+256]==expected,('Full original background row mismatch',act,y,ctrl,hex(dest))
   cases+=1;checks+=128
result=dict(rom_sha256=hashlib.sha256(rom).hexdigest(),acts=5,cases=cases,native_tile_words=checks,control_values=[0,1,4,5],control_restored_exactly=True,stub_bytes=end-stub,stub_ram='FF9C00..FF9C7F',original_rows_and_wraps=True)
(root/'32x/generated/test-aa-full-background-dma.json').write_text(json.dumps(result,indent=2)+'\n');print(result,flush=True);os._exit(0)
