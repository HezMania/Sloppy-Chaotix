"""Selected audio check: real S3K loops without substituted scratch percussion."""
import os,sys,json,re,struct,ctypes as C,inspect,traceback,hashlib,wave
from pathlib import Path
from functools import lru_cache
import test_sound as em
import test_world_music as hooks
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1];hooks.address=lru_cache(None)(address)
exec(inspect.getsource(hooks.instrumented).replace('base=0x7ff00','base=0x9ff00'),hooks.__dict__)
def main(slot):
 rom=Path(os.environ['WORLD_TEST_ROM']);em.test_rom=hooks.instrumented;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 cb=address('DisplaySprite')
 for i in range(128):c.word(0xd000+i*74,cb>>16 if i==0 else 0);c.word(0xd002+i*74,cb&65535 if i==0 else 0)
 c.byte(0xf744,1)
 sym={k:int(v,16)for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/driver.h').read_text())};rs={k:int(v,16)for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/rom.h').read_text())}
 source=next((ROOT/'sound/s3k/music').glob(f'Mus{slot:02X} - *.asm')).read_text();m=re.search(r'^(\w+_DACLoop):\s*\n\s*(\w+)',source,re.M);assert m;label,op=m.groups()
 listing=(ROOT/'sound/s3k/rom.lst').read_text();loop=int(re.search(r'/\s*([0-9A-F]+)\s*:\s*'+label+':',listing)[1],16);anchor=(loop&0x7fff|0x8000)+2
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def state():
  assert c.dll.retro_serialize(buf,size);raw=buf.raw;at=12
  while at+5<size:
   k,n=struct.unpack_from('<BI',raw,at);at+=5
   if k==4:return raw[at:at+n]
   at+=n
  raise AssertionError('Z80 state missing')
 first=sym['zTracksStart'];stride=sym['TrackSize'];samples=set();melody=set();starts=0;last=False;audio=bytearray();video=0
 c.command(slot,4);z=state();tempo=z[sym['zCurrentTempo']];c.audio.clear()
 for _ in range(30000):
  c.run(4);video+=4;z=state();assert z[sym['zCurrentTempo']]==tempo
  sample=z[first+13];samples.add(sample);assert sample!=0xa3,('Unexpected scratch',hex(slot),video)
  melody.update((i,struct.unpack_from('<H',z,first+i*stride+3)[0])for i in range(1,6));assert sum(bool(z[first+i*stride]&128)for i in range(1,6))>=4,'Melody stopped'
  if op=='smpsCall':hit=z[first+9]==0x2e and struct.unpack_from('<H',z,first+0x2e)[0]==anchor
  else:hit=struct.unpack_from('<H',z,first+3)[0]==anchor
  if hit and not last:starts+=1
  last=hit
  limit=44100*4*(45 if slot==0x8b else 15)
  if len(audio)<limit:audio.extend(c.audio[:limit-len(audio)])
  c.audio.clear()
  if starts>=2:break
 assert starts>=2 and len(melody)>10,(hex(slot),starts,len(melody),video)
 pcm=struct.unpack('<'+'h'*(len(audio)//2),audio);assert max(pcm)-min(pcm)>1000
 for _ in range(12):
  c.command(0xb5,3);z=state();assert all(not z[first+i*stride]&4 for i in(1,2,3)),'Ring interrupted melody'
 c.run(120);z=state();assert z[sym['zCurrentTempo']]==tempo and sum(bool(z[first+i*stride]&128)for i in range(1,6))>=4
 output=None
 if slot in(0x8b,0x85):
  output=ROOT/f'sound/s3k/generated/music-{slot:02X}-scratch-check.wav'
  with wave.open(str(output),'wb')as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(44100);w.writeframes(audio)
 r=dict(passed=True,slot=f'{slot:02X}',rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),full_dac_loops=starts-1,scratch_sample_absent=True,samples=sorted(samples),melody_positions=len(melody),audio_non_silent=True,ring_interruptions=12,melody_survives_sfx=True,emulated_audio_frames=video,audio=str(output)if output else None,performance_not_selected=True)
 (ROOT/f'32x/generated/test-music-scratch-{slot:02X}.json').write_text(json.dumps(r,indent=2)+'\n');print('PASS',r,flush=True)
if __name__=='__main__':
 try:main(int(sys.argv[1],16));os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
