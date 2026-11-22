import sys,os,struct,ctypes as C,random,subprocess,json,functools
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
t.address=functools.lru_cache(None)(t.address);root=Path.cwd();rom=t.ROM.read_bytes();c=t.core('auto',0);c.byte(0xf744,1)
for a in range(0xd000,0xf500,74):t.long(c,a,t.address('TTZ_Return') if a==0xd000 else 0)
o=0xd940
asm=f''' org $FF9D00
 move.w sr,-(sp)
 ori.w #$700,sr
 move.w ($FFFFF5C0).w,d4
 move.w ($FFFFF5C2).w,d5
 move.w ($FFFFF5C4).w,d6
 move.w ($FFFFF5C6).w,d2
 lea ($FFFFF5C8).w,a3
 movea.w ($FFFFF5CE).w,a4
 jsr (${t.address('BBZ_StreamTileRow'):X}).l
 move.l #${t.address('TTZ_Return'):X},(a0)
 move.w (sp)+,sr
 rts
'''
(root/'TEMPfolder/row-proof-hook.asm').write_text(asm);r=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-','TEMPfolder/row-proof-hook.asm,TEMPfolder/row-proof-hook.bin'],capture_output=True);assert not r.returncode,r.stdout
code=(root/'TEMPfolder/row-proof-hook.bin').read_bytes();rand=random.Random(529);checks=cases=0
c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
def vram():
 assert c.dll.retro_serialize(buffer,size);raw=buffer.raw;p=12
 while p+5<size:
  k,n=struct.unpack_from('<BI',raw,p);p+=5
  if k==3:
   b=raw[p:p+n];v=bytearray(n);v[::2]=b[1::2];v[1::2]=b[::2];return v
  p+=n
 raise AssertionError('VRAM')
for zone in(3,4):
 for act in range(5):
  c.word(0xfe10,zone*256+act);c.word(0xfe02,1);c.run(480);assert c.byte(0xd005)==2
  c.byte(0xf744,1)
  for a in range(0xd000,0xf500,74):t.long(c,a,t.address('TTZ_Return') if a==0xd000 else 0)
  for i,v in enumerate(code):c.byte(0x9d00+i,v)
  c.word(0xf5c8,0);c.word(0xf5cc,0)
  rows=struct.unpack_from('>I',rom,t.address('AA_RowSets' if zone==4 else 'SSZ_RowSets')+act*8)[0]
  for n in range(64):
   layer=n%2;worldx=rand.randrange(65536)&0xfff0;worldy=rand.randrange(8192 if zone==4 else 4096)&0xfff0;count=1+rand.randrange(32)
   header=0x8008+layer*2;width=c.word(header-8);yp=(worldy>>5)&(0xfc if zone==4 else 0x7c);cell=c.word(header+yp)
   expected={};base=0xc000+layer*0x2000
   for block in range(count):
    x=(worldx+block*16)&65535;index=(x>>7)&255
    if index>=width:chunk=c.byte(cell+(index&3)) if width==4 else 0
    else:chunk=c.byte(cell+index)
    source=struct.unpack_from('>I',rom,rows+chunk*4)[0]+((worldy&0x78)<<2)+((x&0x70)>>2)
    dest=base+((worldy&0xf0)<<4)+((x&0x1f0)>>2)
    expected[dest]=rom[source:source+4];expected[dest+128]=rom[source+32:source+36]
   for a,v in((0xf5c0,worldy),(0xf5c2,worldx),(0xf5c4,count-1),(0xf5c6,0x4000+layer*0x2000),(0xf5ce,header)):c.word(a,v)
   t.long(c,o,0xff9d00)
   for _ in range(6):
    c.run(1)
    if (c.word(o)<<16|c.word(o+2))==t.address('TTZ_Return'):break
   else:raise AssertionError('Stream callback stuck')
   actual=vram()
   for dest,b in expected.items():
    if actual[dest:dest+4]!=b:print('DEBUG',width,hex(cell),hex(rows),[hex(c.word(0xf5c0+j)) for j in range(0,16,2)],[(hex(v),bytes(c.byte(v+i) for i in range(20)).hex()) for v in(0xc700,0xc780,0x9d00)],flush=True)
    assert actual[dest:dest+4]==b,('Row source mismatch',zone,act,n,layer,worldx,worldy,count,hex(dest),actual[dest:dest+4].hex(),b.hex())
   checks+=count*4;cases+=1
print('ROWPROOF',cases,checks,flush=True);(root/'32x/generated/test-coalesced-row-source.json').write_text(json.dumps({'rom_sha256':__import__('hashlib').sha256(rom).hexdigest(),'cases':cases,'native_tile_words':checks,'zones':['SSZ','AA'],'acts_per_zone':5,'layers':2,'count_range':[1,32],'VRAM_wrap':512,'matches_original_chunk_rows':True},indent=2));os._exit(0)
