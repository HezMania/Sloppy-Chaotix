"""Diagnostic only: identify the ordinary BBZ object triggering sync failure.

Uses the unchanged full player/source-pixel and exact phase/alternation tests.
Removing a scenery object is localization, never a regression-test substitute.
"""
import ctypes as C,json,os,re,struct,sys,traceback
from pathlib import Path
import test_32x_sonic as fixture
R=Path(__file__).resolve().parents[1];remove=os.environ.get('BOSS_SYNC_REMOVE_CALLBACK','none');original=fixture.verify_motion_sync
report_name=os.environ.get('BOSS_SYNC_REPORT_STEM',f'player-sync-object-{remove}')
rows=[]
def idle_patch_read(core):
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text();sites=[]
 for m in re.finditer(r'^([0-9A-F]{8})\s+(6[067][0-9A-F]{2})\s+([^\n]+)',listing,re.M):
  a=int(m[1],16);op=int(m[2],16);disp=op&255
  if disp<128:continue
  n=254-disp;t=a-n
  if n not in (2,4,6,8)or t<0:continue
  w=struct.unpack_from('>H',image,t)[0];ok=n==2 and w&0xf000!=0x6000
  if n==4:ok=(w&0xff3f)==0x4a38 or(w&0xc1ff)==0x0038 or(w&0xf13f)==0xb038
  if n==6:
   hi=struct.unpack_from('>H',image,t+2)[0];ok=(hi&0xe0)==0xe0 and(w in(0x4a39,0x4a79,0x4ab9)or(w&0xc1ff)==0x0039 or(w&0xf13f)==0xb039)or w==0x0838 or(w&0xffbf)==0x0c38
  if n==8:
   hi=struct.unpack_from('>H',image,t+4)[0];ok=(hi&0xe0)==0xe0 and(w==0x0839 or(w&0xffbf)==0x0c39)or w==0x0cb8
  if ok:sites.append(dict(address=a,original=op,body_bytes=n,source=m[3].strip()))
 if os.environ.get('BOSS_SYNC_EXTRA_IDLE_SITE'):
  a=int(os.environ['BOSS_SYNC_EXTRA_IDLE_SITE'],0);sites.append(dict(address=a,original=struct.unpack_from('>H',image,a)[0],body_bytes=4,source='Matched diagnostic wrapper branch'))
 assert len(sites)<=10
 code=b''.join(struct.pack('>HII',0x33f9,row['address'],0xff7c00+i*2)for i,row in enumerate(sites))+bytes.fromhex('33FC000100FF7BFE')+struct.pack('>HI',0x4ef9,fixture.address('DeleteObject'))
 assert len(code)<126
 for i,b in enumerate(code):core.byte(0x7b80+i,b)
 core.word(0x7bfe,0)
 free=next(a for a in range(0xd940,0xf500,74)if not(core.word(a)<<16|core.word(a+2)))
 core.word(free,0xff);core.word(free+2,0x7b80)
 for _ in range(4):
  core.run(1)
  if core.word(0x7bfe)==1:break
 assert core.word(0x7bfe)==1,'Native read-only opcode observer did not execute'
 for i,row in enumerate(sites):
  row['observed']=core.word(0x7c00+i*2);row['different']=row['observed']!=row['original'];row['address']=hex(row['address']);row['original']=hex(row['original']);row['observed']=hex(row['observed'])
 return sites
def localized(core,*args):
 if core.word(0xfe10)==0x200:
  callbacks={name:fixture.address(name)for name in ('GiantReward','BBZFadeWall')};objects=[]
  for slot in range(0xd940,0xf500,74):
   callback=core.word(slot)<<16|core.word(slot+2)
   if callback:
    name=next((n for n,p in callbacks.items()if p==callback),hex(callback));objects.append(dict(slot=hex(slot),callback=name,x=core.word(slot+16),y=core.word(slot+20),frame=core.byte(slot+34)))
    if remove==name:core.word(slot,0);core.word(slot+2,0)
  rows.append(dict(level='0x200',remove=remove,objects=objects));print('LOCALIZATION '+json.dumps(rows[-1]),flush=True)
  if os.environ.get('BOSS_SYNC_READ_IDLE_PATCHES')=='1':
   rows[-1]['native_idle_candidates']=idle_patch_read(core);print('IDLE_PATCHES '+json.dumps(rows[-1]['native_idle_candidates']),flush=True)
  if os.environ.get('BOSS_SYNC_SERIALIZE_ONLY')=='1' or os.environ.get('BOSS_SYNC_SNAPSHOT_ONLY')=='1':
   core.dll.retro_serialize_size.restype=C.c_size_t;n=core.dll.retro_serialize_size();buffer=C.create_string_buffer(n)
   assert core.dll.retro_serialize(buffer,n)
   if os.environ.get('BOSS_SYNC_SNAPSHOT_ONLY')=='1':rows[-1]['read_only_snapshot']=True
   else:
    core.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];core.dll.retro_unserialize.restype=C.c_bool
    assert core.dll.retro_unserialize(buffer,n)
    rows[-1]['unmodified_state_roundtrip']=True
  if os.environ.get('BOSS_SYNC_PROFILE')=='1':
   from profile_shared_frame import install
   read=install(core)
   try:return original(core,*args)
   finally:rows[-1]['render_profile']=read();print('RENDER_PROFILE '+json.dumps(rows[-1]['render_profile']),flush=True)
 return original(core,*args)
fixture.verify_motion_sync=localized
try:
 result=fixture.scenario('auto');report=dict(diagnostic_only=True,removed_callback=remove,rom=os.environ['ENGINE_TEST_ROM'],unchanged_full_phase_assertions=True,passed=True,localization=rows,result=result)
 (R/f'TEMPfolder/{report_name}.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True);sys.stdout.flush();os._exit(0)
except BaseException:
 report=dict(diagnostic_only=True,removed_callback=remove,rom=os.environ['ENGINE_TEST_ROM'],unchanged_full_phase_assertions=True,passed=False,localization=rows,error=traceback.format_exc());(R/f'TEMPfolder/{report_name}.json').write_text(json.dumps(report,indent=2));traceback.print_exc();sys.stderr.flush();os._exit(1)
