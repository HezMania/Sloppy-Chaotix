"""Read-only Egg entry terrain ownership and real rightward-input diagnostic."""
import os,json,sys,hashlib
from pathlib import Path
import test_sound as em
from test_32x_sonic import address,wait_mapped_title,physical_rom_offset
from test_level_entry import request_stage
ROOT=Path(__file__).resolve().parents[1]

def main():
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);wait_mapped_title(c)
 c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 request_stage(c,0x504,encounter=1)
 for _ in range(1500):
  c.run(1)
  if c.word(0xf5aa)==0x4250 and c.word(0x7ba4)>=90:break
 def word(n):return c.word(address(n)&65535)
 layout=address('v_lvllayout')&65535;chunks=address('v_128x128')&65535
 ptr=word('v_collindex')<<16|c.word((address('v_collindex')+2)&65535)
 primary=physical_rom_offset(ptr);grid=[]
 for x in range(0xec0,0x1000,8):
  y=0x100;p=c.word(layout+8+(y>>7)*4);cid=c.byte((p+(x>>7))&65535)
  at=chunks+cid*128+(y&0x70)+((x>>3)&14);raw=c.word(at&65535)
  grid.append(dict(x=x,row_pointer=p,chunk=cid,raw=raw,shape=image[primary+(raw&1023)]))
 frames=[];c.buttons.add(7)
 for n in range(180):
  c.run(1)
  frames.append(dict(video=n,frame=c.word(0xfe04),x=c.word(0xd010),y=c.word(0xd014),routine=c.byte(0xd005),status=c.byte(0xd02a)))
 c.buttons.clear();c.save_frame(str(ROOT/'TEMPfolder/egg-right-floor-diagnostic.png'))
 report=dict(sha256=hashlib.sha256(image).hexdigest(),collision_pointer=hex(ptr),layout_dimensions=[c.word(layout+i)for i in(0,2,4,6)],grid=grid,frames=frames)
 (ROOT/'TEMPfolder/egg-right-floor-diagnostic.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()if k!='frames'}),flush=True)
 os._exit(0)

if __name__=='__main__':main()
