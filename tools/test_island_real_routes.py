"""Walk the original five opening switch pairs with real inputs and normal AI."""
import hashlib,json,os,struct,sys,traceback,threading
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address
from test_ring_loss import RenderState
from mm_busy_fixture import seed_grounded_spawn
from import_island_objects import source
ROOT=Path(__file__).resolve().parents[1]
address=lru_cache(None)(address)
def scenario(region,section,mode,group):
 print('START',os.getpid(),region,section,mode,group,flush=True)
 def timeout():print('WATCHDOG: native route failed to return within120seconds',flush=True);os._exit(2)
 guard=threading.Timer(120,timeout);guard.daemon=True;guard.start()
 path=Path(os.environ['ISLAND_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def code(a):return c.word(a)<<16|c.word(a+2)
 rows=[(x,y,k,s)for x,y,k,s in source(section)if k in(0xF4,0xFC,0x1D8)and s==group];buttons=sorted((x,y,k)for x,y,k,s in rows if k!=0x1D8);gx,gy=next((x,y)for x,y,k,s in rows if k==0x1D8)
 assert len(buttons)==2
 c.run(720);c.word(0xFF84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);print('Legacy boot complete',flush=True);c.word(0xFE10,0x700+section);c.word(0xFE02,1);c.run(480);print('Island entry complete',flush=True)
 expected=struct.unpack_from('>I',image,address('Island_ObjectLists')+section*16+(c.word(0xFFDE)&6)*2)[0];assert code(0xF770)==expected
 x,y,_=buttons[0];h=15 if mode>=2 else 19;c.byte(0xF744,0);c.word(0xF700,max(0,x-160));c.word(0xF704,max(0,y-128));seed_grounded_spawn(c,x,y+1-h-6)
 nodes={};history=[];timing=RenderState(c);first=previous=timing.sample()[0];native=c.word(0xFE04);held=longest=0
 for tick in range(360):
  # Initial source loading/standing is natural; then walk right through both
  # real source buttons. Neither callback nor actor motion is replaced.
  c.buttons.clear()
  if tick>=20:c.buttons.add(7)
  c.word(0xD034,127);c.word(0xD4D4,123);c.run(1)
  current,_=timing.sample();held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  for a in range(0xD940,0xF500,74):
   if code(a)in(address('Island_Obj0F4'),address('Island_Obj0FC'),address('Island_Obj1D8'))and c.byte(a+0x2c)==group:nodes[code(a)]=a
  gate=nodes.get(address('Island_Obj1D8'));history.append((c.word(0xD010),c.word(0xD014),c.byte(gate+0x3C)if gate else-1))
  assert c.byte(0xF600)==12 and c.byte(0xD005)==2,('Native route stopped',section,mode,group,history[-8:])
  if gate and c.byte(gate+0x3C)==1 and c.byte(gate+0x22)==11 and c.word(0xD010)>gx+24:break
 c.buttons.clear();gate=nodes.get(address('Island_Obj1D8'))
 assert gate and c.byte(gate+0x3C)==1 and c.word(0xD010)>gx+24,('Source pair not traversable',section,mode,group,buttons,gx,gy,history[-16:],[(hex(k),hex(a),c.byte(a+0x3A),c.word(a+0x48))for k,a in nodes.items()])
 assert all(c.byte(nodes[address(f'Island_Obj{k:03X}')]+0x3A)==1 for k in(0xF4,0xFC))
 backtrack=bool(os.environ.get('ISLAND_BACKTRACK'))
 if backtrack:
  state_address=c.word(gate+0x48);assert c.byte(state_address)&1,('Opened state not remembered',section,group,hex(state_address))
  for direction,target,sign in((7,gx+400,1),(6,gx-40,-1)):
   last=c.word(0xD010);stuck=0
   for tick in range(600):
    c.buttons.clear();c.buttons.add(direction)
    if stuck>=12 and not c.byte(0xD02A)&2:c.buttons.add(8);stuck=0
    c.word(0xD034,127);c.word(0xD4D4,123);c.run(1);current,_=timing.sample();held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
    px=c.word(0xD010);stuck=stuck+1 if px==last else 0;last=px;history.append((px,c.word(0xD014),0))
    assert c.byte(0xF600)==12 and c.byte(0xD005)==2
    if(px-target)*sign>0:break
   assert(c.word(0xD010)-target)*sign>0,('Source return route not traversable',section,mode,group,direction,target,history[-12:])
   if direction==7:
    assert not any(code(a)==address('Island_Obj1D8')and c.byte(a+0x2C)==group for a in range(0xD940,0xF500,74)),('Door did not genuinely unload',section,group)
    assert c.byte(state_address)&1
  c.buttons.clear();restored=[a for a in range(0xD940,0xF500,74)if code(a)==address('Island_Obj1D8')and c.byte(a+0x2C)==group]
  assert restored and c.byte(restored[0]+0x3C)==1 and c.byte(restored[0]+0x22)==11,('Returned door closed behind player',section,mode,group)
 count=len(history);updates=(c.word(0xFE04)-native)&65535;assert updates>=count-2 and longest<=1,('Route timing',section,mode,group,count,updates,longest)
 assert path.read_bytes()==image
 r=dict(region=region,source_section=section,mode=mode,source_group=group,rom_sha256=hashlib.sha256(image).hexdigest(),source_placements=True,real_inputs=True,normal_player_callbacks=True,normal_scenery_and_ai=True,actual_unload_backtrack=backtrack,video_frames=count,gameplay_updates=updates,presented_frames=previous-first,longest_renderer_hold=longest,source_buttons=buttons,gate=[gx,gy],final_player=history[-1][:2])
 (ROOT/f'32x/generated/test-island-route-{region}-{section}-{mode}-{group}{"-backtrack"if backtrack else""}.json').write_text(json.dumps(r,indent=2)+'\n');print('REPORT '+json.dumps(r),flush=True)
 guard.cancel()
if __name__=='__main__':
 try:scenario(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]));os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
