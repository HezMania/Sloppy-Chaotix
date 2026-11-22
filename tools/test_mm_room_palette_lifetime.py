"""MM234 does not create the separate global-transition palette controller.
Verify all8 actual room trips keep the normal four-group cycle running.
"""
import hashlib,json,os,re,sys,traceback
from pathlib import Path
import test_mm_real_trips as trips
from import_mm_objects import source
ROOT=Path(__file__).resolve().parents[1]

def provenance():
 original=(ROOT.parent/'chaotix-master/src/main.asm').read_text(encoding='latin1');room=original.split('Obj2_0234:',1)[1].split('Obj2_0238:',1)[0]
 assert 'bclr\t#3,byte_FFC21D'not in room
 assert not re.search(r'move\.b\s+#\$14,7\(a0\)',room)
 controller=original.split('Obj3_0058:',1)[1].split('Obj3_0010:',1)[0];assert 'loc_8ACDEA:'in controller
 transition=controller.split('loc_8ACDEA:',1)[1].split('loc_8ACECE:',1)[0]
 assert re.search(r'bclr\s+#3,byte_FFC21D',transition)and re.search(r'move\.b\s+#\$14,7\(a0\)',transition)
 imported=[]
 for act in range(1,6):
  for time in range(4):
   commands=[(x,y,sub)for x,y,kind,sub in source(act,time)if kind==0x274];assert all(sub==0xa8 for x,y,sub in commands),(act,time,commands);imported.append(dict(act=act,time=time,global_controls=commands))
 engine=(ROOT/'_inc/MM Objects.asm').read_text();assert 'MM_StartTransferPalette'not in engine,'Do not attach the unrelated global transition palette to MM234'
 return dict(mm234_has_no_temporary_palette_allocation=True,global_source_location='Obj3_0058 / loc_8ACDEA',global_transition_requires_subtype_AC_not_present_in_MM_placements=True,twenty_source_variants=imported,engine_room_hook_absent=True)

def scenario(region='auto'):
 static=provenance();observations={};entry_checks=0;original_core=trips.em.Core
 def factory(*a,**kw):
  c=original_core(*a,**kw);native_run=c.run
  def run(n):
   nonlocal entry_checks
   native_run(n)
   if c.byte(0xf600)!=12 or c.byte(0xfe10)!=5:return
   if n>=400:
    assert not c.byte(0xffa6)&2,'A level load/retry revived the unrelated temporary palette controller';entry_checks+=1
   if n!=1 or not(c.byte(0x9f29)&16):return
   controllers=[o for o in range(0xd940,0xf500,74)if o==c.word(0xf568) and(c.word(o)<<16|c.word(o+2))==trips.address('MM_Obj234')and 1<=c.byte(o+0x3c)<8]
   for o in controllers:
    key=(c.byte(0xfe11)+1,c.byte(o+0x2c))
    if key not in observations:print('Observing owned room palette',key,hex(o),'phase',c.byte(o+0x3c),flush=True)
    record=observations.setdefault(key,dict(samples=0,travel_samples=0,group_cursors=[set()for _ in range(4)],group_colors=[set()for _ in range(4)]))
    assert not(c.byte(0x9f29)&8),('MM234 unexpectedly paused normalpalette with bit3',key,c.byte(o+0x3c))
    assert not(c.byte(0xffa6)&2),('MM234 incorrectly started the global temporarypalette',key,c.byte(o+0x3c))
    record['samples']+=1;record['travel_samples']+=c.byte(o+0x3c)==6
    for group,index in enumerate((3,29,30,31)):
     record['group_cursors'][group].add(bytes(c.byte(0xf650+group*3+i)for i in range(3)));record['group_colors'][group].add(c.word(0xfb00+index*2))
  c.run=run;return c
 trips.em.Core=factory
 try:result=trips.scenario(region)
 finally:trips.em.Core=original_core
 assert len(observations)==8,(len(observations),list(observations))
 rows=[]
 for key,record in observations.items():
  cursors=[len(v)for v in record['group_cursors']];colors=[len(v)for v in record['group_colors']]
  assert record['travel_samples']>=32 and min(cursors)>1 and min(colors)>1,('Normal4groupcycle stopped during room bit4',key,record['samples'],record['travel_samples'],cursors,colors)
  rows.append(dict(act=key[0],subtype=key[1],native_bit4_samples=record['samples'],travel_samples=record['travel_samples'],distinct_group_cursors=cursors,distinct_group_colors=colors,temporary_controller_never_started=True))
 report=dict(region=region,rom_path=result['rom_path'],rom_sha256=result['rom_sha256'],source_provenance=static,actual_eight_trips=result['trips'],normal_palette_continues_during_all_room_transfers=rows,level_loads_temporary_inactive=entry_checks)
 (ROOT/f'32x/generated/test-mm-room-palette-lifetime-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT '+json.dumps(report),flush=True)
if __name__=='__main__':
 try:
  if len(sys.argv)>1 and sys.argv[1]=='static':print(json.dumps(provenance()),flush=True)
  else:scenario(sys.argv[1]if len(sys.argv)>1 else'auto')
  os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
