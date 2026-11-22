import sys,os,json,struct,itertools
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
from test_32x_sonic import address
root=Path.cwd();base=(root/'TEMPfolder/aa-engine4.32x').read_bytes();report={}
variants=[(n,(n,)) for n in ('TailsCPU_Control','ReactToItem','Sonic_Floor','Sonic_AnglePos','Sonic_Animate','BuildSprites','Sonic_Loops','Sonic_RecordPosition')]
for label,patches in variants:
 rom=bytearray(base)
 for name in patches:struct.pack_into('>H',rom,address(name),0x4e75)
 struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
 def core(region,mode=0,act=0,time=2):
  t.em.test_rom=lambda:bytes(rom);c=t.em.Core(root/'tools/32x/picodrive_libretro.dll',region=region)
  c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xff98,time);c.word(0xfe10,0x400+act);c.word(0xfe02,1);c.run(480)
  assert c.byte(0xf600)==12 and c.byte(0xd005)==2;return c
 t.core=core;t.OUT=root/'TEMPfolder/aa-player-isolation'/label;t.OUT.mkdir(parents=True,exist_ok=True)
 for act in (0,):
  try:r=t.busy('auto',act,1,True)
  except AssertionError as e:r=e.args[0]
  report[label+f'-level{act+1}']=r;print(label,act+1,r['gameplay_updates'],r['presented_frames'],r['longest_renderer_hold'],r['first64_updates'],flush=True)
(root/'TEMPfolder/aa-player-isolation/report.json').write_text(json.dumps(report,indent=2)+'\n')
