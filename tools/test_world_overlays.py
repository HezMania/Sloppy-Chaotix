"""Integrated source transparent panels and fullscreen flash/next-frame repair."""
import ctypes as C,hashlib,json,os,struct,sys
from pathlib import Path
import test_world_32x as t
from mm_busy_fixture import seed_grounded_spawn
R=t.ROOT;O=t.OUT

def scenario(region):
 c=t.core(region);c.word(0xff84,1);c.word(0xfe02,1);c.run(480);c.byte(0xf744,1);c.word(0xf700,1552);c.word(0xf704,0);seed_grounded_spawn(c,1712,168);c.run(12)
 pcode=c.word(0xd000)<<16|c.word(0xd002);qcode=c.word(0xd4a0)<<16|c.word(0xd4a2)
 def hide_players():t.long(c,0xd000,0);t.long(c,0xd4a0,0)
 def clear_objects():
  for a in range(0xd940,0xf500,74):t.blank(c,a)
 clear_objects();hide_players();c.run(8)
 report=json.loads((O/'world-render-source.json').read_text());mapping={int(k):v for k,v in report['source_color_map'].items()};src=json.loads((R/'exports/World Entrance/sprites.json').read_text())['banks']['92'][0];raw_source=bytes.fromhex(src['pixels']);size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def frame():
  assert c.dll.retro_serialize(buf,size);raw=buf.raw;p=12;chunks={}
  while p+5<size:
   k,n=struct.unpack_from('<BI',raw,p);p+=5;chunks[k]=raw[p:p+n];p+=n
  d=chunks[37];fb=bytearray(len(d));fb[::2]=d[1::2];fb[1::2]=d[::2];display=struct.unpack_from('<H',chunks[32],0x4a)[0]&1;images=[]
  for bank in range(2):
   b=bank*131072;images.append([bytes(fb[b+struct.unpack_from('>H',fb,b+y*2)[0]*2:b+struct.unpack_from('>H',fb,b+y*2)[0]*2+320])for y in range(224)])
  return images[display],images
 def obj(a,f,x,y,priority=0x380):
  t.blank(c,a);t.long(c,a,t.address('DisplaySprite'));t.long(c,a+12,t.address('Map_WorldObjects'));c.byte(a+4,0x44);c.byte(a+7,160);c.word(a+8,priority);c.byte(a+34,f);c.word(a+16,c.word(0xf700)+x);c.word(a+20,c.word(0xf704)+y)
 raw=0xd98a;panel=0xd940;obj(raw,report['public_models']['WORLD_Frame_Attraction1'],116,112);c.run(8);before,_=frame()
 expected={(80+i%72,92+i//72):mapping[v]for i,v in enumerate(raw_source)if v};assert len(expected)==2880
 for(x,y),v in expected.items():assert before[y][x]==v
 # Bank-local panel lives in the source overlay pass, after bitmap and actors.
 obj(panel,report['public_models']['WORLD_Frame_Panel32'],100,112,0x300);c.run(8);after,_=frame();inside=outside=0
 for(x,y),v in expected.items():
  if 100<=x<132:assert after[y][x]==0,('Sourcepanelclear',x,y);inside+=1
  else:assert after[y][x]==v,('Sourcepaneloutside',x,y);outside+=1
 assert(inside,outside)==(1280,1600)
 t.long(c,panel,0);c.run(8);restored,_=frame()
 for(x,y),v in expected.items():assert restored[y][x]==v,('Panelnexteframe',x,y)
 clear_objects();t.long(c,0xd000,pcode);t.long(c,0xd4a0,qcode);seed_grounded_spawn(c,1712,168)
 def step(n):
  for _ in range(n):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 def support(image):return[sum(v in slots for row in image for v in row)for slots in(set(range(160,176)),set(range(224,240)))]
 step(16);before,_=frame();body_before=support(before);assert min(body_before)>=30,('Realactorsmissingbeforeflash',body_before)
 fx=0xd940;t.blank(c,fx);t.long(c,fx,t.address('World_Announcement'));white=report['source_color_map']['5'];seen=[];full=[];native=[]
 for video in range(16):
  step(1);image,banks=frame();white_count=sum(row.count(white)for row in image);actor=support(image);native.append([video,c.byte(fx+5),c.word(fx+0x2e),c.word(fx+0x30),c.byte(fx+4)&128])
  if white_count>65000:seen.append(video);assert actor==[0,0],('Flashdidnotcoveractors',video,actor);assert image[96][304]==white;full.append(white_count)
 assert seen,('Nativeflashneverpresented',native)
 assert full==[320*224],('Sourcefullscreenflash',seen,full)
 image,banks=frame();body_after=support(image);assert min(body_after)>=30,('Realactorsnotrestored',body_after);assert image[96][304]==0
 for b in banks:assert b[96][304]==0,'Fullscreenflashpersistedinhiddenbank'
 assert not(c.word(fx)or c.word(fx+2)),'Originalflashcallbackdidnotdelete'
 result=dict(passed=True,region=region,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),source_panel_inside_zero_pixels=inside,source_panel_outside_unchanged_pixels=outside,panel_next_frame_restored=True,flash_source_index=5,flash_hardware_slot=white,flash_presented_video_frames=seen,flash_pixels=full,actual_actor_support_before=body_before,actual_actor_support_after=body_after,flash_covers_both_actual_actors=True,fullscreen_dirty_bounds_restore_both_banks=True,native_flash_lifetime_trace=native);(O/f'test-world-overlays-{region}.json').write_text(json.dumps(result,indent=2)+'\n');print('REPORT',json.dumps(result),flush=True);os._exit(0)
if __name__=='__main__':scenario(sys.argv[1]if len(sys.argv)>1 else'auto')
