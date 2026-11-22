"""Execute Island dictionary row/column DMA and compare every VRAM byte."""
import ctypes as C,functools,hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from convert_ghz_chunks import kos_decode
from test_32x_sonic import address as source_address
ROOT=Path(__file__).resolve().parents[1];address=functools.lru_cache(None)(source_address)
def scenario(region):
 path=Path(os.environ['ISLAND_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);blocks=list(struct.iter_unpack('>4H',(ROOT/'map16/Island Shared Full.bin').read_bytes()));chunks=struct.unpack('>16384H',(ROOT/'map128/Island Shared Full.bin').read_bytes());tilemap=json.loads((ROOT/'levels/island-runtime.json').read_text())['source_tile_remap']
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 source=f''' org $FFFFA300
 movem.l d0-d7/a0-a6,-(sp)
 lea ($FFFFA380).w,a0
 move.w (a0)+,d4
 move.w (a0)+,d5
 move.w (a0)+,d6
 move.w (a0)+,d2
 movea.w (a0)+,a4
 movea.l (a0),a1
 lea ($FFFFA390).w,a3
 jsr (a1)
 movem.l (sp)+,d0-d7/a0-a6
 move.l #${address('TTZ_Return'):X},(a0)
 move.b #1,($FFFFF5C3).w
 rts
'''
 stem=f'TEMPfolder/island-stream-probe-{os.getpid()}';(ROOT/(stem+'.asm')).write_text(source);p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',stem+'.asm,'+stem+'.bin'],cwd=ROOT,capture_output=True);assert not p.returncode,p.stdout;code=(ROOT/(stem+'.bin')).read_bytes();assert len(code)<128
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def vram():
  assert c.dll.retro_serialize(buf,size);at=12
  while at+5<size:
   k,n=struct.unpack_from('<BI',buf.raw,at);at+=5
   if k==3:
    raw=buf.raw[at:at+n];out=bytearray(n);out[::2]=raw[1::2];out[1::2]=raw[::2];return out
   at+=n
  raise AssertionError('VRAM')
 def expected_word(layout,side,x,y):
  width=struct.unpack_from('>H',layout,side*2)[0];row=((y&65535)>>7)&31;xx=((x&65535)>>7)&255
  chunk=0
  if xx<width or width==4:
   if width==4:xx&=3
   p=struct.unpack_from('>H',layout,8+row*4+side*2)[0]&4095
   if p:chunk=layout[p+xx]
  cell=((y&127)//16)*8+(x&127)//16;w=chunks[chunk*64+cell];bx=(x&15)//8;by=(y&15)//8;value=blocks[w&1023][(1-by if w&0x800 else by)*2+(1-bx if w&0x400 else bx)]^((w&0xc00)<<1)
  return(value&0xf800)|tilemap[str(value&2047)]
 c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);checks=words=0
 xs=(-16,0,112,496,1008,3968,8176);ys=(-16,0,112,240,496,1008,3952)
 for phase in range(5):
  c.word(0xfe30,0);c.word(0xfe10,0x700+phase);c.word(0xfe02,1);c.run(480);assert c.byte(0xf600)==12 and c.byte(0xd005)==2
  for slot in range(128):long(0xd000+slot*74,address('TTZ_Return')if slot<32 else 0)
  c.byte(0xf744,1);c.run(4)
  for i,b in enumerate(code):c.byte(0xa300+i,b)
  for i in range(8):c.byte(0xa390+i,0)
  layout=kos_decode((ROOT/f'artunc/Island{phase+1}-MD Packed Layout.kos').read_bytes());obj=0xd000+60*74
  for side in(0,1):
   plane=0xc000 if side==0 else 0xe000
   for direction in('Row','Column'):
    count=32 if direction=='Row'else 16;target=address('Island_StreamPacked'+direction)
    for x in xs:
     for y in ys:
      before=vram();expect=before.copy()
      for n in range(count):
       bx=x+n*16 if direction=='Row'else x;by=y if direction=='Row'else y+n*16
       for yy in(0,8):
        for xx in(0,8):
         px,py=bx+xx,by+yy;at=plane+((py&255)//8)*128+((px&511)//8)*2;struct.pack_into('>H',expect,at,expected_word(layout,side,px,py));words+=1
      for at,value in((0xa380,y),(0xa382,x),(0xa384,count-1),(0xa386,0x4000 if not side else 0x6000),(0xa388,0x8008+side*2)):c.word(at,value)
      long(0xa38a,target);c.byte(0xf5c3,0);long(obj,0xffffa300)
      for _ in range(4):
       c.run(1)
       if c.byte(0xf5c3):break
      assert c.byte(0xf5c3),'Native stream callback failed';after=vram();assert after==expect,('Actual VDP dictionary DMA',phase,side,direction,x,y,[(hex(i),a,b)for i,(a,b)in enumerate(zip(after,expect))if a!=b][:12]);checks+=1
 result=dict(status='PASS',region=region,rom_sha256=hashlib.sha256(image).hexdigest(),actual_native_dma_calls=checks,original_words_checked=words,entire_vram_compared_each_case=True,row_column_wraps_and_blank_bounds=True);(ROOT/f'32x/generated/test-island-stream-{region}.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto')
 except Exception:traceback.print_exc();sys.exit(1)
