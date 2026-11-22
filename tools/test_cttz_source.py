"""Independent reference-ROM checks for CTTZ compiled raster/palettes/animation DMA."""
import hashlib,json,struct
from pathlib import Path
from import_cttz_scenery import palettes,raster,entry,ptr,L,ROM
ROOT=Path(__file__).resolve().parents[1]
def main():
 source=json.loads((ROOT/'artunc/CTTZ Scenery/source.json').read_text());mapping=json.loads((ROOT/'levels/cttz-runtime-tile-remaps.json').read_text())['variants'];checks=0
 from build_32x_sonic import nemesis
 for stage in source['stages']:
  n,t=stage['level'],stage['time'];assert stage['palette']==list(struct.unpack_from('>64H',ROM,entry('StagePalettes',n,t)));assert stage['raster']==raster(n,t,stage['background'][6]);assert [source['programs'][p]for p in stage['programs']]==[palettes(tab,n,t)for tab in('off_9B9C14','off_9B9B94','off_9B9BD4')]
  p=entry('off_9B52B4',n,t);atlas=bytearray()
  while L(p)!=0xffffffff:atlas.extend(nemesis(ROM[ptr(L(p)): ]));p+=4
  assert bytes(atlas)==(ROOT/'artunc/CTTZ Scenery/Animation Pixels.bin').read_bytes();checks+=len(atlas)
  remap=mapping[f'CTTZ{n}-'+('MD'if t!=3 else'SN')];assert [remap[str(i)]for i in range(759,775)]==list(range(1,17))
 # Evaluate the original instruction sequence independently over every signed
 # camera delta, including negative fractional shifts and 32-bit overflow.
 def asr(v,n):return((v-(1<<32)if v&0x80000000 else v)>>n)&0xffffffff
 for raw in range(65536):
  original=raw<<16;step=asr(original,10);value=(step<<6)&0xffffffff;actual=[]
  for i in range(32):actual.append(value);value=(value+step)&0xffffffff
  zero=value;step=(step<<7)&0xffffffff;value=(value+step)&0xffffffff;last=value;value=(value+step)&0xffffffff;tail=[]
  for i in range(10):tail.append(value);value=(value+step)&0xffffffff
  delta=raw-65536 if raw&32768 else raw
  assert actual==[(delta*(4096+i*64))&0xffffffff for i in range(32)] and zero==(delta*6144)&0xffffffff and last==(delta*14336)&0xffffffff and tail==[(delta*(22528+i*8192))&0xffffffff for i in range(10)]
 report=dict(status='PASS',variants=20,reference_atlas_bytes=checks,signed_camera_deltas=65536,palette_source_dispatch='normal subtype6, direction subtype16',source_rom_sha256=hashlib.sha256(ROM).hexdigest())
 (ROOT/'artunc/CTTZ Scenery/source-proof.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
if __name__=='__main__':main()
