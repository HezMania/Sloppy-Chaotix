"""Resolve MM's real palette dispatch directly from unmodified Chaotix source."""
import json,hashlib,struct
from pathlib import Path
from import_mm_palette_programs import extract
from audit_marina_madness import ROOT,ROM,addr,entry

def main():
 programs,variants=extract();data=json.loads((ROOT/'artunc/MM Scenery/source.json').read_text());checked=0
 for stage in data['stages']:
  key=variants[stage['level'],stage['time']]
  assert stage['program']==key
  assert data['programs'][key]==programs[key]
  assert [g['destination'] for g in data['programs'][key]]==[6,58,60,62]
  assert all(g['destination']!=34 for g in data['programs'][key])
  checked+=1
 normal=next(iter(programs.values()));assert [g['ending']for g in normal]==[65534,65535,65535,65535]
 # The earlier faulty room controller remains a separate, event-only program.
 transfer=data['programs'][data['transfer_program']]
 assert transfer==[dict(destination=34,values=[[0x444,5],[0x888,2]],ending=65535)]
 source=(ROOT/'_inc/MM Scenery.asm').read_text();native=source.split('MM_PaletteCycle:',1)[1].split('MM_AnimateEarly:',1)[0]
 assert native.index('jsr (AA_ApplyPalette).l')<native.index('btst #4,(v_mm_motion+9).w')
 assert 'MM_StartTransferPalette:' in native
 report=dict(variants=checked,source_stage_allocator='loc_8AAE78',source_attraction=4,source_subtype=8,source_handler='loc_8B1302',source_table='off_9B9D22',native_cram_indices=[3,29,30,31],transfer_cram17_is_separate=True,source_program_sha256=hashlib.sha256(json.dumps(programs,sort_keys=True).encode()).hexdigest())
 # Independent original-ROM runtime capture: decode Pico's actual CRAM
 # chunk5, rather than comparing two imports produced by the same parser.
 capture_path=ROOT/'exports/Marina Madness/chaotix-original.state';capture=capture_path.read_bytes();cursor=12;cram=None
 while cursor+5<len(capture):
  kind,size=struct.unpack_from('<BI',capture,cursor);cursor+=5
  if not size:break
  if kind==5:cram=list(struct.unpack_from('<64H',capture,cursor))
  cursor+=size
 assert cram is not None
 base=list(struct.unpack_from('>64H',ROM,entry('StagePalettes',1,0)))
 changed=[i for i,(a,b) in enumerate(zip(cram,base))if a!=b]
 assert changed==[3,29,30,31],changed
 assert cram[17]==base[17]==0xCCA
 assert cram[3] in [v[0]for v in normal[0]['values']]
 original_tube_phases=list(zip(*[[v[0]for v in group['values']]for group in normal[1:]]))
 assert tuple(cram[29:32]) in original_tube_phases
 report.update(original_runtime_capture=str(capture_path.relative_to(ROOT)),original_runtime_capture_sha256=hashlib.sha256(capture).hexdigest(),original_runtime_changed_cram_slots=changed,original_runtime_cram17_unchanged=True,original_runtime_tube_phase=list(cram[29:32]))
 (ROOT/'32x/generated/test-mm-palette-dispatch.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
if __name__=='__main__':main()
