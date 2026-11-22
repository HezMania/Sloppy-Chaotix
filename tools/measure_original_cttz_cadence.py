"""Measure original NTSC CTTZ boss with unmodified game/render code.

The initial state was reached through the original stage5 camera/boss intro.
Only player positions, rolling state and temporary damage protection are guided;
boss health, phases, renderer code and clocks are never patched.
"""
import ctypes as C,struct,json,hashlib,os,sys
from pathlib import Path
import test_sound as em
R=Path(__file__).resolve().parents[1];ROM=R.parent/'chaotix-master/out/chaotix.32x'
class Options(dict):
 def __setitem__(self,k,v):
  if k==b'picodrive_region':v=b'US'
  if k in(b'picodrive_overclk68k',b'picodrive_frameskip'):v=b'disabled'
  super().__setitem__(k,v)
class Core(em.Core):
 def __setattr__(self,k,v):super().__setattr__(k,Options()if k=='options'else v)

def main():
 em.test_rom=lambda:ROM.read_bytes();c=Core(R/'tools/32x/picodrive_libretro.dll')
 initial=(R/'TEMPfolder/reference-cttz-boss-stage5.state').read_bytes()
 c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];c.dll.retro_unserialize.restype=C.c_bool
 assert c.dll.retro_unserialize(C.create_string_buffer(initial),len(initial))
 assert c.dll.retro_get_region()==0 and c.options[b'picodrive_region']==b'US'
 c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();buffer=C.create_string_buffer(n)
 def actor_list():
  result=[]
  for head in(0xe028,0xe02a,0xe02c,0xe02e):
   p=c.word(head);seen=set()
   while p and p not in seen and len(seen)<128:
    seen.add(p);result.append((head,p,c.word(p+6),c.byte(p+0x24),c.byte(p+0x25)));p=c.word(p)
  return result
 def shift_player(p,x,y):
  dx=(x-c.word(p+8))<<16;dy=(y-c.word(p+12))<<16
  q=c.word(p+0x3a);r=c.word(q+0x2a)
  for a in(p,q,r):
   for off,d in((8,dx),(12,dy)):
    v=(c.word(a+off)<<16|c.word(a+off+2))+d;c.word(a+off,v>>16);c.word(a+off+2,v)
 def render_state():
  assert c.dll.retro_serialize(buffer,n)
  raw=buffer.raw;p=12;ram=None;fs=None
  while p+5<len(raw):
   kind,size=struct.unpack_from('<BI',raw,p);p+=5
   if kind==32:fs=struct.unpack_from('<H',raw,p+0x4a)[0]&1
   elif kind==36:
    d=raw[p:p+size];ram=bytearray(size);ram[::2]=d[1::2];ram[1::2]=d[::2]
   p+=size
  free,base=struct.unpack_from('>2I',ram,0x3860);free&=0x3ffff;base&=0x3ffff
  cur=base;active=0;seen=set()
  while cur not in seen and active<=2048:
   seen.add(cur);cur=base+struct.unpack_from('>H',ram,cur+2)[0]
   if cur==free:break
   active+=1
  assert active<=2048,('Original pool parse',active,hex(cur),hex(base),hex(free))
  return fs,active
 previous_update=c.word(0xe004);previous_ready=c.word(0xe006);previous_fs,_=render_state()
 rows={};hits=[];last_health=c.word(0xfbd2);zero_at=None;poses={};max_particles=0;mode5_frames=0;body51_frames=0
 for f in range(7000):
  actors=actor_list();roots=[p for h,p,k,cl,ph in actors if k==0x110 and cl==0]
  if not roots:break
  root=roots[0];phase=c.byte(root+0x25);health=c.word(0xfbd2)
  if health!=last_health:hits.append(dict(frame=f,before=last_health,after=health,phase=phase));last_health=health
  if not health and zero_at is None:zero_at=f
  guide=f>=600 and health>0
  targets=[p for h,p,k,cl,ph in actors if k==0x110 and cl==0x1e]
  for i,p in enumerate((c.word(0xe034),c.word(0xe036))):
   c.word(p+0x30,120)
   if guide and targets:
    b=targets[0];shift_player(p,c.word(b+8)+i*8,c.word(b+12)-16)
    c.byte(p+7,6);c.byte(p+0x25,c.byte(p+0x25)|0x10)
    c.word(p+0x18,0);c.word(p+0x1a,0);c.word(p+0x1c,2);c.word(p+0x1e,0)
  c.run(1)
  update=c.word(0xe004);ready=c.word(0xe006);fs,particles=render_state()
  category='stationary'if f<600 else('defeat'if not health else'guided-combat')
  row=rows.setdefault(category+':'+hex(phase),dict(video_frames=0,gameplay_vblanks=0,render_ready_vblanks=0,framebuffer_flips=0,peak_particles=0,mode5_object_frames=0,raw_body51_frames=0))
  row['video_frames']+=1;row['gameplay_vblanks']+=(update-previous_update)&65535;row['render_ready_vblanks']+=(ready-previous_ready)&65535;row['framebuffer_flips']+=fs!=previous_fs;row['peak_particles']=max(row['peak_particles'],particles)
  max_particles=max(max_particles,particles)
  has_mode5=any(c.byte(p+0x12)==5 and c.byte(p+5)&128 for h,p,k,cl,ph in actors)
  has_body51=False
  for h,p,k,cl,ph in actors:
   if c.byte(p+0x10)==0 and c.byte(p+0x11)==0:
    bank,frame=c.byte(p+0x13),c.byte(p+0x20)
    if k==0x110:poses[f'{bank}:{frame}']=poses.get(f'{bank}:{frame}',0)+1
    has_body51|=bank==55 and frame==51
  row['mode5_object_frames']+=int(has_mode5);row['raw_body51_frames']+=int(has_body51);mode5_frames+=has_mode5;body51_frames+=has_body51
  previous_update,previous_ready,previous_fs=update,ready,fs
  if f in(599,1200)or particles and max_particles==particles:c.save_frame(str(R/f'TEMPfolder/original-cttz-cadence-{category}.png'))
  if zero_at is not None and f-zero_at>=700:break
 totals={key:sum(r[key]for r in rows.values())for key in('video_frames','gameplay_vblanks','render_ready_vblanks','framebuffer_flips')}
 result=dict(reference_rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),core_sha256=hashlib.sha256((R/'tools/32x/picodrive_libretro.dll').read_bytes()).hexdigest(),forced_region='US NTSC',retro_region=c.dll.retro_get_region(),options={k.decode():v.decode()for k,v in c.options.items()},unmodified_original_code=True,boss_health_and_phase_not_edited=True,guided_player_contact_after_stationary_frames=600,frames=f+1,hits=hits,final_health=c.word(0xfbd2),peak_original_particles=max_particles,mode5_object_frames=mode5_frames,raw_body51_frames=body51_frames,totals=totals,by_phase=rows,source_pose_counts=poses,scope='Original-game software cadence baseline in this PicoDrive core; not cycle-exact hardware proof and does not relax Sonic Engine timing thresholds')
 (R/'32x/generated/original-cttz-ntsc-cadence.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:
  import traceback;traceback.print_exc();sys.stderr.flush();os._exit(1)
