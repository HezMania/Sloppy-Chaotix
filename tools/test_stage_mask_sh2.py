"""Run every transition stream through the actual resident SH2 decoder.

The console fixture freezes both normal CPUs and calls the shared decoder in
an isolated snapshot. It establishes decode bytes, not transition timing.
"""
import ctypes as C,hashlib,json,os,re,struct,sys
from pathlib import Path
import test_sound as em
import signpost_art
from test_stage_mask_compression import entries
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'

def chunks(state):
 pos=12;result={}
 while pos+5<len(state):
  kind,size=struct.unpack_from('<BI',state,pos);pos+=5
  if not size:break
  result[kind]=(pos,size);pos+=size
 return result

def main():
 rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=rom.read_bytes
 listing=Path(os.environ.get('ENGINE_TEST_SH2_LISTING',OUT/'sh2.lst')).read_text()
 def addr(label):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+label+':',listing,re.M)[1],16)
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720)
 c.word(0xa3f0,0x60fe)
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 c.dll.retro_serialize(buf,size);initial=buf.raw;parts=chunks(initial)
 archive=(OUT/'stage-mask-banks.bin').read_bytes();results=[]
 for stage,(offset,words,_,_)in enumerate(entries(OUT/'stage-mask-sources.asm')):
  expected=signpost_art.decode_common(archive[offset:],words*4)
  state=bytearray(initial)
  struct.pack_into('<I',state,81,0xffffa3f0)
  struct.pack_into('<I',state,85,0x2700)
  # Native idle loop in unused in-memory work RAM; both SH2s share a
  # separate idle loop below their stacks after decoder completion.
  pos,_=parts[36];raw=bytearray(state[pos:pos+262144]);ram=bytearray(262144);ram[::2]=raw[1::2];ram[1::2]=raw[::2]
  ram[0x3fc00:0x3fc04]=bytes.fromhex('affe0009')
  raw[::2]=ram[1::2];raw[1::2]=ram[::2];state[pos:pos+262144]=raw
  # Keep 68000 in its existing idle/wait state; it cannot publish another
  # frame while its SH2 command remains pending in this isolated fixture.
  for kind in(26,29):
   pos,_=parts[kind];struct.pack_into('<I',state,pos+64,0x0603fc00)
  pos,_=parts[26]
  for reg,value in((2,len(expected)),(8,addr('StageMaskSpace')),(9,0x02180000+offset),(15,0x0603ff00)):
   struct.pack_into('<I',state,pos+reg*4,value)
  struct.pack_into('<I',state,pos+64,addr('SSZDecodeInto'))
  # SH2 serialized PR follows PC and PPC.
  struct.pack_into('<I',state,pos+72,0x0603fc00)
  assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),size)
  c.run(8);c.dll.retro_serialize(buf,size);after=buf.raw;p=chunks(after);pos,_=p[36];raw=after[pos:pos+262144]
  ram=bytearray(262144);ram[::2]=raw[1::2];ram[1::2]=raw[::2];start=addr('StageMaskSpace')&0x3ffff
  actual=bytes(ram[start:start+len(expected)])
  assert actual==expected,('SH2 mask decode mismatch',stage,next((i for i,(a,b)in enumerate(zip(actual,expected))if a!=b),None))
  results.append(dict(stage=stage,bytes=len(expected),sha256=hashlib.sha256(actual).hexdigest()))
 proof=dict(passed=True,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),stages=results,scope='Actual SH2 decoder bytes in an isolated console snapshot; no transition or gameplay timing conclusion.')
 (OUT/'test-stage-mask-sh2.json').write_text(json.dumps(proof,indent=2)+'\n');print(json.dumps(proof))

if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except:__import__('traceback').print_exc();sys.stderr.flush();os._exit(1)
