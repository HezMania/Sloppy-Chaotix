"""Live source elevator full-stroke, momentary pressure and walking-off gravity."""
import hashlib,json,os,sys,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as lookup
from test_ring_loss import RenderState
from mm_busy_fixture import seed_grounded_spawn
ROOT=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup)
def scenario(region,section,mode):
 path=Path(os.environ['ISLAND_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def code(a):return c.word(a)<<16|c.word(a+2)
 c.run(720);c.word(0xFF84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xFE10,0x700+section);c.word(0xFE02,1);c.run(480)
 x,home=(288,1616)if section==3 else(992,1680);h=15 if mode>=2 else 19
 c.byte(0xF744,0);c.word(0xF700,max(0,x-160));c.word(0xF704,home-160);seed_grounded_spawn(c,x,home-16+1-h-6)
 # Load actual source entries; no manually constructed gameplay callbacks.
 for _ in range(8):c.word(0xD034,127);c.word(0xD4D4,123);c.run(1)
 slots=range(0xD940,0xF500,74);lift=next(a for a in slots if code(a)==address('Island_Obj100'));plate=next(a for a in slots if code(a)==address('Island_Obj1E0'))
 identities=[(c.byte(a+0x2c),c.byte(a+0x47),c.word(a+0x48))for a in(lift,plate)]
 state=RenderState(c);first=previous=state.sample()[0];native=c.word(0xFE04);held=longest=0;positions=[];ys=[];frames=0
 def step():
  nonlocal previous,held,longest,frames
  c.word(0xD034,127);c.word(0xD4D4,123);c.run(1);now,_=state.sample();held=held+1 if now==previous else 0;longest=max(longest,held);previous=now;frames+=1
  assert c.byte(0xF600)==12 and c.byte(0xD005)==2 and c.word(0xFE08)==0
  positions.append(c.word(0xD014));ys.append(c.word(lift+20))
 for _ in range(285):step()
 assert min(ys)==home-256 and max(ys)<=home,('Original full256px stroke',section,mode,min(ys),max(ys),home)
 assert len(set(positions))>100,('Primary not carried by normal native callbacks',section,mode,len(set(positions)))
 # The final section's shaft has a real right wall below its upper exit.
 # Stay on the source momentary plate until the lift raises us past it.
 for _ in range(270):
  if c.word(lift+20)<=home-248:break
  step()
 assert c.word(lift+20)<=home-248,('Lift failed to return to upper exit',section,mode,c.word(lift+20))
 exit_start=len(positions);exit_height=c.word(0xD014)
 c.buttons.add(7)
 for exit_frame in range(80):
  if section==4 and exit_frame<2:c.buttons.add(8)
  else:c.buttons.discard(8)
  step()
  if c.word(0xD010)>x+90:break
 c.buttons.clear();before=c.word(0xD014)
 for _ in range(60):step()
 if c.byte(0xD02A)&8:assert c.byte(0xD041)not in(c.byte(lift+0x25),c.byte(plate+0x25)),('Stale old lift/plate standing owner',section,mode,c.word(0xD010),c.word(0xD014),c.byte(0xD041),hex(code(lift)),hex(code(plate)),c.word(lift+16),c.word(lift+20),c.byte(lift+0x25),c.byte(plate+0x25))
 assert c.word(0xD010)>x+70 and any(v!=exit_height for v in positions[exit_start:]),('Leaving the source lift did not restore ordinary motion/gravity',section,mode,c.word(0xD010),exit_height,positions[-8:])
 for a,expected in zip((lift,plate),identities):
  if code(a)in(address('Island_Obj100'),address('Island_Obj1E0')):assert(c.byte(a+0x2c),c.byte(a+0x47),c.word(a+0x48))==expected
 updates=(c.word(0xFE04)-native)&65535;assert updates>=frames-2 and longest<=1,(frames,updates,longest)
 assert path.read_bytes()==image
 r=dict(region=region,section=section,mode=mode,rom_sha256=hashlib.sha256(image).hexdigest(),actual_source_callbacks=True,normal_physics_ai_and_inputs=True,lift_range=[min(ys),max(ys)],source_home=home,distinct_primary_heights=len(set(positions)),walked_off=section==3,jumped_through_source_shaft_exit=section==4,no_stale_platform_owner=True,video_frames=frames,gameplay_updates=updates,presented_frames=previous-first,longest_renderer_hold=longest)
 (ROOT/f'32x/generated/test-island-lift-{region}-{section}-{mode}.json').write_text(json.dumps(r,indent=2)+'\n');print('REPORT '+json.dumps(r),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]));os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
