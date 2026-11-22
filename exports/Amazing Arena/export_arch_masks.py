"""Export exact original AA high-priority foreground pixels over 128x64 arches."""
import sys,json,struct,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'tools'))
import audit_speed_slider as s
OUT=Path(__file__).resolve().parent

def entry(table,n,t):
 p=s.addr(table)+0x70+n*8+t*2
 return p+int.from_bytes(s.ROM[p:p+2],'big',signed=True)
s.entry=entry

def main(priority_only=True):
 masks=[];records=[];total=0
 for n in range(1,6):
  for t,name in enumerate(('Morning','Day','Sunset','Night')):
   arts,g,c,_,_=s.extract(n,t);art=arts[0];blocks,chunks=g[0],g[2];layout=c[0]
   placements=struct.iter_unpack('>4H',(s.REF/f'src/stages/amazing_arena/Objects ({n}, {name}).bin').read_bytes()[:-2])
   for cx,cy,kind,subtype in placements:
    if kind!=8 or subtype!=1:continue
    image=bytearray(1024)
    for y in range(64):
     yy=cy-32+y
     for x in range(128):
      xx=cx-64+x
      if not(0<=xx<8192 and 0<=yy<len(layout)//64*128):continue
      ch=layout[(yy//128)*64+xx//128]
      word=chunks[ch*64+(yy%128//16)*8+xx%128//16]
      bx=(xx//8&1)^bool(word&0x400);by=(yy//8&1)^bool(word&0x800)
      tile=blocks[(word&1023)*4+by*2+bx]
      if priority_only and not tile&0x8000:continue
      u,v=xx&7,yy&7
      if bool(tile&0x800)^bool(word&0x400):u=7-u
      if bool(tile&0x1000)^bool(word&0x800):v=7-v
      at=(tile&2047)*32+v*4+u//2
      color=art[at]>>(0 if u&1 else 4)&15
      if color:image[y*16+x//8]|=1<<(7-(x&7))
    data=bytes(image)
    if data not in masks:masks.append(data)
    index=masks.index(data);opaque=sum(v.bit_count() for v in data);total+=opaque
    records.append(dict(level=n,time=t,source_time=t*2,center_x=cx,center_y=cy,subtype=subtype,mask=index,offset=index*1024,bytes=1024,masked_pixels=opaque))
 raw=b''.join(masks);(OUT/('arch-priority-masks.bin' if priority_only else 'arch-fg-masks.bin')).write_bytes(raw)
 report=dict(width=128,height=64,bytes_per_mask=1024,bit_order=('one means original native FG priority=1 AND nonzero pixel' if priority_only else 'one means any original native FG nonzero pixel')+'; row-major sixteen bytes per row, MSB-first',source='Chaotix original attraction2 FG layout/chunks/blocks and Nemesis pixels, including both block and tile flips',records=records,masks=[dict(index=i,offset=i*1024,masked_pixels=sum(b.bit_count() for b in m),sha256=hashlib.sha256(m).hexdigest()) for i,m in enumerate(masks)],bytes=len(raw),original_priority_pixels_checked=total)
 (OUT/('arch-priority-masks.json' if priority_only else 'arch-fg-masks.json')).write_text(json.dumps(report,indent=2)+'\n');print(len(records),'archplacements;',len(masks),'unique1024bytemasks;',len(raw),'bytes')
if __name__=='__main__':main('--all-opaque' not in sys.argv)
