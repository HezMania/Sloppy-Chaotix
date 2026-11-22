"""Explicit Chaotix SSZ placement import; normal builds keep local edits."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];REF=ROOT.parent/'chaotix-master'
TIMES=('Morning','Day','Sunset','Night')
UNIQUE={int(k,16):v for k,v in json.loads((ROOT/'levels/ssz-object-ids.json').read_text()).items()}

def source(level,time):
 return list(struct.iter_unpack('>4H',(REF/f'src/stages/speed_slider/Objects ({level}, {TIMES[time]}).bin').read_bytes()[:-2]))
def checkpoint_ids(level):
 # Identity is stable between times of day; route activation does not depend
 # on this storage ordering. The SSZ handler accepts either travel direction.
 points=sorted({(x,y) for t in range(4) for x,y,kind,sub in source(level,t) if kind==0x30})
 assert len(points)<128
 return {point:index+1 for index,point in enumerate(points)}
def placements(level,time):
 result=[];checkpoints=checkpoint_ids(level)
 for x,y,kind,sub in source(level,time):
  if kind==0x168:continue # original null handler
  if kind in UNIQUE:obj,sub=UNIQUE[kind],sub&255
  elif kind==0x24:obj,sub=0x0e+((sub&255)>>4),((sub>>8)<<4)|(sub&15)
  elif kind==0x30:obj,sub=0x7a,0
  elif kind==0x10c:obj,sub=0x26,{0:10,1:3,2:4,3:5,4:13,5:11,6:12,8:6}.get(sub&255,6)
  elif kind==0x164:obj,sub=4,sub>>8
  elif kind in (0x54,0x58,0x5c,0x60):
   obj,sub=0x36,0x10 if kind in (0x5c,0x60) else 0
   y|=0x8000 if kind==0x58 else 0x4000 if kind==0x60 else 0
  elif kind==0x1c8:obj,sub=0x0d,0
  elif kind==0x274:obj,sub=0x2f,sub&255
  else:raise ValueError(('Unmapped SSZ source object',hex(kind)))
  result.append((x,y,obj|128,sub))
 assert len(result)<=255
 return b''.join(struct.pack('>HHBB',*p) for p in sorted(result))+bytes.fromhex('ffff00000000')
def main():
 out=ROOT/'exports/Speed Slider/import/objpos';out.mkdir(parents=True,exist_ok=True)
 for n in range(1,6):
  for t,name in enumerate(TIMES):(out/f'ssz{n}-{name.lower()}.bin').write_bytes(placements(n,t))
 print('Staged all20 original SSZ placements with unconditional 50-ring bonus entrances')
if __name__=='__main__':main()
