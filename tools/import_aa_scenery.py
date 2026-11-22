"""Explicit one-time extraction of AA native scenery, no engine mutation."""
import json,struct
from pathlib import Path
from audit_speed_slider import ROOT,REF,ROM,addr,ptr
from build_32x_sonic import nemesis

def w(p):return struct.unpack_from('>H',ROM,p)[0]
def sw(p):return struct.unpack_from('>h',ROM,p)[0]
def l(p):return struct.unpack_from('>I',ROM,p)[0]
def entry(table,n,t):
 p=addr(table)+0x70+n*8+t*2;return p+sw(p)
def local(table,n,t):
 p=addr(table)+n*8+t*2;return p+sw(p)
def palettes(p):
 result=[]
 for i in range(32):
  offset=w(p+i*2)
  if not offset:return result
  q=p+offset;dest=w(q);q+=2;values=[]
  while w(q)<0xfffe:values.append([w(q),w(q+2)]);q+=4
  result.append(dict(destination=dest,values=values,ending=w(q)))
 raise ValueError('Palette set terminator')
def main():
 out=ROOT/'artunc/AA Scenery';out.mkdir(parents=True,exist_ok=True);report=dict(stages=[],programs={})
 for n in range(1,6):
  for t in range(4):
   b=ptr(l(entry('StageBoundsIndex',n,t)+4));stage=dict(level=n,time=t,initial_bg=[w(b),w(b+2)],dark=list(struct.unpack_from('>64H',ROM,entry('StagePalettes',n,t))),powered=list(struct.unpack_from('>64H',ROM,local('off_9B61FA',n,t))),programs=[],areas=[],animations=[])
   for table in ('off_9B9276','off_9B9184','off_9B930E'):
    p=local(table,n,t);key=f'{p:X}';report['programs'].setdefault(key,palettes(p));stage['programs'].append(key)
   p=addr('off_9BE41A')+n*2;p+=sw(p)
   while sw(p)>=0:stage['areas'].append(list(struct.unpack_from('>4H',ROM,p)));p+=8
   ram=bytearray();p=entry('off_9B52B4',n,t)
   while l(p)!=0xffffffff:ram.extend(nemesis(ROM[ptr(l(p)): ]));p+=4
   p=entry('StageAnimArt',n,t)
   while w(p)<0x8000:
    typ=w(p);assert typ==3
    frames=ptr(l(p+2));script=ptr(l(p+6));poses=[]
    while ROM[script]<128:
     duration,frame=ROM[script:script+2];script+=2;q=frames+sw(frames+frame*2)
     source,destination,words=struct.unpack_from('>IHH',ROM,q);start=source-0xffffe200
     data=bytes(ram[start:start+words*2]);assert len(data)==words*2 and source>=0xffffe200 and destination%32==0
     poses.append(dict(duration=duration,destination=destination//32,pixels=data.hex()))
    stage['animations'].append(poses);p+=10
   assert len(stage['animations'])==3 and all(len(report['programs'][key])<=9 for key in stage['programs'])
   report['stages'].append(stage)
 (out/'source.json').write_text(json.dumps(report,separators=(',',':'))+'\n');print('AA source:20stage/time records,3power-gatedtileanimations,',len(report['programs']),'palette sets')
if __name__=='__main__':main()
