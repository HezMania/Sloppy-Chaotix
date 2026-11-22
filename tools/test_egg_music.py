"""Selected music-only checks for Egg Barrier's Soda Pop arrangement."""
import ctypes as C,hashlib,json,os,re,struct,subprocess,sys,traceback,wave
from pathlib import Path
import test_egg_barrier as t
ROOT=t.ROOT

def main():
 source=ROOT/'sound/s3k/music/Egg Soda Pop Source.asm'
 reference=ROOT.parent/'chaotix-master/src/sound/music/soda_pop.asm'
 assert source.read_bytes()==reference.read_bytes(),'Boss source differs from Chaotix'
 index=(ROOT.parent/'chaotix-master/src/sound/music_index.asm').read_text()
 songs=re.findall(r'DEFINE_SONG (\w+)',index)
 assert songs[0x17-1]=='Mus_SodaPop'
 rom=bytearray(t.ROM.read_bytes());base=0x95000
 assert rom[base:base+256]==b'\xff'*256
 stem=ROOT/'TEMPfolder/egg-sound-hook'
 stem.with_suffix('.asm').write_text(f" org ${base:X}\n moveq #0,d0\n move.b ($FFFFF5C0).w,d0\n beq.s done\n clr.b ($FFFFF5C0).w\n jsr (${t.addr('PlaySound'):X}).l\ndone: rts\n")
 p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
 payload=stem.with_suffix('.bin').read_bytes();rom[base:base+len(payload)]=payload;struct.pack_into('>I',rom,t.addr('VBla_Music')+2,base)
 struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 t.em.test_rom=lambda:bytes(rom);c=t.em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);t.enter(c)
 symbols={k:int(v,16)for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/driver.h').read_text())};rs={k:int(v,16)for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/rom.h').read_text())}
 first=symbols['zTracksStart'];stride=symbols['TrackSize']
 def zram():return t.state_chunks(c)[4]
 def pc(z,i):return struct.unpack_from('<H',z,first+i*stride+3)[0]
 assert zram()[symbols['zCurrentTempo']]==0x0a,'Encounter did not select Soda Pop'
 entry_low=0x8000|(rs['Music9C']&0x7fff);entry_end=0x8000|(rs['MusicSodaPopEnd']&0x7fff)
 assert all(entry_low<=pc(zram(),i)<entry_end for i in range(9)),'Boss entry selected another song'

 for a in range(0xd940,0xf500,74):
  for off in range(74):c.byte(a+off,0)
 t.lng(c,t.P,t.addr('TTZ_Return'));t.lng(c,t.Q,0);t.lng(c,t.Q+74,0);c.byte(0xf744,1)
 c.command(0x9c,4);c.audio.clear();audio=bytearray();last=None;wraps=0;lead_last=None;lead_wraps=0;samples=set();positions=set()
 low=0x8000|(rs['Music9C']&0x7fff);end=0x8000|(rs['MusicSodaPopEnd']&0x7fff)
 listing=(ROOT/'sound/s3k/rom.lst').read_text()
 match=re.search(r'/\s*([0-9A-Fa-f]+) :[^\n]*SodaPop_Loop2:',listing)
 assert match,'Missing reference for full FM1 loop boundary'
 lead_tail=0x8000|(int(match[1],16)&0x7fff)
 for tick in range(3000):
  c.run(8);z=zram();assert z[symbols['zCurrentTempo']]==0x0a
  assert all(z[first+i*stride]&128 for i in range(9)),('Music part stopped',tick)
  assert all(low<=pc(z,i)<end for i in range(9)),('Stream outside song',tick)
  assert all(0x2a<=z[first+i*stride+9]<=0x30 for i in range(9)),('Music stack',tick)
  samples.add(z[first+13]);positions.add(pc(z,1));sp=z[first+9]
  if sp==0x2e:
   returning=struct.unpack_from('<H',z,first+0x2e)[0]
   if last is not None and returning<last:wraps+=1
   last=returning
  # Count the jump from the long second section back to Loop1, excluding
  # the 32 short Loop1 phrase repeats and the rests within Loop2.
  lead_pc=pc(z,1)
  if lead_last is not None and lead_last>=lead_tail and lead_pc<lead_tail:lead_wraps+=1
  lead_last=lead_pc
  if len(audio)<44100*4*20:audio.extend(c.audio[:44100*4*20-len(audio)])
  c.audio.clear()
  if wraps>=4 and lead_wraps>=2 and len(positions)>=10:break
 assert wraps>=4 and lead_wraps>=2 and len(positions)>=10,(wraps,lead_wraps,len(positions))
 allowed={0x80,0x81,0x82,0x83,0xa0,0xa1,0xa2,0xa3,0xa5,0xab,0xac,0xae,0xb0};assert samples<=allowed,samples-allowed
 pcm=struct.unpack('<'+'h'*(len(audio)//2),audio);assert max(pcm)-min(pcm)>1000,'Silent music'
 with wave.open(str(ROOT/'sound/s3k/generated/egg-soda-pop-preview.wav'),'wb')as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(44100);w.writeframes(audio)
 for sound in(0xb5,0xac,0xa1):
  for _ in range(12):
   c.command(sound,3);z=zram();assert all(not z[first+i*stride]&4 for i in(1,2,3)),('SFX stole melody',sound)
  c.run(120)
 c.command(0x88,300);assert zram()[symbols['zCurrentTempo']]==0x0a,'1up restored wrong music'
 c.command(0x87,3);t.lng(c,t.P,t.addr('Sonic_Display'));c.byte(0xfe2d,1);c.word(t.P+0x36,1);c.run(8);assert zram()[symbols['zCurrentTempo']]==0x0a,'Invincibility restored wrong music'
 # Retained music remains addressable through the ordinary command map.
 c.command(0x9a,4)
 retained_low=0x8000|(rs['Music9A']&0x7fff)
 retained_end=0x8000|(rs['MusicEggEnd']&0x7fff)
 for _ in range(75):
  c.run(8);z=zram()
  assert z[symbols['zCurrentTempo']]==0x3a,'Retained track not selected'
  assert all(z[first+i*stride]&128 and retained_low<=pc(z,i)<retained_end for i in range(9))
 report=dict(rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),song='Chaotix Soda Pop',music_slot='9C',FM_parts=5,PSG_parts=3,S1_S2_drums=True,complete_DAC_loops=wraps,complete_lead_loops=lead_wraps,melody_positions=len(positions),samples=sorted(samples),ring_hit_checkpoint_interruptions=True,one_up_restoration=True,invincibility_restoration=True,mechanical_dance_retained_slot="9A",retained_track_playback=True)
 (ROOT/'sound/s3k/generated/test-egg-music.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT '+json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
