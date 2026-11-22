"""One-time exact conversion of AA motion programs to native8.8 instructions."""
import re,struct,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];REF=ROOT.parent/'chaotix-master'
ROM=(REF/'out/chaotix.32x').read_bytes();LIST=(REF/'out/chaotix.lst').read_text(errors='replace')
def addr(label):
 m=re.search(r'^([0-9A-F]{8}) +'+label+':',LIST,re.M);assert m,label
 p=int(m[1],16);return p-(0x700000 if p>=0x900000 else 0x880000)
def route(p):
 result=[]
 for i in range(256):
  count,x,y=struct.unpack_from('>Hii',ROM,p+i*10)
  if count<0x8000:
   assert not x&255 and not y&255,(hex(p),x,y)
   result.append((count,(x>>8)&65535,(y>>8)&65535))
  else:
   assert count in(0x8000,0x8001,0x8002,0x8003),(hex(p),count)
   result.append((count,x&65535,y&65535))
   if count==0x8003 and y==-1:
    c,x,y=struct.unpack_from('>Hii',ROM,p+(i+1)*10);assert c<0x8000 and not x&255 and not y&255
    result.append((c,(x>>8)&65535,(y>>8)&65535));return result
 raise AssertionError(('UnterminatedAAroute',hex(p)))
def main():
 text='; Original AA route durations and exact8.8velocities, localbuild input.\n';info={}
 for name,source,count in [('01C_Out','off_89DF54',24),('01C_Back','off_89E132',24),('174','off_89D5D6',9)]:
  p=addr(source);labels=[]
  for n in range(count):
   a=struct.unpack_from('>I',ROM,p+n*4)[0];a-=0x700000 if a>=0x900000 else 0x880000;label=f'AA_Route_{name}_{n}';labels.append(label);info[label]=route(a)
  text+=f'AA_Routes_{name}:\n'
  for first in range(0,len(labels),6):text+='        dc.l '+','.join(labels[first:first+6])+'\n'
 for label,rows in info.items():text+=label+':\n'+''.join('        dc.w '+','.join(f'${v:04X}' for v in r)+'\n' for r in rows)
 (ROOT/'_inc/AA Routes.asm').write_text(text);out=ROOT/'exports/Amazing Arena';out.mkdir(exist_ok=True);(out/'routes.json').write_text(json.dumps(info,indent=2)+'\n');print(len(info),'exactsource route programs')
if __name__=='__main__':main()
