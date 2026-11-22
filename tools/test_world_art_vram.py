"""Verify the full actual World VRAM art image and transition-only Kos streams."""
import ctypes as C,hashlib,json,os,struct,sys
from pathlib import Path
import test_sound as em
from build_32x_sonic import nemesis
from convert_ghz_chunks import kos_decode
ROOT=Path(__file__).resolve().parents[1]
def main(region):
 image=Path(os.environ['WORLD_TEST_ROM']).read_bytes();em.test_rom=lambda:image;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);expected=bytes(nemesis((ROOT/'artnem/World Shared Runtime Terrain.bin').read_bytes()));assert len(expected)==0xaf40
 assert kos_decode((ROOT/'artunc/World Runtime Art0.kos').read_bytes())+kos_decode((ROOT/'artunc/World Runtime Art1.kos').read_bytes())==expected
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def vram():
  assert c.dll.retro_serialize(buf,size);at=12
  while at+5<size:
   k,n=struct.unpack_from('<BI',buf.raw,at);at+=5
   if k==3:raw=buf.raw[at:at+n];out=bytearray(n);out[::2]=raw[1::2];out[1::2]=raw[::2];return out
   at+=n
  raise AssertionError('VRAM')
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);cases=[]
 for time in range(4):
  c.word(0xfe30,0);c.word(0xff84,0);c.word(0xffe8,time*2);c.byte(0xffcf,time*2);c.word(0xfe10,0x800);c.word(0xfe02,1);c.run(480)
  assert c.byte(0xf600)==12 and c.byte(0xd005)==2,('entry',time,c.byte(0xf600),c.byte(0xd005))
  actual=vram()[:len(expected)];bad=[(i,a,e)for i,(a,e)in enumerate(zip(actual,expected))if a!=e];assert not bad,(region,time,len(bad),bad[:12]);cases.append(dict(time=time*2,bytes_checked=len(expected),art_sha256=hashlib.sha256(actual).hexdigest()))
 report=dict(status='PASS',region=region,rom_sha256=hashlib.sha256(image).hexdigest(),cases=cases,kos_piece_lengths=[32768,12096],all_native_terrain_and_decorations_present=True,static_end='0xAF40',font_start='0xB000');(ROOT/f'32x/generated/test-world-art-vram-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
if __name__=='__main__':main(sys.argv[1]if len(sys.argv)>1 else'auto')
