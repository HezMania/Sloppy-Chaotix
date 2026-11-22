"""Import original native MD decoration piece closure, no hardware substitution."""
import json,struct
from audit_island import ROOT,ROM,addr,entry,L,ptr
from build_32x_sonic import nemesis
GROUPS=[('main',1267,['8BE','8CA','8E8','918','948','95A','972','984','9AE','9D8','A02','A2C','A68']),('cloud',1251,['A6E','A74','A7A','ACE']),('sign',1239,['966'])]
def main():
 p=entry('StageMdSprites',7,0,0);data=[]
 while L(p)!=0xffffffff:data.append(bytes(nemesis(ROM[ptr(L(p)): ])));p+=4
 raw=b''.join(data);assert len(raw)==9504;folder=ROOT/'artunc/World Scenery';folder.mkdir(exist_ok=True);(folder/'Native Decoration Pixels.bin').write_bytes(raw);maps=[]
 for group,base,labels in GROUPS:
  for suffix in labels:
   label='unk_9BE'+suffix;q=addr(label);pieces=[]
   while True:
    y,tile,x=struct.unpack_from('>3H',ROM,q);q+=6;size=y>>12;count=((size>>2)+1)*((size&3)+1);start=base+(tile&2047);assert 1239<=start and start+count<=1536
    pieces.append(dict(y=y,tile=tile,x=x,source_tile=start,tiles=count))
    if x&0x8000:break
   maps.append(dict(source=label,group=group,pieces=pieces))
 (folder/'native-decoration-source.json').write_text(json.dumps(dict(first_source_tile=1239,maps=maps),indent=2)+'\n');print('WorldMD',len(maps),'maps',sum(len(x['pieces'])for x in maps),'pieces',len(raw),'bytes')
if __name__=='__main__':main()
