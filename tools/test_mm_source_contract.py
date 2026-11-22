"""Independent original FG collision, all placement coverage and SonLVL asset audit."""
import collections,configparser,json,struct,hashlib
from pathlib import Path
from audit_marina_madness import ROOT,ROM,extract
from merge_collision import NAMES,to_sonic1_angles
from import_mm_objects import placements,source,UNIQUE,TIMES

def main():
 shared=[(ROOT/'collide'/n).read_bytes() for n in NAMES]
 original=[(ROOT.parent/'Sonic 1/collide'/n).read_bytes() for n in NAMES]
 source_shapes=to_sonic1_angles([bytes(16-v for v in ROM[0x22d000:0x22e000]),bytes(16-v for v in ROM[0x22c000:0x22d000]),ROM[0x22e000:0x22e100]])
 def shape(data,i):return data[0][i*16:(i+1)*16],data[1][i*16:(i+1)*16],data[2][i]
 baseline=json.loads((ROOT/'exports/Marina Madness/collision-provenance.json').read_text())['prior_profile_sha256']
 protected=set()
 for path in (ROOT/'collide').glob('*.bin'):
  if path.name not in NAMES and not path.name.startswith('MM') and path.stat().st_size<=2048:protected.update(path.read_bytes())
 for i in protected:
  digest=hashlib.sha256(shared[0][i*16:i*16+16]+shared[1][i*16:i*16+16]+shared[2][i:i+1]).hexdigest()
  assert digest==baseline[i],('Existing level collision profile changed',i)
 ghz=set((ROOT/'collide/GHZ.bin').read_bytes())
 assert all(shape(shared,i)==shape(original,i) for i in ghz),'GHZ original collision profile changed'
 metadata=json.loads((ROOT/'levels/mm-import.json').read_text())['levels'];used=set();checked=0;cases=[];objects=collections.Counter();omitted=collections.Counter()
 for level in range(1,6):
  for time,label in enumerate(TIMES):
   arts,groups,cells,col,bounds=extract(level,time);variant='MD';stem=f'MM{level}-{variant}'
   chunks=(ROOT/f'map128/{stem}.bin').read_bytes();full=(ROOT/f'map128/{stem} Full.bin').read_bytes();assert chunks==full
   indices=[(ROOT/f'collide/{stem} {side}.bin').read_bytes() for side in ('Primary','Secondary')]
   layout=(ROOT/f'levels/{stem.lower()}.bin').read_bytes()
   for side in (0,1):
    width=struct.unpack_from('>H',layout,side*2)[0];height=struct.unpack_from('>H',layout,4+side*2)[0];native=[]
    for row in range(height):
     p=struct.unpack_from('>H',layout,8+row*4+side*2)[0]-0x8000;native+=layout[p:p+width]
    assert width==32 and len(native)==len(cells[side]),(level,time,side,'Source plane truncated')
    for old,new in set(zip(cells[side],native)):
     for j in range(64):
      sw=groups[2+side][old*64+j];tw=struct.unpack_from('>H',chunks,new*128+j*2)[0];a=sw&1023;b=tw&1023
      assert tw&0xf000==((sw&0xc000)>>2)|((sw&0x3000)<<2),(level,time,side,'Primary/secondary solidity',old,j)
      for axis in (0,1):
       si=col[axis*1024+a];ti=indices[axis][b]
       if si:assert shape(shared,ti)==shape(source_shapes,si),(level,time,side,'Collision shape',axis,si,ti)
       else:assert ti==0,(level,time,side,'Empty shape',axis,ti)
       if si:used.add(si);assert sw&0xc00==tw&0xc00,(level,time,side,'Collision flip')
       checked+=1
   local=(ROOT/f'objpos/mm{level}-{label.lower()}.bin').read_bytes()
   assert local==placements(level,time),(level,time,'Placement conversion')
   for x,y,kind,sub in source(level,time):
    objects[hex(kind)]+=1
   cases.append(dict(level=level,time=label,source_placements=len(source(level,time)),engine_placements=len(local)//6-1))
 # Every editable MM section in both actual editor configurations resolves.
 paths=0;sections=0;rootkeys=('tiles','blocks','chunks','layout','objects','palette','startpos','colind1','colind2','objlst')
 for name in ('SonLVL.ini','SonLVL.rev00.ini'):
  ini=ROOT/'SonLVL INI Files'/name;parser=configparser.RawConfigParser(strict=False)
  parser.read_string('[global]\n'+ini.read_text())
  for section in parser.sections():
   if not section.startswith('Marina Madness '):continue
   sections+=1
   for key in rootkeys:
    if key not in parser[section]:continue
    for item in parser[section][key].split('|'):
     path=(ini.parent/item.split(':',1)[0]).resolve();assert path.is_file(),(name,section,key,str(path));paths+=1
   assert parser[section]['blocks'].endswith(' Full.bin') and parser[section]['chunks'].endswith(' Full.bin')
 assert sections==40,sections
 s1_reuse=[i for i in sorted(used) if shape(source_shapes,i) in [shape(original,j) for j in range(1,256)]]
 prior=json.loads((ROOT/'exports/Marina Madness/source-audit.json').read_text())
 report=dict(stage_time_variants=20,foreground_and_moving_background_collision_checks=checked,used_source_profiles=len(used),exact_original_s1_matches=s1_reuse,preexisting_shared_profiles_reused=len(used)-prior['new_exact_shapes_needed'],new_exact_profiles=prior['new_exact_shapes_needed'],ghz_original_profiles_preserved=len(ghz),prior_level_profiles_preserved=len(protected),placement_cases=cases,placed_source_types=len(objects),unique_gameplay_handlers=len(UNIQUE),source_noop_omissions=dict(omitted),source_counts=dict(objects),sonlvl_sections=sections,sonlvl_asset_paths=paths,limits=['Native S1 slope angles are quantized to even values (at most 1/256 turn); directionless full blocks use FF.','Mechanisms accept one player; Chaotix rubber-band partner physics is not ported.','SonLVL object names resolve; original RGB555 object previews are supplied only by runtime 32X rendering.'])
 (ROOT/'32x/generated/test-mm-source-contract.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
if __name__=='__main__':main()
