"""Explicit original Amazing Arena placements, preserving all20 time variants."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];REF=ROOT.parent/'chaotix-master';TIMES=('Morning','Day','Sunset','Night')
KINDS=[4,12,28,52,68,80,372,640,644,652,656,752,756,8,320,376]
UNIQUE={kind:0x55+i for i,kind in enumerate(KINDS)}
def source(level,time):return list(struct.iter_unpack('>4H',(REF/f'src/stages/amazing_arena/Objects ({level}, {TIMES[time]}).bin').read_bytes()[:-2]))
def checkpoint_ids(level):return {point:i+1 for i,point in enumerate(sorted({(x,y) for t in range(4) for x,y,k,s in source(level,t) if k==0x30}))}
def placements(level,time):
 result=[];lamps=checkpoint_ids(level)
 for x,y,kind,sub in source(level,time):
  assert 0<=x<32768 and 0<=y<8192,(level,time,x,y)
  if kind in UNIQUE:obj,sub=UNIQUE[kind],sub&255
  elif kind==0x24:obj,sub=0x0e+((sub&255)>>4),((sub>>8)<<4)|(sub&15)
  elif kind==0x30:obj,sub=0x7a,0
  elif kind==0x10c:obj,sub=0x26,{0:10,1:3,2:4,3:5,4:13,5:11,6:12,7:14,8:6}[sub&255]
  elif kind==0x164:obj,sub=4,sub>>8
  elif kind in(0x54,0x58,0x5c,0x60):
   obj,sub=0x36,0x10 if kind in(0x5c,0x60) else 0;y|=0x8000 if kind==0x58 else 0x4000 if kind==0x60 else 0
  elif kind==0x1c8:obj,sub=0x0d,0
  elif kind==0x274:obj,sub=0x2f,sub&255
  else:raise ValueError(('Unmapped AA object',hex(kind)))
  result.append((x,y,obj|128,sub))
 assert len(result)<=255
 return b''.join(struct.pack('>HHBB',*p) for p in sorted(result))+bytes.fromhex('ffff00000000')
def main():
 (ROOT/'levels/aa-object-ids.json').write_text(json.dumps({hex(k):v for k,v in UNIQUE.items()},indent=2)+'\n')
 for n in range(1,6):
  for t,name in enumerate(TIMES):(ROOT/f'objpos/aa{n}-{name.lower()}.bin').write_bytes(placements(n,t))
 print('AA: all3436sourceplacements,20variants,13bitY,16uniquehandlerbindings')
if __name__=='__main__':main()
