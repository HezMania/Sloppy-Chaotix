"""Read actual BBZ5 fight-floor landings using normal full-console physics.

This isolates terrain by clearing dynamic source placements after ordinary
stage loading. It is a gameplay/collision check, not a rendering timing test.
"""
import hashlib,json,os,sys,traceback,ctypes as C,struct
from pathlib import Path
import test_sound as em
from test_level_entry import enter_stage
ROOT=Path(__file__).resolve().parents[1]
P=0xD000

def main():
 path=Path(os.environ.get('ENGINE_TEST_ROM',ROOT/'sonic-engine.32x'));rom=path.read_bytes();em.test_rom=lambda:rom
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.byte(0xFF8D,0);c.word(0xFF84,0);enter_stage(c,0x204)
 c.word(0xF700,0xE00);c.word(0xF704,0x430);c.byte(0xF7AA,1)
 rows=[]
 for x in (0xE50,0xEA0,0xF00):
  from mm_busy_fixture import seed_grounded_spawn
  seed_grounded_spawn(c,x,0x480)
  c.word(P+0x34,255)
  c.run(120)
  foot=(c.word(P+0x14)+c.byte(P+0x1E))&65535
  row=dict(x=hex(x),center_y=hex(c.word(P+0x14)),foot_y=hex(foot),height=c.byte(P+0x1E),vertical_velocity=c.word(P+0x1A),grounded=not bool(c.byte(P+0x2A)&2));rows.append(row)
  c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size);c.dll.retro_serialize(buffer,size);row.update(pc=hex(struct.unpack_from('<I',buffer.raw,81)[0]),game_mode=c.byte(0xF600),pause=c.word(0xF63A),frame_counter=c.word(0xFE04))
  print(row,flush=True)
  assert row['grounded']and row['vertical_velocity']==0,('BBZ arena lacks stable ground',row)
  assert foot in (0x4DC,0x4DD,0x4E0,0x4DF),('Unexpected source fight floor',row)
 report=dict(rom_sha256=hashlib.sha256(rom).hexdigest(),normal_stage_load='0204',bridge_collision_not_added=True,landing_points=rows,timing_not_established=True)
 (ROOT/'32x/generated/chaotix-boss-bbz-floor.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
