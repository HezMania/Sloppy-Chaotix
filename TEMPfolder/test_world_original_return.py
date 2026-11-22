"""Execute original Chaotix World native parallax/raster function as an independent oracle."""
import ctypes as C,hashlib,json,os,struct,sys
from pathlib import Path
sys.path.insert(0,str(Path('.').resolve()/'tools'))
import test_sound as em
ROOT=Path('.').resolve()
def main():
 rom=(ROOT.parent/'chaotix-master/out/chaotix.32x').read_bytes();em.test_rom=lambda:rom;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(1);state=(ROOT/'exports/World Entrance/chaotix-original.state').read_bytes();source=json.loads((ROOT/'artunc/World Scenery/source.json').read_text());cases=0
 code=bytes.fromhex('46FC2700227C00FFC21E4EB90088929013FC000100FFB0F060FE')
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 for time in range(4):
  for x in(2712,):
   for delta in(-x,):
    assert c.dll.retro_unserialize(C.create_string_buffer(state),len(state))
    for i,b in enumerate(code):c.byte(0xb000+i,b)
    section=sum(x>b for b in(389,901,1856,2368,3152,3664));bgx=section//2*512 if not(section&1)else x-(389,1344,2128)[section//2];c.word(0xc21e,bgx);c.word(0xc1fc,0x104);c.byte(0xc25a,section*2);c.word(0xc1de,x);c.word(0xc1e0,(x+delta)&65535);c.word(0xdff4,0);c.word(0xdff6,time*2);c.byte(0xc21d,0);c.word(0xc22e,0)
    for i,v in enumerate(source['initial_accumulators']+[0]):c.word(0xc25e+i*4,v>>16);c.word(0xc260+i*4,v)
    assert c.dll.retro_serialize(buf,size);b=bytearray(buf.raw);struct.pack_into('<I',b,81,0xffb000);struct.pack_into('<I',b,85,0x2700);assert c.dll.retro_unserialize(C.create_string_buffer(bytes(b)),size);c.run(1);assert c.byte(0xb0f0)==1
    factors=[2,3,7,8,10,11,13,16,19 if x<1216 else 16,22];acc=[(v+delta*4096*k)&0xffffffff for v,k in zip(source['initial_accumulators'][:10],factors)]+[(source['initial_accumulators'][10]-0x4000)&0xffffffff,0];assert[(c.word(0xc25e+i*4)<<16)|c.word(0xc260+i*4)for i in range(12)]==acc,(time,x,delta,'accumulators')
    expected=[v for index in source['records'][time]['raster'][section][:224]for v in(((-x)&65535),(0 if index==255 else(-bgx)&65535 if index==254 else acc[index]>>16))];actual=[c.word(0xc35e+i*2)for i in range(448)]if c.word(0xc1fc)==0x108 else [v for _ in range(224)for v in((-x)&65535,(-bgx)&65535)];assert actual==expected,(time,x,delta,[(i,a,e)for i,(a,e)in enumerate(zip(actual,expected))if a!=e][:8]);cases+=1
 report=dict(source_rom_sha256=hashlib.sha256(rom).hexdigest(),original_68000_calls=cases,raster_words=cases*448,accumulators_checked=cases*12,status='PASS',camera_origin=0,direct_return_camera=2712,last_actual_accumulators=[hex((c.word(0xc25e+i*4)<<16)|c.word(0xc260+i*4))for i in range(12)]);(ROOT/'exports/World Entrance/original-native-return-camera-oracle.json').write_text(json.dumps(report,indent=2)+'\n');print(report);sys.stdout.flush();os._exit(0)
if __name__=='__main__':main()
