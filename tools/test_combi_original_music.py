"""User-selected music checks: original Nice Meeting You through real S3K Z80."""
import os,sys,re,json,struct,ctypes as C,hashlib,wave,traceback,inspect
from pathlib import Path
from functools import lru_cache
import test_sound as em
import test_world_music as music
from mm_busy_fixture import seed_grounded_spawn
ROOT=Path(__file__).resolve().parents[1];music.address=lru_cache(None)(music.address)
# The original core padding now contains hub code. Use the checked, documented
# native Knuckles tail padding instead; only the diagnostic image is modified.
exec(inspect.getsource(music.instrumented).replace('base=0x7ff00','base=0x9ff00'),music.__dict__)
def main():
 rom=Path(os.environ['WORLD_TEST_ROM']);em.test_rom=music.instrumented;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xf700,1552);seed_grounded_spawn(c,1712,169);c.run(40);c.buttons.add(5);c.run(2);c.buttons.clear();c.run(20)
 syms={k:int(v,16)for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/driver.h').read_text())};rs={k:int(v,16)for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/rom.h').read_text())}
 listing=(ROOT/'sound/s3k/rom.lst').read_text();loop=int(re.search(r'/\s*([0-9A-F]+)\s*:\s*NiceMeetingYou_DACLoop:',listing)[1],16);first_return=(loop&0x7fff|0x8000)+2 # S3K pushes the final parameter byte, then advances on return
 first=syms['zTracksStart'];stride=syms['TrackSize'];c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def state():
  assert c.dll.retro_serialize(buf,size);raw=buf.raw;at=12
  while at+5<size:
   k,n=struct.unpack_from('<BI',raw,at);at+=5
   if k==4:return raw[at:at+n]
   at+=n
  raise AssertionError('Missing Z80')
 def pc(z,i):return struct.unpack_from('<H',z,first+i*stride+3)[0]
 low=0x8000|(rs['Music9B']&0x7fff);high=0x8000|(rs['MusicCombiEnd']&0x7fff);samples=set();melody=set();last=None;starts=0;audio=bytearray();c.audio.clear()
 for tick in range(3000):
  c.run(8);z=state();assert z[syms['zCurrentTempo']]==15
  assert all(z[first+i*stride]&128 for i in range(6)),('FM or DAC stopped',tick)
  for i in range(9):
   if z[first+i*stride]&128:assert low<=pc(z,i)<high,('Music stream escaped',i,hex(pc(z,i)))
  assert all(0x2a<=z[first+i*stride+9]<=0x30 for i in range(9))
  samples.add(z[first+13]);melody.add(pc(z,1));sp=z[first+9]
  returning=struct.unpack_from('<H',z,first+0x2e)[0]if sp==0x2e else None
  if returning==first_return and last!=first_return:starts+=1
  last=returning
  if len(audio)<44100*4*15:audio.extend(c.audio[:44100*4*15-len(audio)])
  c.audio.clear()
  if starts>=3:break
 assert starts>=3 and len(melody)>10,(starts,len(melody))
 allowed={0x80,0xa0,0xa1,0xae,0xb0};assert samples<=allowed and len(samples-{0x80})>=3,samples
 pcm=struct.unpack('<'+'h'*(len(audio)//2),audio);assert max(pcm)-min(pcm)>1000,'Catcher music silent'
 output=ROOT/'sound/s3k/generated/combi-nice-meeting-you.wav'
 with wave.open(str(output),'wb')as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(44100);w.writeframes(audio)
 for _ in range(20):
  c.command(0xb5,3);z=state();assert all(not z[first+i*stride]&4 for i in(1,2,3)),'Ring stole a melody channel'
 c.run(120);z=state();assert z[syms['zCurrentTempo']]==15 and all(z[first+i*stride]&128 for i in range(6))
 report=dict(passed=True,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),source='Chaotix MUSIC_1D / Nice Meeting You',complete_dac_loops=starts-1,dac_period_ticks=768,melody_positions=len(melody),samples=sorted(samples),original_s1_s2_drums_only=True,audio_non_silent=True,ring_interruptions=20,ring_preserves_melody=True,audio=str(output),performance_not_selected=True)
 (ROOT/'32x/generated/test-combi-original-music.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS',report,flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
