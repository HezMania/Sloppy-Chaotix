"""Read-only video-boundary samples of live prepared-pose scale state."""
import hashlib,json,os,re,struct,sys
from collections import Counter
from pathlib import Path
import test_sound as em
from test_ring_loss import RenderState
ROOT=Path(__file__).resolve().parents[1]
def label(text,name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',text,re.M)[1],16)
def main(encounter):
 name={3:'ssz',5:'cttz'}[encounter];path=Path(os.environ['ENGINE_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image
 archive=path.with_name(path.stem+'-symbols');report=json.loads((archive/f'boss-{name}-render-source.json').read_text());shared=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 addresses=[label(shared,'BGTexture')+offset+label((archive/f'boss-{name}-kernel-{cpu}.lst').read_text(),'KState')-0x06000000 for cpu,offset in enumerate(report['kernel_offsets'])]
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xff84,1);c.byte(0xffcd,0);c.word(0xff00,0)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.byte(0xff8d,encounter);c.word(0xfe10,{3:0x304,5:0x604}[encounter]);c.word(0xfe02,1);live=0
 for _ in range(1800):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1);live=live+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
  if live==120:break
 assert live==120
 state=RenderState(c);counts=[Counter(),Counter()]
 for _ in range(600):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1);state.sample();data=state.buffer.raw;at=12
  while at+5<len(data):
   kind,length=struct.unpack_from('<BI',data,at);at+=5
   if kind==36:break
   at+=length
  else:raise AssertionError('No SDRAM')
  raw=data[at:at+length];ram=bytearray(length);ram[::2]=raw[1::2];ram[1::2]=raw[::2]
  for cpu,where in enumerate(addresses):
   values=struct.unpack_from('>28I',ram,where);counts[cpu][(values[11],values[10],values[2],values[9],values[15]&3)]+=1
 result=dict(rom_sha256=hashlib.sha256(image).hexdigest(),encounter=encounter,video_boundary_samples_only=True,cpus=[dict(cpu=cpu,poses=[dict(width=k[0],height=k[1],x_scale=k[2],y_scale=k[3],flip=k[4],samples=v)for k,v in counter.most_common()])for cpu,counter in enumerate(counts)])
 (ROOT/f'TEMPfolder/boss-pose-scales-{encounter}.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':main(int(sys.argv[1]));sys.stdout.flush();os._exit(0)
