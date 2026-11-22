"""Original floating entrances, editor registration and compiled dispatch."""
import json,struct,hashlib,os
from pathlib import Path
R=Path(__file__).resolve().parents[1];ref=R.parent/'chaotix-master'
d=json.loads((R/'exports/bonus-ring-placements.json').read_text());total=goals=0
for row in d['layouts']:
 path=R/row['layout'];zone=path.stem.split('-')[0][:-1];act=int(path.stem.split('-')[0][-1]);suffix=path.stem.split('-')[1:] or ['day'];time={'morning':'Morning','day':'Day','evening':'Sunset','sunset':'Sunset','night':'Night'}[suffix[0]]
 folder={'bbz':'botanic_base','ssz':'speed_slider','aa':'amazing_arena','mm':'marina_madness','cttz':'techno_tower'}[zone]
 source=list(struct.iter_unpack('>4H',(ref/f'src/stages/{folder}/Objects ({act}, {time}).bin').read_bytes()[:-2]));raw=path.read_bytes();entries=list(struct.iter_unpack('>HHBB',raw[:(len(raw)//6)*6-6]));actual={(x,y&8191)for x,y,k,s in entries if k&127==0x7a};expected={(x,y)for x,y,k,s in source if k==0x30}
 for edit in row['preserved_edits']:expected.remove(tuple(edit['original']));expected.add(tuple(edit['edited']))
 assert actual==expected,(path,actual,expected)
 assert all(k==0xfa and s==0 for x,y,k,s in entries if k&127==0x7a),(path,'remember state')
 expectedgoals={(x,y)for x,y,k,s in source if k==0x1c8};actualgoals={(x,y&8191)for x,y,k,s in entries if k&127==0x0d}
 assert len(expectedgoals)==len(actualgoals) and all(any(abs(x-a)+abs(y-b)<=256 for a,b in actualgoals)for x,y in expectedgoals),(path,'goal replaced',expectedgoals,actualgoals)
 total+=len(actual);goals+=len(expectedgoals)
assert len(d['layouts'])==100 and total==268
rom=Path(os.environ['ENGINE_TEST_ROM']).read_bytes()
import sys
sys.path.insert(0,str(R/'tools'))
from test_32x_sonic import address
assert struct.unpack_from('>I',rom,address('Obj_Index')+(0x7a-1)*4)[0]==address('GiantReward')
result=dict(layouts=100,floating_pickups=total,goal_signposts_preserved=goals,original_positions_and_local_edits=True,compiled_dispatch=True,rom_sha256=hashlib.sha256(rom).hexdigest())
(R/'32x/generated/test-giant-placements.json').write_text(json.dumps(result,indent=2)+'\n');print(result)


