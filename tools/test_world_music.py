"""Exercise Island Door Into Summer, complete DAC superloops and level music restoration."""
import hashlib,json,os,re,struct,subprocess,sys,traceback,wave
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]
def instrumented():
 rom=bytearray(Path(os.environ.get('WORLD_TEST_ROM',ROOT/'sonic-engine.32x')).read_bytes());base=0x7ff00;assert rom[base:base+256]==bytes([255])*256
 source=f''' org ${base:X}
 moveq #0,d0
 move.b ($FFFFF5C0).w,d0
 beq.s snapshot
 clr.b ($FFFFF5C0).w
 jsr (${address('PlaySound'):X}).l
snapshot:
 tst.b ($FFFFF5C1).w
 beq.s done
 clr.b ($FFFFF5C1).w
 move.w #$100,($A11100).l
waitbus:
 btst #0,($A11100).l
 bne.s waitbus
 lea ($A01BF0).l,a0
 lea ($FF7000).l,a1
 move.w #$40F,d0
copy:
 move.b (a0)+,(a1)+
 dbf d0,copy
 move.w #0,($A11100).l
done:
 rts
'''
 folder=ROOT/'sound/s3k/generated';(folder/f'world-test-hook-{os.getpid()}.asm').write_text(source)
 name=f'sound/s3k/generated/world-test-hook-{os.getpid()}'
 p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',name+'.asm,'+name+'.bin'],cwd=ROOT,capture_output=True);assert not p.returncode,p.stdout
 raw=(ROOT/(name+'.bin')).read_bytes();assert len(raw)<=256;rom[base:base+len(raw)]=raw;struct.pack_into('>I',rom,address('VBla_Music')+2,base)
 struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);return bytes(rom)
def scenario(region):
 em.test_rom=instrumented;em.address=address;core=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 # A000 is live collision-candidate RAM in gameplay. Snapshot into unused Island
 # chunk padding above chunk224; Island uses170 chunks.
 def snapshot():
  core.byte(0xf5c1,1);core.run(2);assert core.byte(0xf5c1)==0
  return bytes(core.byte(0x7000+i) for i in range(0x410))
 core.snapshot=snapshot

 symbols={k:int(v,16) for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/driver.h').read_text())};romsymbols={k:int(v,16) for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/rom.h').read_text())}
 first=symbols['zTracksStart']-0x1bf0;stride=symbols['TrackSize'];listing=(ROOT/'sound/s3k/rom.lst').read_text()
 def ptr(state,i):return struct.unpack_from('<H',state,first+i*stride+3)[0]
 def tempo(state):return state[symbols['zCurrentTempo']-0x1bf0]
 def freeze():
  display=address('DisplaySprite')
  for slot in range(128):
   a=0xd000+slot*0x4a;value=display if slot==0 else 0;core.word(a,value>>16);core.word(a+2,value)
  core.byte(0xf744,1)
 core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
 for act in range(4):
  core.word(0xfe30,0);core.word(0xff84,0);core.word(0xffe8,act*2);core.byte(0xffcf,act*2);core.word(0xfe10,0x800);core.word(0xfe02,1);core.run(480)
  expected_tempo=[0x35,0x26,0x46,0x25][act];assert tempo(core.snapshot())==expected_tempo,('World time score selected',act,tempo(core.snapshot()),expected_tempo)
 freeze();results={}
 for song,prefix,expected in ((0x94,'Walkin',0x35),(0x95,'HyperHyper',0x26),(0x96,'EveningStar',0x46),(0x97,'Moonrise',0x25)):
  core.word(0xffe8,(song-0x94)*2)
  core.command(song,3);core.audio.clear();last=None;wraps=0;samples=set();lead=set();audio=bytearray()
  # Moonrise FM1 is the short repeating bass figure; its melodic phrase is FM2.
  melody_track=2 if prefix=='Moonrise'else 1
  start=0x8000|(romsymbols[f'Music{song:02X}']&0x7fff);end=0x8000|(romsymbols[f'MusicWorld{song:02X}End']&0x7fff)
  m=re.search(r'\b([0-9A-F]+) :[^\n]*'+'World'+prefix+'_DACLoop:',listing);assert m,prefix;mainloop=0x8000|(int(m[1],16)&0x7fff)
  for tick in range(10000):
   core.run(8);state=core.snapshot();sp=state[first+9]
   assert tempo(state)==expected,('Song tempo',prefix,tick,tempo(state))
   assert all(state[first+i*stride]&128 for i in range(9)),('A music part stopped',prefix,tick)
   assert all(start<=ptr(state,i)<end for i in range(9)),('Track outside song',prefix,tick)
   assert all(0x2a<=state[first+i*stride+9]<=0x30 for i in range(9)),('Call stack overflow',prefix,tick)
   note=state[first+13];assert note in {0x80,0x81,0x82,0x83,0xa0,0xa1,0xa2,0xa3,0xa5,0xab,0xac,0xae,0xb0},('NonS1/S2 drum',prefix,hex(note));samples.add(note);lead.add(ptr(state,melody_track))
   # DAC patterns have their own PCs; the outer return address tracks complete
   # source superloops, rather than mistaking a pattern call for a song loop.
   if sp==0x2e:
    returning=struct.unpack_from('<H',state,first+0x2e)[0]
    if last is not None and returning<last and returning>=mainloop:wraps+=1
    last=returning
   if len(audio)<44100*4*20:audio.extend(core.audio[:44100*4*20-len(audio)])
   core.audio.clear()
   if wraps>=2:break
  assert wraps>=2 and len(lead)>10,(prefix,wraps,len(lead))
  pcm=struct.unpack('<'+'h'*(len(audio)//2),audio);assert max(pcm)-min(pcm)>1000,'Silent song'
  with wave.open(str(ROOT/f'sound/s3k/generated/world-{prefix.lower()}-{region}.wav'),'wb') as output:output.setnchannels(2);output.setsampwidth(2);output.setframerate(44100);output.writeframes(audio)
  for _ in range(20):
   core.command(0xb5,3);state=core.snapshot();assert all(not state[first+i*stride]&4 for i in (1,2,3)),('Rings stole melody',prefix)
  core.run(160);core.command(0x88,300);assert tempo(core.snapshot())==expected,('1up restored wrong World music',prefix)
  core.command(0x87,3);display=address('Sonic_Display');core.word(0xd000,display>>16);core.word(0xd002,display);core.byte(0xfe2d,1);core.word(0xd036,1);core.run(8);assert tempo(core.snapshot())==expected,'Invincibility did not restore World score'
  core.command(0xe2,3);core.byte(0xfe2e,1);core.word(0xd038,1);core.run(8);assert tempo(core.snapshot())==expected,'Speed shoes did not restore World score'
  results[prefix]=dict(complete_dac_superloops=wraps,dac_pattern_return_observations=tick+1,s1_s2_samples=sorted(hex(n) for n in samples if n!=0x80),melody_positions=len(lead),rings_preserve_melody=True,one_up_restores_world_score=True,invincibility_restores_world_score=True,speed_shoes_restore_world_score=True)
 return dict(region=region,rom_sha256=hashlib.sha256(Path(os.environ['WORLD_TEST_ROM']).read_bytes()).hexdigest(),instrumented_z80_snapshot=True,all_four_times_start_original_world_score=True,songs=results)
def main():
 if len(sys.argv)>1:
  try:print('REPORT '+json.dumps(scenario(sys.argv[1])),flush=True);os._exit(0)
  except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
 report={}
 for region in ('auto','pal'):
  p=subprocess.run([sys.executable,__file__,region],cwd=ROOT,capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
  report[region]=json.loads(next(s[7:] for s in p.stdout.splitlines() if s.startswith('REPORT ')))
 (ROOT/'sound/s3k/generated/test-world-music.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
if __name__=='__main__':main()
