"""Execute BBZ dictionary row/column DMA and compare every VRAM byte."""
import ctypes as C,functools,hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from convert_ghz_chunks import kos_decode
from test_32x_sonic import address as source_address
ROOT=Path(__file__).resolve().parents[1];address=functools.lru_cache(None)(source_address)
def dma_boundaries(base,length):
 assert base%64==0,('BBZ row-pair pool must be64-byte aligned',hex(base))
 assert length%64==0
 checked=0
 for pair in range(length//64):
  for half in(0,32):
   for first in range(8):
    for count in range(1,9-first):
     start=base+pair*64+half+first*4;end=start+count*4-1
     assert start//0x20000==end//0x20000,('VDP128KB source wrap',pair,half,first,count,hex(start),hex(end))
     checked+=1
 return dict(pool_address=hex(base),alignment=64,pairs=length//64,all_partial_top_bottom_spans=checked,source_bank_bytes=0x20000,no_source_boundary_crossing=True)

def host():
 pairs=(ROOT/'artunc/BBZ Scenery/Shared Row Pairs.bin').read_bytes();asm=(ROOT/'_inc/BBZ Dictionary Archive.asm').read_text();total=0;sha=hashlib.sha256()
 import re
 for n in range(1,6):
  canonical=(ROOT/f'artunc/BBZ Scenery/Tile Rows {n}.bin').read_bytes();rebuilt=bytearray()
  for i in range(len(canonical)//512):
   m=re.search(r'^BBZ_Dict'+str(n)+'_'+str(i)+r':\n\s*dc.w ([^\n]+)',asm,re.M);assert m,(n,i);indices=[int(x)for x in m[1].split(',')];assert len(indices)==8
   for index in indices:
    offset=index if n==1 else index*64
    rebuilt.extend(pairs[offset:offset+64])
  assert rebuilt==canonical,n;sha.update(rebuilt);total+=len(rebuilt)
 assert total==282112,total
 base=address('BBZ_SharedRowPairs')if os.environ.get('ENGINE_TEST_LISTING')else 0
 boundary=dma_boundaries(base,len(pairs));boundary['native_address_bound']=bool(os.environ.get('ENGINE_TEST_LISTING'))
 report=dict(status='PASS',decoded_bytes=total,stages=5,canonical_sha256=sha.hexdigest(),dictionary_bytes=len(pairs),dma_source_boundaries=boundary);(ROOT/'32x/generated/test-bbz-dictionary-host.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
 return report

def scenario(region):
 path=Path(os.environ.get('BBZ_TEST_ROM',os.environ.get('WORLD_TEST_ROM','')));image=path.read_bytes();em.test_rom=lambda:image;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);rows=None
 pool=address('BBZ_SharedRowPairs');assert pool%64==0,('native row-pair alignment',hex(pool))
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
 stem=f'TEMPfolder/bbz-stream-probe-{os.getpid()}';(ROOT/(stem+'.asm')).write_text(source);p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',stem+'.asm,'+stem+'.bin'],cwd=ROOT,capture_output=True);assert not p.returncode,p.stdout;code=(ROOT/(stem+'.bin')).read_bytes();assert len(code)<128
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
  width=struct.unpack_from('>H',layout,side*2)[0];row=((y&65535)>>7)&31;xx=((x&65535)>>7)&255;chunk=0
  if xx<width or width==4:
   if width==4:xx&=3
   p=struct.unpack_from('>H',layout,8+row*4+side*2)[0]&4095
   if p:chunk=layout[p+xx]
  return struct.unpack_from('>H',rows,chunk*512+((y&127)//8)*32+((x&127)//8)*2)[0]

 c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);checks=words=0
 xs=(-16,0,112,496,1008,3968,8176);ys=(-16,0,112,240,496,1008,3952)
 for phase in range(5):
  c.word(0xfe30,0);c.word(0xfe10,0x200+phase);c.word(0xfe02,1);c.run(480);assert c.byte(0xf600)==12 and c.byte(0xd005)==2
  for slot in range(128):long(0xd000+slot*74,address('TTZ_Return')if slot<32 else 0)
  c.byte(0xf744,1);c.run(4)
  for i,b in enumerate(code):c.byte(0xa300+i,b)
  for i in range(8):c.byte(0xa390+i,0)
  name='BBZ'+(str(phase+1)if phase else'');layout=kos_decode((ROOT/f'artunc/Transition Packed/BBZ/Level_{name}.kos').read_bytes());rows=(ROOT/f'artunc/BBZ Scenery/Tile Rows {phase+1}.bin').read_bytes();obj=0xd000+60*74
  def fixed_blank_rows(raw):
   # LoadLevelData redirects zero pointers in the first32 FG/BG rows to its
   # existing zero-filled A700 blank row, after the exact Kos decode.
   fixed=bytearray(raw)
   for offset in range(8,8+64*2,2):
    if struct.unpack_from('>H',fixed,offset)[0]==0:struct.pack_into('>H',fixed,offset,0xa700)
   return fixed
  live_layout=bytes(c.byte(0x8000+i)for i in range(4096));expected_layout=fixed_blank_rows(layout)
  assert live_layout==expected_layout,('actual layout decoder',phase,hex(c.word(0xfe10)),[(hex(i),a,e)for i,(a,e)in enumerate(zip(live_layout,expected_layout))if a!=e][:12],len(layout))
  regions=kos_decode((ROOT/f'artunc/Transition Packed/BBZ/Regions_{name}.kos').read_bytes())
  # The final256 bytes are explicitly shared with activation/runtime state.
  assert bytes(c.byte(0x9000+i)for i in range(0xf00))==fixed_blank_rows(regions)[:0xf00],('actual region decoder',phase)
  for side in(0,1):
   plane=0xc000 if side==0 else 0xe000
   for direction in('Row','Column'):
    count=32 if direction=='Row'else 16;target=address('BBZ_StreamDictionary'+direction)
    for x in xs:
     for y in ys:
      # Isolate the row/column write from BBZ's unrelated native pattern DMA.
      # This is a functional DMA oracle, not a gameplay/timing fixture.
      for group in range(4):c.byte(0xf7b1+group*2,127)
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
 result=dict(status='PASS',region=region,rom_sha256=hashlib.sha256(image).hexdigest(),actual_native_dma_calls=checks,original_words_checked=words,entire_vram_compared_each_case=True,row_column_wraps_and_blank_bounds=True,all_five_layouts_and_regions_decoded=True,unrelated_pattern_animation_countdowns_held_for_dma_isolation=True);(ROOT/f'32x/generated/test-bbz-dictionary-{region}.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
if __name__=='__main__':
 try:
  host()
  if len(sys.argv)<2 or sys.argv[1]!='host':scenario(sys.argv[1]if len(sys.argv)>1 else'auto')
 except Exception:traceback.print_exc();sys.exit(1)
