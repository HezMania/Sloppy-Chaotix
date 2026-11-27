"""No-save live compound coverage inventory; host reads only, no ROM hooks/scratch."""
import hashlib,json,os,re,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_level_entry import request_stage
R=Path(__file__).resolve().parents[1]
def main(enc):
 path=Path(os.environ['ENGINE_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image
 listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text(errors='replace');labels={int(m[1],16):m[2]for m in re.finditer(r'^([0-9A-F]{8})\s+(CB_\w+):',listing,re.M)}
 callbacks={a for a,n in labels.items()if n in('CB_Actor','CB_SSZPanelActor')}
 assert address('CB_Actor')in callbacks
 symbol=path.with_suffix('');asset=json.loads(Path(str(symbol)+'-symbols',f'boss-{ {2:"bbz",3:"ssz",4:"aa",6:"final",7:"kai"}[enc]}-render-source.json').read_text());frame_ids=asset['frame_ids']
 c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xff84,1);c.word(0xff00,0);c.byte(0xffcd,0)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.word(0xf5ac,2);request_stage(c,(0x504,0x204,0x304,0x404,0x604,0x800,0x800)[enc-1],encounter=enc)
 def lng(a):return c.word(a)<<16|c.word(a+2)
 def protect():c.word(0xd034,127);c.word(0xd4d4,123)
 settled=0
 for _ in range(2400):
  protect();c.run(1);settled=settled+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
  if settled==120:break
 assert settled==120
 c.word(0x7bda,1);c.byte(0x7d79,1)
 for _ in range(1200):
  protect();c.run(1);assert not c.word(0x7bac)
  if c.word(0x7b82)==2 and c.word(0x7bae)and lng(0x7bb4)>=120:break
 else:raise AssertionError('No cold prime')
 ring=address('RingLoss');slot=next(a for a in range(0xd940,0xf500,74)if not lng(a))
 for i in range(74):c.byte(slot+i,0)
 c.word(slot,ring>>16);c.word(slot+2,ring);c.word(slot+16,c.word(0xd010));c.word(slot+20,c.word(0xd014)-24);c.word(0xfe20,99)
 rows={};last=c.word(0xfe04);updates=0;peak=0
 frames=int(os.environ.get('BOSS_COMPOUND_INVENTORY_FRAMES','300'))
 assert frames>0
 for video in range(frames):
  protect();c.run(1);assert not c.word(0x7bac)
  peak=max(peak,sum(lng(a)==ring for a in range(0xd940,0xf500,74)))
  now=c.word(0xfe04)
  if now==last:continue
  last=now;updates+=1
  for a in range(0xd000,0xf500,74):
   if lng(a)not in callbacks:continue
   src=a+8
   if not(c.byte(src+5)&128)or not c.byte(src+0x10):continue
   ptr=lng(src+0x10)&0xffffff;bank=c.byte(src+0x20);kind=c.word(src+6);state=c.word(src+0x24)
   region='ROM'if 0<ptr<len(image)else'RAM'if ptr>=0xff0000 else'unknown';parts=[]
   for n in range(64):
    at=ptr+n*4
    if region=='ROM'and at+4<=len(image):p=list(image[at:at+4])
    elif region=='RAM'and at+4<=0x1000000:p=[c.byte((at+i)&65535)for i in range(4)]
    else:break
    parts.append(p)
    if p[3]&128:break
   terminated=bool(parts and parts[-1][3]&128);valid=sum(f'{bank}:{p[2]}'in frame_ids for p in parts)if terminated else 0
   resource_mode=c.byte(0x9cb4)
   key=(ptr,bank,kind,state,len(parts),valid,region,terminated,resource_mode)
   if key not in rows:rows[key]=dict(pointer=hex(ptr),label=labels.get(ptr),bank=bank,resource_mode=resource_mode,source_kind=hex(kind),source_state=hex(state),part_count=len(parts)if terminated else None,valid_parts=valid,region=region,terminated=terminated,actor_update_observations=0,slots=[],tuple_variants=[])
   row=rows[key];row['actor_update_observations']+=1
   if a not in row['slots']:row['slots'].append(a)
   if parts not in row['tuple_variants']and len(row['tuple_variants'])<4:row['tuple_variants'].append(parts)
 total=sum(r['actor_update_observations']*r['valid_parts']for r in rows.values());static=sum(r['actor_update_observations']*r['valid_parts']for r in rows.values()if r['region']=='ROM')
 out=dict(diagnostic_only=True,no_state_save_load=True,no_ROM_or_scratch_hooks=True,source_unchanged=True,rom_sha256=hashlib.sha256(image).hexdigest(),encounter=enc,video_frames=frames,observed_native_update_changes=updates,ring_bursts=1,peak_rings=peak,weight_basis='visible source actor snapshots once per changed native update; NOT exact queue-call counts',weighted_valid_parts=total,weighted_static_valid_parts=static,static_weight_fraction=static/total if total else None,rows=list(rows.values()),performance_acceptance=False)
 suffix=f'-{frames}-{hashlib.sha256(image).hexdigest()[:8]}' if frames!=300 else ''
 target=R/f'32x/generated/probe-live-compound-inventory-{enc}{suffix}.json';target.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='rows'}),flush=True)
if __name__=='__main__':
 try:main(int(sys.argv[1]));os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
