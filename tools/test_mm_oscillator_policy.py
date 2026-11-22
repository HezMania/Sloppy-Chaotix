"""Dependency policy must retain oscillators for future readers and editor IDs."""
import json,struct
from pathlib import Path
from audit_mm_oscillator_dependencies import ROOT,audit

def main():
 baseline=audit();assert not baseline['needs_oscillators'],baseline['reasons'];checked=[]
 def case(name,overrides):
  result=audit(overrides=overrides);assert result['needs_oscillators'],(name,result);checked.append(dict(name=name,reasons=result['reasons']))
 path='objpos/mm1-day.bin';raw=(ROOT/path).read_bytes()
 for i in(0x15,0x18,0x70,0x7f):
  b=bytearray(raw);b[4]=i;case(f'editor object${i:02X}',{path:bytes(b)})
 path='_inc/DebugList.asm';text=(ROOT/path).read_text();case('debug BasicPlatform', {path:text.replace('@BBZend:', '    dbug Map_Plat_GHZ,id_BasicPlatform,0,0,0\n@BBZend:')});case('unknown debug object',{path:text.replace('@BBZend:','    dbug Map_Ring,id_UnreviewedObject,0,0,0\n@BBZend:')})
 path='_inc/Object pointers.asm';text=(ROOT/path).read_text();case('known ID handler rebound',{path:text.replace('dc.l MM_Obj0E0','dc.l BasicPlatform',1)})
 case('giant reward rebound to platform',{path:text.replace('dc.l GiantReward','dc.l BasicPlatform',1)})
 path='_inc/MM Objects.asm';text=(ROOT/path).read_text()
 for name,extra in [('new symbol reader','NewMMReader:\n move.b (v_oscillate+2).w,d0\n rts\n'),('direct RAM pointer','NewMMReader:\n lea ($FFFFFE60).w,a1\n rts\n'),('existing consumer call','NewMMReader:\n jsr (BasicPlatform).l\n rts\n'),('indirect helper consumer','NewMMReader:\n jsr (BGHZ_MakeBall).l\n rts\n')]:case(name,{path:text+'\n'+extra})
 path='Variables.asm';text=(ROOT/path).read_text();case('new oscillator alias',{path:text+'\nv_new_osc_alias: equ v_oscillate+2\n'})
 path='_inc/DynamicLevelEvents.asm';text=(ROOT/path).read_text();at=text.index('DLE_Index:');before,after=text[:at],text[at:];rows=after.splitlines();changed=0
 for i,row in enumerate(rows):
  if 'dc.w' in row and '-DLE_Index' in row:
   changed+=1
   if changed==6:rows[i]=row.replace('TTZ_Return','DLE_GHZ');break
 case('MM dynamic event binding changed',{path:before+'\n'.join(rows)});case('MM generic event tail changed',{path:text.replace('DynamicLevelEvents:','DynamicLevelEvents:\n jsr (BasicPlatform).l',1)})
 report=dict(current_no_consumers=True,default_for_unknown=True,mutation_cases=checked,reverse_consumer_file_closure=baseline['conservative_consumer_file_closure']);(ROOT/'32x/generated/test-mm-oscillator-policy.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS',len(checked),'conservative fallback mutations')
if __name__=='__main__':main()
