"""Audit MM backdrop after returning to native title and level select."""
import ctypes as C,hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_mm_32x as t
ROOT=Path(__file__).resolve().parents[1]
def main():
 t.em.test_rom=lambda:t.ROM.read_bytes();c=t.em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720)
 def raw_background():
  c.dll.retro_serialize_size.restype=C.c_size_t
  size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size);assert c.dll.retro_serialize(buffer,size)
  chunks={};raw=buffer.raw;at=12
  while at+5<size:
   kind,length=struct.unpack_from('<BI',raw,at);at+=5
   if not length:break
   chunks[kind]=raw[at:at+length];at+=length
  data=chunks[37];ram=bytearray(len(data));ram[::2]=data[1::2];ram[1::2]=data[::2]
  # Bundled PicoDrive32X state stores VDP displaymode at P32X+0x40.
  mode=struct.unpack_from('<H',chunks[32],0x40)[0]&3
  return mode,[ram[b*131072+512+30*512+300]for b in range(2)]
 def tap(b):c.buttons.add(b);c.run(2);c.buttons.clear();c.run(24)
 def border(image):return {(x,y)for y,row in enumerate(image)for x,value in enumerate(row)if not value and(x<8 or x>=312 or y<8)}
 assert c.byte(0xf600)==4
 title_black=border(t.pixels(c));tap(5);tap(5);tap(3);assert c.word(0xa822)==1;menu_black=border(t.pixels(c));results=[]
 for phase in(0,6):
  tap(3);c.run(480);assert c.byte(0xf600)==12
  c.word(0xff8e,phase);c.word(0xfe10,0x500);c.word(0xfe02,1);c.run(480);assert c.byte(0xf600)==12
  c.word(0xfe02,0);c.byte(0xf600,4);c.run(480);assert c.byte(0xf600)==4
  for page,points in(('title',title_black),('level_select',menu_black)):
   if page=='level_select':tap(5);tap(5);tap(3);assert c.word(0xa822)==1
   checked=0
   for _ in range(8):
    c.run(1);image=t.pixels(c)
    for x,y in points:assert image[y][x]==0,('MM backdrop visible in native menu',phase,page,x,y,hex(image[y][x]))
    checked+=len(points)
   mode,retained=raw_background();assert mode==0,('Native title/menu left32Xdisplayenabled',phase,page,mode)
   results.append(dict(time=phase,page=page,black_border_pixels=checked,VDP_bitmap_mode=mode,retained_unshown_background_indices=retained))
 report=dict(rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),visible_backdrop_leak=False,cases=results)
 (ROOT/'32x/generated/test-mm-title-restore.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT',json.dumps(main()),flush=True)
 except BaseException:traceback.print_exc();sys.stdout.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)
