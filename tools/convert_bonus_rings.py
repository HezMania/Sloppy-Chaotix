"""Replace only original floating bonus-entrance checkpoints, preserving edits."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];REF=ROOT.parent/'chaotix-master';TIMES=('Morning','Day','Sunset','Night')
def main():
 rows=[]
 for zone,folder in (('bbz','botanic_base'),('ssz','speed_slider'),('aa','amazing_arena'),('mm','marina_madness'),('cttz','techno_tower')):
  for act in range(1,6):
   for time in TIMES:
    source=list(struct.iter_unpack('>4H',(REF/f'src/stages/{folder}/Objects ({act}, {time}).bin').read_bytes()[:-2]))
    points={(x,y)for x,y,k,s in source if k==0x30}
    suffix=''if zone=='bbz'and time=='Day'else'-'+('evening'if zone=='bbz'and time=='Sunset'else time.lower())
    path=ROOT/f'objpos/{zone}{act}{suffix}.bin';raw=bytearray(path.read_bytes());found=set();changed=0
    for at in range(0,len(raw)-6,6):
     x,y,obj,sub=struct.unpack_from('>HHBB',raw,at)
     if (x,y&0x1fff)in points and obj&127 in(0x79,0x7a):
      struct.pack_into('>BB',raw,at+4,(obj&128)|0x7a,0);found.add((x,y&0x1fff));changed+=obj&127!=0x7a
    relocated=[]
    if points-found:
     union=sorted({(x,y)for name in TIMES for x,y,k,s in struct.iter_unpack('>4H',(REF/f'src/stages/{folder}/Objects ({act}, {name}).bin').read_bytes()[:-2])if k==0x30})
     for point in points-found:
      identity=union.index(point)+1
      candidates=[]
      for at in range(0,len(raw)-6,6):
       x,y,obj,sub=struct.unpack_from('>HHBB',raw,at)
       if (obj&127==0x79 and sub==identity or obj&127==0x7a) and abs(x-point[0])+abs((y&0x1fff)-point[1])<=128:candidates.append((at,x,y))
      assert len(candidates)==1,('Unmatched bonus entrance; review local edit',str(path),point,candidates)
      at,x,y=candidates[0];changed+=raw[at+4]&127!=0x7a;struct.pack_into('>BB',raw,at+4,0xfa,0);found.add(point);relocated.append(dict(original=point,edited=(x,y&0x1fff)))
    assert found==points
    path.write_bytes(raw)
    staged=ROOT/f'exports/Speed Slider/import/objpos/{path.name}'
    if zone=='ssz'and staged.exists():staged.write_bytes(raw)
    rows.append(dict(layout=str(path.relative_to(ROOT)),source_bonus_rings=len(points),changed=changed,positions=sorted(points),preserved_edits=relocated))
 (ROOT/'exports/bonus-ring-placements.json').write_text(json.dumps(dict(source_kind='0x30 floating bonus entrance only',runtime_id='0x7A',goal_signposts_unchanged=True,layouts=rows),indent=2)+'\n')
 print(len(rows),'layouts;',sum(r['source_bonus_rings']for r in rows),'floating bonus rings')
if __name__=='__main__':main()
