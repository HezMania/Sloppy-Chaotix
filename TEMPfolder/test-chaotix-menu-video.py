import sys,os,struct,json,hashlib
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
p=Path('TEMPfolder/chaotix-compare3.32x');image=p.read_bytes();em.test_rom=lambda:image;c=em.Core(Path('tools/32x/picodrive_libretro.dll'));c.run(240)
def long(a,v=None):
 if v is None:return c.word(a)<<16|c.word(a+2)
 c.word(a,v>>16);c.word(a+2,v)
def rows():
 raw,w,h,pitch,fmt=c.frame;assert (w,h,fmt)==(320,224,2)
 return [sum(struct.unpack_from('<H',raw,y*pitch+x*2)[0]!=0 for y in range(top,top+8)for x in range(60,290))for top in(64,80,96,112,128,144)]
ink=rows();assert min(ink)>80,ink
original=long(0xc032);code=bytes.fromhex('13fc000000a1510731f900a15180fd8013fc008000a151074ef9')+struct.pack('>I',original)
for i,v in enumerate(code):c.byte(0x2000+i,v)
long(0xc032,0xff2000);c.run(3);mode=c.word(0xfd80);long(0xc032,original);assert mode&0x80==0,hex(mode)
initial=c.frame[0];c.buttons.add(7);c.run(2);c.buttons.clear();c.run(4);assert c.word(0xfbc0)==1 and c.frame[0]!=initial
c.dll.retro_reset();c.run(240);assert min(rows())>80
report=dict(status='PASS',rom_sha256=hashlib.sha256(image).hexdigest(),emulator='PicoDrive',native_68000_io_read=True,menu_32x_video_mode=hex(mode),title_priority_bit_cleared=True,visible_menu_rows=ink,real_menu_input_changed_text=True,reset_menu_visible=True)
Path('TEMPfolder/chaotix-comparison3-menu-video.json').write_text(json.dumps(report,indent=2)+'\n');print(report,flush=True);os._exit(0)
