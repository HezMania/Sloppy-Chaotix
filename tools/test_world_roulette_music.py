"""Run the roulette loop and finite result cue through the real S3K Z80."""
import os,sys,json,struct,hashlib,re,ctypes as C,traceback,wave
from pathlib import Path
import test_world_music as music
import test_sound as em
ROOT=Path(__file__).resolve().parents[1]

def scenario(region):
 em.test_rom=music.instrumented;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for slot in range(128):
  a=0xd000+slot*74;target=music.address('TTZ_Return');c.word(a,target>>16);c.word(a+2,target)
 c.byte(0xf744,1);c.run(8)
 symbols={k:int(v,16)for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/driver.h').read_text())};rs={k:int(v,16)for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/rom.h').read_text())}
 first=symbols['zTracksStart'];stride=symbols['TrackSize'];c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
 def state():
  assert c.dll.retro_serialize(buffer,size);raw=buffer.raw;p=12
  while p+5<size:
   k,n=struct.unpack_from('<BI',raw,p);p+=5
   if k==4:return raw[p:p+n]
   p+=n
  raise AssertionError('Z80 RAM absent')
 def pc(z,i):return struct.unpack_from('<H',z,first+i*stride+3)[0]
 c.command(0x98,4);c.audio.clear();last=None;wraps=0;samples=set();positions=set();audio=bytearray()
 low=0x8000|(rs['Music98']&0x7fff);end=0x8000|(rs['MusicWorld98End']&0x7fff)
 for tick in range(3000):
  c.run(8);z=state();assert z[symbols['zCurrentTempo']]==0x16
  assert all(z[first+i*stride]&128 for i in range(9)),('Roulette music part stopped',tick)
  assert all(low<=pc(z,i)<end for i in range(9)),('Roulette stream left song',tick,[hex(pc(z,i))for i in range(9)])
  assert all(0x2a<=z[first+i*stride+9]<=0x30 for i in range(9)),('Roulette call stack',tick)
  samples.add(z[first+13]);positions.add(pc(z,1));sp=z[first+9]
  if sp==0x2e:
   returning=struct.unpack_from('<H',z,first+0x2e)[0]
   if last is not None and returning<last:wraps+=1
   last=returning
  if len(audio)<44100*4*20:audio.extend(c.audio[:44100*4*20-len(audio)])
  c.audio.clear()
  if wraps>=2:break
 assert wraps>=2 and len(positions)>10,(wraps,len(positions))
 allowed={0x80,0x81,0x82,0x83,0xa0,0xa1,0xa2,0xa3,0xa5,0xab,0xac,0xae,0xb0};assert samples<=allowed,(samples-allowed)
 pcm=struct.unpack('<'+'h'*(len(audio)//2),audio);assert max(pcm)-min(pcm)>1000,'Roulette music silent'
 with wave.open(str(ROOT/f'sound/s3k/generated/world-roulette-{region}.wav'),'wb')as out:out.setnchannels(2);out.setsampwidth(2);out.setframerate(44100);out.writeframes(audio)
 for _ in range(20):
  c.command(0xb5,3);z=state();assert all(not z[first+i*stride]&4 for i in(1,2,3)),'Rings interrupted roulette melody'
 c.run(120);c.audio.clear() # Let prior ring effects finish.
 c.command(0x99,4);c.audio.clear();audio=bytearray();active=[]
 for frame in range(512):
  c.run(1);audio.extend(c.audio);c.audio.clear()
  if frame%8==0:active.append(sum(bool(state()[first+i*stride]&128)for i in range(9)))
 assert max(active)>0 and active[-1]==0,('Decision 2nd must finish once',active)
 pcm=struct.unpack('<'+'h'*(len(audio)//2),audio);assert max(pcm)-min(pcm)>1000,'Result cue silent'
 return dict(region=region,rom_sha256=hashlib.sha256(Path(os.environ['WORLD_TEST_ROM']).read_bytes()).hexdigest(),complete_roulette_dac_loops=wraps,melody_positions=len(positions),s1_s2_drums=sorted(hex(x)for x in samples-{0x80}),ring_requests_preserve_melody=True,result_cue_plays_and_stops=True)
if __name__=='__main__':
 try:
  result=scenario(sys.argv[1]);(ROOT/f'32x/generated/test-world-roulette-music-{sys.argv[1]}.json').write_text(json.dumps(result,indent=2));print('REPORT',json.dumps(result),flush=True)
 except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
 os._exit(0)
