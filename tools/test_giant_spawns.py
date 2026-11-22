"""Resolve all original layout variants through the production native loader."""
import os,json,struct,hashlib
from pathlib import Path
from test_spring2 import Native,P,Q,address
R=Path(__file__).resolve().parents[1];n=Native('auto');c=n.c;count=0;empty=0
for row in json.loads((R/'exports/bonus-ring-placements.json').read_text())['layouts']:
 path=R/row['layout'];stem=path.stem;zone=stem.split('-')[0][:-1];act=int(stem.split('-')[0][-1]);suffix=stem.split('-')[1:]or['day'];time={'morning':0,'day':2,'evening':4,'sunset':4,'night':6}[suffix[0]]
 stage={'bbz':2,'ssz':3,'aa':4,'mm':5,'cttz':6}[zone]*256+act-1;c.word(0xfe10,stage);c.word({'bbz':0xff86,'ssz':0xff90,'aa':0xff98,'mm':0xff8e,'cttz':0xffd6}[zone],time)
 entries=[(x,y&8191)for x,y,k,s in struct.iter_unpack('>HHBB',path.read_bytes())if k&127==0x7a]
 # Check the actual compiled table chosen by each zone/time, including empties.
 selected=n.call('BBZ_GetObjectList')[8]&0xffffff
 assert n.image[selected:selected+path.stat().st_size]==path.read_bytes(),('Wrong compiled layout',path,hex(selected))
 if not entries:empty+=1;continue
 x,y=entries[0];c.word(0xf700,max(0,x-160));c.word(0xf704,max(0,y-112));n.actor(P,x+240,y+100);n.actor(Q,x+240,y+100)
 for a in range(0xd940,0xf500,74):n.blank(a)
 c.byte(0xf76c,0);c.word(0xfe20,0);c.byte(address('v_emeralds')&65535,6);c.word(address('v_mars_objectcount')&65535,0)
 n.call('ObjPosLoad');found=[a for a in range(0xd940,0xf500,74)if n.readlong(a)==address('GiantReward')and(c.word(a+16),c.word(a+20))==(x,y)]
 assert len(found)==1,(path,x,y,found)
 n.call('GiantReward',a0=found[0]);assert n.readlong(found[0])==address('GiantReward')and c.byte(found[0]+5)==2 and n.readlong(found[0]+12)==address('Map_GiantReward'),path
 count+=1
result=dict(rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),compiled_layouts=count+empty,native_loader_spawns=count,empty_variants=empty,zero_rings=True,all_emeralds=True,ungated_initialization=True)
(R/'32x/generated/test-giant-spawns.json').write_text(json.dumps(result,indent=2));print(result)
