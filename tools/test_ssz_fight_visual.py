"""Guided real SSZ fight, original face palettes and phase captures; no NTSC.

Only the players are placed for collisions. Boss health, phases, cooldowns,
rendering and presentation remain production code.
"""
import ctypes as C,hashlib,json,os,struct,sys
from pathlib import Path
import test_sound as em
from test_32x_sonic import address,wait_mapped_title
from boss_combat_entry import enter,finish
R=Path(__file__).resolve().parents[1]

def main():
 path=Path(os.environ['ENGINE_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image
 c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto')
 c.run(720);wait_mapped_title(c);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xff84,1);c.byte(0xff97,0);c.byte(0xffe3,0);c.word(0xfff6,0);c.byte(0xffcd,0);c.word(0xff00,0)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 owned=enter(c,0x304,3);callback=address('CB_Actor');work=address('CB_Work')&65535;roll=address('id_Roll')
 retail=(R.parent/'chaotix-master/out/chaotix.32x').read_bytes()
 expected={tuple(v&0x7fff for v in struct.unpack_from('>10H',retail,p-0x700000))for p in(0x9d2e5c,0x9d2e92)}
 out=R/'32x/generated/ssz-depth-fight-visual'/hashlib.sha256(image).hexdigest()[:8];out.mkdir(parents=True,exist_ok=True)
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 def face():return tuple(c.word(0x9d00+i*2)&0x7fff for i in range(111,121))
 def clut():
  assert c.dll.retro_serialize(buf,size);raw=buf.raw;at=12
  while at+5<len(raw):
   kind,z=struct.unpack_from('<BI',raw,at);at+=5
   if kind==38:return list(struct.unpack_from('<256H',raw,at))
   at+=z
  raise AssertionError('Missing CLUT')
 hits=[];states=set();palettes=set();captures=[];previous=8;due=set();last_phase=None;done=False
 for frame in range(12000):
  c.word(0xd034,127);c.word(0xd4d4,123)
  targets=[a+8 for a in range(0xd940,0xf500,74)if ptr(a)==callback and c.word(a+14)==0x110 and c.byte(a+8+0x24)==6]
  if c.byte(0xf600)==12 and c.byte(0xff8d)==3 and targets:
   b=targets[0];phase=c.byte(b+0x25);health=c.word(work+6);states.add(phase)
   if health<previous:
    hits.append(dict(frame=frame,health=health));previous=health;due.update((frame,frame+2,frame+8))
   # Observe exact original source colors before defeat fading begins.
   colors=face()
   if health>0 and colors in expected:palettes.add(colors)
   if phase!=last_phase:due.add(frame);last_phase=phase
   if frame in due and len(captures)<80:
    stem=f'frame-{frame:05d}-hp{health}-phase{phase:02x}';c.save_frame(str(out/(stem+'.png')))
    captures.append(dict(frame=frame,health=health,phase=phase,source_face_palette=list(colors),actual_CLUT=clut(),file=stem+'.png',presented_ticket=c.word(0x7ba4),epoch=c.word(0x7ba6)))
    if hits and frame==hits[0]['frame']+2:
     (out/'hybrid-body-state.state').write_bytes(buf.raw)
    if frame==502:
     (out/'purple-frame-502.state').write_bytes(buf.raw)
     (out/'purple-frame-502.actors').write_bytes(bytes(c.byte(a)for a in range(0xd940,0xf500)))
   c.word(0xd010,c.word(b+8));c.word(0xd014,c.word(b+12)-16);c.byte(0xd02a,c.byte(0xd02a)|6)
   c.byte(0xd01e,14);c.byte(0xd01f,7);c.byte(0xd020,roll);c.word(0xd018,0);c.word(0xd01a,0x200)
  c.run(1)
  if owned:assert not c.word(0x7bac),('Owned visual fight fault',frame,c.word(0x7bac))
  if hits and c.byte(0xff8d)==0:done=True;break
 released=finish(c,owned,3)if done else None
 report=dict(rom_sha256=hashlib.sha256(image).hexdigest(),passed=done and previous==0 and len(hits)==8 and palettes==expected,frames=frame+1,hits=hits,source_health_and_phases_untouched=True,player_contact_guided=True,observed_target_states=sorted(states),both_original_source_face_palettes=palettes==expected,palette_patterns=[list(p)for p in palettes],capture_count=len(captures),captures=captures,owned_release=released,scope='Guided fight/source-palette and visual captures only. No NTSC performance claim; captures include asynchronous native/GPU timestamps, not a per-pixel palette-latency assertion.')
 (out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()if k!='captures'}));assert report['passed'],report
if __name__=='__main__':main()
