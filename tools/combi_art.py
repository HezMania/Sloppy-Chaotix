"""Existing Sonic pixels and existing Crackers menu font for catcher previews."""
from pathlib import Path
import struct
import png_indexed
from build_32x_sonic import REMOVED,nemesis
ROOT=Path(__file__).resolve().parents[1]
def frames():
 out=ROOT/'32x/generated';w,h,pixels,_=png_indexed.read(ROOT/'artunc/Players/Sonic32X.png')
 retained=[i for i in range(94)if i not in REMOVED];cell=retained.index(1)
 raw=bytes(pixels[(cell//16*64+y)*w+cell%16*64+x]for y in range(64)for x in range(64))
 xs=[i%64 for i,v in enumerate(raw)if v];ys=[i//64 for i,v in enumerate(raw)if v];left,right=min(xs),max(xs)+1;top,bottom=min(ys),max(ys)+1
 right+=((right-left)&1)
 pairs=(out/'sprite-pair-tables.bin').read_bytes();mapping=[0]+[pairs[i*17*2]for i in range(1,16)]
 result=[dict(x=left-32,y=top-32,width=right-left,height=bottom-top,pixels=bytes(mapping[raw[y*64+x]]for y in range(top,bottom)for x in range(left,right)).hex())]
 palette=struct.unpack('>256H',(out/'ttz-palette.bin').read_bytes());white=next(i for i in range(240,256)if palette[i]&32767==32767)
 font=nemesis((ROOT/'artunc/Crackers/Menu Font.nem').read_bytes())
 for name in('TAILS','KNUCKLES','MIGHTY','VECTOR','CHARMY','ESPIO'):
  data=bytearray(len(name)*8*8)
  for col,char in enumerate(name):
   tile=font[(ord(char)-32)*32:(ord(char)-31)*32];assert len(tile)==32
   for y in range(8):
    for x in range(8):data[y*len(name)*8+col*8+x]=white if (tile[y*4+x//2]>>(0 if x&1 else 4))&15 else 0
  result.append(dict(x=-len(name)*4,y=-4,width=len(name)*8,height=8,pixels=data.hex()))
 return result
